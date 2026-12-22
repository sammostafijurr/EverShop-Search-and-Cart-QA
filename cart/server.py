"""Disposable practice store. All prices are in cents."""
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

db = sqlite3.connect(':memory:', check_same_thread=False)
db.row_factory = sqlite3.Row
db.executescript("""
PRAGMA foreign_keys=ON;
CREATE TABLE products(sku TEXT PRIMARY KEY, cents INTEGER NOT NULL, stock INTEGER NOT NULL);
CREATE TABLE cart(sku TEXT PRIMARY KEY REFERENCES products(sku), qty INTEGER NOT NULL CHECK(qty > 0));
INSERT INTO products VALUES ('BLUE',1250,3), ('RED',995,5);
""")


def snapshot():
    rows = db.execute('SELECT sku, qty FROM cart ORDER BY sku').fetchall()
    return {'items': [dict(row) for row in rows],
            'total_cents': sum(row['qty'] * db.execute(
                'SELECT cents FROM products WHERE sku=?', (row['sku'],)
            ).fetchone()[0] for row in rows)}


class Cart(BaseHTTPRequestHandler):
    def reply(self, status, data):
        payload = json.dumps(data).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        if self.path == '/cart':
            return self.reply(200, snapshot())
        self.reply(404, {'error': 'unknown route'})

    def change(self):
        sku = self.path.removeprefix('/cart/')
        product = db.execute('SELECT stock FROM products WHERE sku=?', (sku,)).fetchone()
        if not self.path.startswith('/cart/') or not product:
            return self.reply(404, {'error': 'unknown product'})
        if self.command == 'DELETE':
            db.execute('DELETE FROM cart WHERE sku=?', (sku,))
        else:
            try:
                raw = self.rfile.read(int(self.headers.get('Content-Length', 0)))
                qty = json.loads(raw)['qty']
            except (ValueError, KeyError, TypeError):
                return self.reply(400, {'error': 'missing quantity'})
            if type(qty) is not int or qty < 1:
                return self.reply(422, {'error': 'positive integer required'})
            if qty > product['stock']:
                return self.reply(409, {'error': 'insufficient stock'})
            db.execute('INSERT OR REPLACE INTO cart VALUES (?,?)', (sku, qty))
        db.commit()
        self.reply(200, snapshot())

    do_PUT = do_DELETE = change


if __name__ == '__main__':
    HTTPServer(('127.0.0.1', 8765), Cart).serve_forever()
