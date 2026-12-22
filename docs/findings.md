# Search findings

These observations come from the [pinned search component](https://github.com/evershopcommerce/evershop/blob/2112081444dbf7f54b98639d5ea55b0db4a2c1dc/packages/evershop/src/components/frontStore/catalog/SearchBox.tsx). Both issues need browser confirmation. Neither was filed against a live store.

## F1 · A late response replaces the current suggestions

**High impact · P1 · Open** — S21, S22. A shopper could choose a product from a previous query.

1. Hold the response for vase until the next query has settled.
2. Change the input to cup. Return Cup first.
3. Release the held Vase response. Repeat with a single v as the second input.

Expected the cup query to keep Cup and the one-character query to stay closed. Instead, the keyword stayed cup while the list changed to Vase. In the second run, Vase reopened the list under v. See the [last four trace entries](../evidence/checks.txt#L25-L28).

The delay cancels pending timers. Once a request starts, its result can still update state. In a browser, repeat with network throttling and a test fixture that controls response order. Retest clearing the field and closing the overlay mid-request too.

## F2 · A failed lookup looks like a successful empty search

**Medium impact · P2 · Open** — S19. A shopper could mistake a service interruption for missing stock.

1. Supply a successful empty response for cup.
2. Repeat with a client error instead of product data.
3. Compare the completed states in the [trace](../evidence/checks.txt#L19-L22).

Expected a distinct failure state with a way to retry. Both paths ended with an empty list, suggestions enabled and loading off. The default renderer uses those values for its empty message. This is a state-level observation. Verify the actual wording on a running storefront, then retry online and check recovery.

## Q1 · What counts as input?

S05 sent two spaces to the search callback. The stub returned sample rows regardless of input, so this says nothing about real matches. Agree on trimming with the product owner before filing a defect.
