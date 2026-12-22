# Cart API and SQL checks

If a shopper has three blue items and asks for a fourth, the API should reject the change **and keep the original three**. Checking the HTTP status alone misses the second half of that rule.

This is a small local Python and SQLite exercise. It has its own API and sample data, independent of EverShop. BLUE costs 1,250 cents with three in stock. RED costs 995 cents with five in stock. PUT sets the quantity. DELETE is safe to repeat. A fresh server starts empty.

## Reproduce the run

From this directory with Python 3.10 or later, run `python test_cart.py`. It starts a temporary loopback HTTP server, sends 17 requests in order and closes the server. No packages or accounts are required.

[HTTP and database log](../evidence/cart.txt) · [SQL totals](totals.sql) · [Test inputs and assertions](test_cart.py)

The test compares each stored SKU and quantity with the expected cart, then uses a SQL join to check the unit count and total. C03–C05 cover the stock boundary and repeat requests. C06–C12 check rejected input. C13 checks the mixed cart at 5,740 cents. C14–C17 remove both items and verify the empty state.

## Try the same requests in Postman

Run `python server.py` in a separate terminal. Import [the collection](cart.postman_collection.json) and run the folder in order with the default local URL. Restart the server between runs to reset its in-memory data. The collection checks response status and body. The recorded execution used the Python HTTP client and SQL checks. Postman execution is still unverified.
