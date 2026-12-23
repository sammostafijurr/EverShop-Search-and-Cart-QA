# Shopping cart API tests with Python and SQLite

The store has three blue items in stock. A shopper adds all three, then changes the quantity to four. The API returns **409 Conflict**. Did the failed update change the order?

In [case C05](../evidence/cart.txt#L5), the database still showed three units and a total of $37.50. That second check matters because a server can return the right error after writing the wrong quantity.

## Run the 17 checks

From the `cart` directory, run `python test_cart.py` with Python 3.10 or newer. It uses the standard library, starts a local server with an empty in-memory database and shuts it down when the run ends. No account or external store is involved.

The [Python test](test_cart.py) checks the HTTP status and response body, reads the stored items, then runs a [SQL query](totals.sql) to check the unit count and total in cents. [All 17 checks passed in the recorded run](../evidence/cart.txt).

| Cases | What to look for |
| --- | --- |
| C01–C05 | An empty cart, a valid change, a repeated update and a request over the stock limit |
| C06–C12 | Invalid quantities, missing data and an unknown product |
| C13 | Three blue items at $12.50 and two red items at $9.95 come to $57.40 |
| C14–C17 | Removing the same item twice leaves the other item intact. Removing the last item brings the total to zero. |

## Replay the requests in Postman

Start `python server.py` in a separate terminal. Import the [collection](cart.postman_collection.json), keep the default local URL and run the requests in order. Restart the server before repeating the sequence.

The collection checks the HTTP responses. The saved results came from the Python run, which also checked SQLite. The Postman collection hasn’t been run here.

This is a local practice API with sample products. Its results are separate from the [EverShop search report](../README.md).
