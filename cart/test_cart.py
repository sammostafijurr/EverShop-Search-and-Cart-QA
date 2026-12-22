"""Run in one process so SQL can check the same in-memory database."""
import json
import sys
from http.client import HTTPConnection
from pathlib import Path
from threading import Thread
from server import db, Cart, HTTPServer

sql = Path(__file__).with_name('totals.sql').read_text()
cases = [
    ('GET', '', None, 200, {}),
    ('PUT', '/BLUE', 1, 200, {'BLUE': 1}),
    ('PUT', '/BLUE', 3, 200, {'BLUE': 3}),
    ('PUT', '/BLUE', 3, 200, {'BLUE': 3}),
    ('PUT', '/BLUE', 4, 409, {'BLUE': 3}),
    ('PUT', '/BLUE', 0, 422, {'BLUE': 3}),
    ('PUT', '/BLUE', -1, 422, {'BLUE': 3}),
    ('PUT', '/BLUE', 1.5, 422, {'BLUE': 3}),
    ('PUT', '/BLUE', '2', 422, {'BLUE': 3}),
    ('PUT', '/BLUE', True, 422, {'BLUE': 3}),
    ('PUT', '/BLUE', None, 400, {'BLUE': 3}),
    ('PUT', '/OTHER', 1, 404, {'BLUE': 3}),
    ('PUT', '/RED', 2, 200, {'BLUE': 3, 'RED': 2}),
    ('DELETE', '/BLUE', None, 200, {'RED': 2}),
    ('DELETE', '/BLUE', None, 200, {'RED': 2}),
    ('DELETE', '/RED', None, 200, {}),
    ('GET', '', None, 200, {})
]


def run():
    try:
        for i, (method, suffix, qty, status, items) in enumerate(cases, 1):
            body = {} if qty is None else {'qty': qty}
            conn = HTTPConnection(*httpd.server_address, timeout=5)
            conn.request(method, '/cart'+suffix, json.dumps(body), {'Content-Type':'application/json'})
            response = conn.getresponse()
            data = json.loads(response.read())
            conn.close()
            assert response.status == status, (i, response.status, data)
            cents = items.get('BLUE', 0)*1250 + items.get('RED', 0)*995
            if status == 200:
                assert data == {'items':[{'sku':k,'qty':v} for k,v in items.items()], 'total_cents':cents}
            else:
                assert data.get('error')
            assert dict(db.execute('SELECT sku, qty FROM cart').fetchall()) == items
            assert tuple(db.execute(sql).fetchone()) == (sum(items.values()), cents)
            print(f'C{i:02} {method} /cart{suffix} {body} -> {status} | SQL {items} | {cents} cents | PASS')
        print(f'{len(cases)} checks passed')
    except BaseException as error:
        errors.append(error)
    finally:
        httpd.shutdown()


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without -O so assertions are enabled.')
    errors = []
    with HTTPServer(('127.0.0.1', 0), Cart) as httpd:
        worker = Thread(target=run)
        worker.start()
        httpd.serve_forever()
        worker.join()
    if errors:
        raise errors[0]
