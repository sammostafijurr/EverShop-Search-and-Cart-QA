# EverShop manual testing and search behaviour

[![CI](https://github.com/sammostafijurr/EverShop-Search-and-Cart-QA/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/sammostafijurr/EverShop-Search-and-Cart-QA/actions/workflows/ci.yml)

On pushes and pull requests, GitHub Actions runs `python cart/test_cart.py`. The 17 checks compare HTTP responses with the local SQLite state. The manual EverShop cases are tracked separately.

I revisited the product search exercise from my Ostad SQA course to answer a question about timing. If a shopper changes the search term while the first request is still in flight, which results do they see?

In a test with controlled responses, I searched for **vase**, then **cup**. The cup suggestions appeared first. When the slower vase response arrived, the field still said “cup” but the suggestions changed to “Vase”. [Follow the sequence in the test log](evidence/checks.txt#L25-L28).

[Excel report](reports/EverShop-Manual-Testing.xlsx?raw=true) · [Browse all 52 cases](docs/cases.md) · [CSV](reports/search-test-cases.csv) · [Bug reports](docs/findings.md)

## Results from 23 December 2026

| Scope | Pass | Fail | Needs clarification | Blocked |
| --- | ---: | ---: | ---: | ---: |
| Search callbacks with simulated responses | 18 | 3 | 1 | 0 |
| Manual review of four published guide images | 12 | 0 | 0 | 0 |
| Live storefront | 0 | 0 | 0 | 18 |
| **52 checks** | **30** | **3** | **1** | **18** |

Three failed checks point to two possible defects. S21 and S22 both show outdated suggestions. In S19, a failed request left the search in the same state as a successful request with no matches. Both findings need confirmation in a browser.

The demo returned `ERR_HTTP2_PROTOCOL_ERROR` before the home page loaded. I left S35–S52 blocked. The 12 visual checks only cover what was visible in the guide images. S05 stays open until the expected behaviour for a search containing only spaces is clear.

[Setup and test data](docs/plan.md) · [Requirements mapped to cases](docs/traceability.md)

## Run the isolated checks

Save the [pinned source](https://raw.githubusercontent.com/evershopcommerce/evershop/2112081444dbf7f54b98639d5ea55b0db4a2c1dc/packages/evershop/src/components/frontStore/catalog/SearchBox.tsx) as SearchBox.tsx outside this repository. With Node 24.24.0, run the following from the repository root.

```sh
node tools/check.mjs ../SearchBox.tsx
```

Compare the output with the [saved trace](evidence/checks.txt) and the expected results in the case list. The script verifies the source file’s digest and runs selected search handlers with a mock client. It does not render the storefront or query a live catalog.

## Shopping cart API practice project

The [Python and SQLite exercise](cart/README.md) checks how a local cart handles stock limits, invalid quantities and repeated requests. Its 17 checks are separate from the EverShop results.

I rebuilt these portfolio exercises with AI assistance using public references and sample data.
