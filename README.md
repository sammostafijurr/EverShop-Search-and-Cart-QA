# EverShop manual testing and cart API checks

[Download the Excel report](reports/EverShop-Manual-Testing.xlsx?raw=true) · [Browse the cases on GitHub](reports/search-test-cases.csv)

The workbook separates manual image review, live test scenarios and isolated component checks. Filter the Cases sheet by status, then use the case IDs to look up the two bug reports in Findings.

A shopper types **vase**, then changes it to **cup**. If the first reply arrives last, which suggestions appear? In an isolated test of EverShop's search logic, the field still said cup but the suggestions switched back to Vase. [See the four state changes](evidence/checks.txt#L25-L28).

This portfolio revisits the product search exercise from my Ostad SQA course. It includes a fresh search test design and a separate local cart exercise. The exercises were rebuilt with AI assistance. No private course materials, client data or other students' results are included.

## Search test summary

**23 December 2026 · Hold sign-off.** Three failed checks point to two issues that need browser confirmation. The public demo returned a connection error before the home page loaded (ENV-01, ERR_HTTP2_PROTOCOL_ERROR). None of the live journeys has a result yet.

| Scope | Pass | Fail | Needs clarification | Blocked |
| --- | ---: | ---: | ---: | ---: |
| Search callbacks with simulated responses | 18 | 3 | 1 | 0 |
| Manual review of four published guide images | 12 | 0 | 0 | 0 |
| Live storefront | 0 | 0 | 0 | 18 |
| **52 checks** | **30** | **3** | **1** | **18** |

[Plan and ten questions](docs/plan.md) · [Test cases and results](docs/cases.md) · [Traceability matrix](docs/traceability.md) · [Two issue reports](docs/findings.md)

First confirm the stale suggestion and error states on a running build. Then run S35–S52 against a known catalog. For example, the results screenshot shows four cards and a total of five. A cropped screenshot cannot establish that a card is missing.

### Reproduce the component checks

Save the [pinned source](https://raw.githubusercontent.com/evershopcommerce/evershop/2112081444dbf7f54b98639d5ea55b0db4a2c1dc/packages/evershop/src/components/frontStore/catalog/SearchBox.tsx) as SearchBox.tsx outside this repository. With Node 24.24.0, run the following from the repository root.

```sh
node tools/check.mjs ../SearchBox.tsx
```

Compare stdout with the [saved trace](evidence/checks.txt). The script verifies the file digest before loading selected handlers. It substitutes local state setters, a mock client and a location object. It exercises input, timing, selection and URL handling. It does not render React, query the catalog or contact the demo. The verdicts come from comparing that trace with the case register. The visual checks link directly to the official images.

## Separate exercise · Cart quantities and totals

What happens to a cart when a shopper requests more than the available stock? [Run the local cart project](cart/README.md) to check the response and the stored rows after each request. All 17 HTTP and SQLite checks passed on two local runs. The [Postman collection](cart/cart.postman_collection.json) is available for manual replay. These results do not count toward EverShop coverage.
