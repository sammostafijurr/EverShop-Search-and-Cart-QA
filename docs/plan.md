# Search test plan

A shopper changes their mind halfway through typing. Will the suggestions still match what they see in the box? That is the highest-risk question here, because a stale suggestion can send the shopper to the wrong product.

**Scope** Guest search on the default storefront, from opening the header to choosing a variant and checking the cart. The independent cart exercise uses its own data. No orders, payments or changes to a shared store.

**Baseline** [EverShop search guide](https://evershop.io/docs/user-guide/storefront/browsing-and-search), [default header](https://github.com/evershopcommerce/evershop/blob/2112081444dbf7f54b98639d5ea55b0db4a2c1dc/packages/evershop/src/modules/catalog/pages/frontStore/all/SearchBox.tsx) and the [seed catalog](https://github.com/evershopcommerce/evershop/blob/2112081444dbf7f54b98639d5ea55b0db4a2c1dc/packages/evershop/src/bin/seed/data/products.json). Confirm the running catalog before comparing counts. The guide uses homeware, so this run uses cups and vases. A footwear store would need size and colour fixtures of its own.

## Ten questions before sign-off

1. Should a partial word such as cer suggest Ceramic, even if the results page only accepts whole words?
2. Should surrounding spaces be removed before counting characters?
3. Which fields are searchable besides product name and description?
4. Should cups match cup in this store's language?
5. Does search keep the category a shopper was browsing?
6. Do shoppers see an entry per colour or one entry per product family?
7. Should unavailable sizes or colours be hidden or labelled?
8. Which price should appear when a promotion is active?
9. What should happen if a request fails while earlier suggestions are visible?
10. Should closing search keep the last query when it reopens?

## How to run

Start with an English guest session, the default theme, autocomplete enabled and a known catalog. Use a clean cart on an authorized test store. Record build, browser, viewport and SKU. Compare names and SKUs rather than card position. Repeat keyboard checks on desktop and touch checks on a phone. Reset test cart data after use.

Run P1 cases first. R1–R5 comprise isolated handler checks, R6–R7 are manual reviews of published screenshots, and R8–R10 require a running storefront. The case register states the level of each check. The expected behaviour for stale data, errors and whitespace is a proposed acceptance criterion pending product review. Search matching follows the guide.

**Exit rule** No open P1 failures, all P1 journeys run on the target build and no remaining blocked checks without a documented decision. Capture a redacted screenshot or trace for each failure and rerun both its original case and its neighbouring boundary after a fix.
