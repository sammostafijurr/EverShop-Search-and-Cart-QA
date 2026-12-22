# Test cases and execution log

23 December 2026 · Each row is one check. Use the [plan](plan.md) for setup. The evidence column points to a trace line or an official reference image. Blocked means the live storefront could not be reached.

## R1 · Input boundaries

Call performSearch with each input and a 12-row stub.

| Case | Priority | Action or data | Expected | Observed | Verdict | Evidence |
|---|---|---|---|---|---|---|
| S01 | P2 | Empty string | No request or list | 0 calls, hidden | Pass | [Trace 1](../evidence/checks.txt#L1) |
| S02 | P1 | v | No request below two characters | 0 calls, hidden | Pass | [Trace 2](../evidence/checks.txt#L2) |
| S03 | P1 | va | One request at threshold | va sent once | Pass | [Trace 3](../evidence/checks.txt#L3) |
| S04 | P2 | vase | One request for full word | vase sent once | Pass | [Trace 4](../evidence/checks.txt#L4) |
| S05 | P2 | Two spaces | Clarify whether to trim | Whitespace forwarded | Review | [Trace 5](../evidence/checks.txt#L5) · Q1 |
| S06 | P2 | ☕ | One character stays below threshold | 0 calls, hidden | Pass | [Trace 6](../evidence/checks.txt#L6) |
## R2 · Suggestions and timing

Run the specified input or keyboard action with that stub.

| Case | Priority | Action or data | Expected | Observed | Verdict | Evidence |
|---|---|---|---|---|---|---|
| S07 | P1 | Return 12 items for va | Display at most ten | 10 retained | Pass | [Trace 3](../evidence/checks.txt#L3) |
| S08 | P1 | Type va then vas then vase within 300 ms | Send only the settled term | Only vase sent | Pass | [Trace 7](../evidence/checks.txt#L7) |
| S09 | P1 | Escape after suggestions appear | Close overlay and list | Both flags false | Pass | [Trace 8](../evidence/checks.txt#L8) |
## R3 · Submitted keyword

Type the term and press Enter. Decode the destination keyword.

| Case | Priority | Action or data | Expected | Observed | Verdict | Evidence |
|---|---|---|---|---|---|---|
| S10 | P1 | coffee cup | Space preserved | coffee+cup decoded correctly | Pass | [Trace 9](../evidence/checks.txt#L9) |
| S11 | P2 | thermos -black | Exclusion preserved | Minus and both words retained | Pass | [Trace 10](../evidence/checks.txt#L10) |
| S12 | P2 | A&B | No extra query field | Ampersand encoded as %26 | Pass | [Trace 11](../evidence/checks.txt#L11) |
| S13 | P2 | C++ | Preserve both plus signs | Both encoded as %2B | Pass | [Trace 12](../evidence/checks.txt#L12) |
| S14 | P2 | কাপ | Recover Bengali input | UTF-8 round trip matched | Pass | [Trace 13](../evidence/checks.txt#L13) |
| S15 | P2 | 100% | Preserve literal percent | %25 decoded correctly | Pass | [Trace 14](../evidence/checks.txt#L14) |
| S16 | P2 | cup#1 | Keep hash in keyword | %23 decoded correctly | Pass | [Trace 15](../evidence/checks.txt#L15) |
## R4 · Selection and response mapping

Select the item or supply the stated client response.

| Case | Priority | Action or data | Expected | Observed | Verdict | Evidence |
|---|---|---|---|---|---|---|
| S17 | P1 | Select suggestion with /vase URL | Use provided path and close | /vase, both flags false | Pass | [Trace 17](../evidence/checks.txt#L17) |
| S18 | P2 | Select A & B without a URL | Fall back to encoded title | keyword=A+%26+B | Pass | [Trace 18](../evidence/checks.txt#L18) |
| S19 | P2 | Return client error for cup | Distinguish failure from zero hits | Same state as valid empty response | Fail | [Trace 22](../evidence/checks.txt#L22) · F2 |
| S20 | P2 | Supply $15 regular and $12 special | Show special price | Mapped $12 | Pass | [Trace 24](../evidence/checks.txt#L24) |
## R5 · Concurrent requests

Hold the first response, settle the next input, then release the first response.

| Case | Priority | Action or data | Expected | Observed | Verdict | Evidence |
|---|---|---|---|---|---|---|
| S21 | P1 | vase delayed then cup completes | Keep Cup visible | Vase replaces Cup | Fail | [Trace 26](../evidence/checks.txt#L26) · F1 |
| S22 | P1 | vase delayed then shorten to v | Keep suggestions hidden | Vase reopens list | Fail | [Trace 28](../evidence/checks.txt#L28) · F1 |
## R6 · Suggestion screenshot

Inspect image A against the seed catalog.

| Case | Priority | Action or data | Expected | Observed | Verdict | Evidence |
|---|---|---|---|---|---|---|
| S23 | P2 | Check vase term against all rows | Every visible title includes vase | All three match | Pass | [A](https://evershop.io/img/user-guide/storefront/browsing-and-search-search-box.webp) |
| S24 | P2 | Compare colour labels | Distinct variants | Green, black and white | Pass | [A](https://evershop.io/img/user-guide/storefront/browsing-and-search-search-box.webp) |
| S25 | P2 | Check price consistency against seed | All vase variants cost $25 | Three prices at $25 | Pass | [A](https://evershop.io/img/user-guide/storefront/browsing-and-search-search-box.webp) |
| S26 | P2 | Check thumbnails against names | Colour matches each label | Three matching thumbnails | Pass | [A](https://evershop.io/img/user-guide/storefront/browsing-and-search-search-box.webp) |
| S27 | P2 | Check dismissal affordance | Visible close control | X at upper right | Pass | [A](https://evershop.io/img/user-guide/storefront/browsing-and-search-search-box.webp) |
## R7 · Results and detail screenshots

Compare the labelled reference images.

| Case | Priority | Action or data | Expected | Observed | Verdict | Evidence |
|---|---|---|---|---|---|---|
| S28 | P2 | Compare black in breadcrumb and heading | Same term | Both say black | Pass | [B](https://evershop.io/img/user-guide/storefront/browsing-and-search-results.webp) |
| S29 | P2 | Check refinement input | Previous term remains editable in appearance | black visible in field | Pass | [B](https://evershop.io/img/user-guide/storefront/browsing-and-search-results.webp) |
| S30 | P2 | Compare total with seed black SKUs | Five matches in heading | Five reported, four cards visible in crop | Pass | [B](https://evershop.io/img/user-guide/storefront/browsing-and-search-results.webp) |
| S31 | P2 | Compare first thermos price to detail | Same displayed price | $35 in both | Pass | [B](https://evershop.io/img/user-guide/storefront/browsing-and-search-results.webp) + [D](https://evershop.io/img/user-guide/storefront/browsing-and-search-product.webp) |
| S32 | P2 | Check selected variant identity | Black product and corresponding SKU | Black selected, THERMO-005-BLK | Pass | [D](https://evershop.io/img/user-guide/storefront/browsing-and-search-product.webp) |
| S33 | P2 | Inspect cups empty heading | Zero and original term visible | Zero for cups | Pass | [C](https://evershop.io/img/user-guide/storefront/browsing-and-search-no-results.webp) |
| S34 | P2 | Inspect empty body | Explicit empty message and no visible product cards | Empty message under heading | Pass | [C](https://evershop.io/img/user-guide/storefront/browsing-and-search-no-results.webp) |
## R8 · Live query behaviour

Run in a seeded guest session.

| Case | Priority | Action or data | Expected | Observed | Verdict | Evidence |
|---|---|---|---|---|---|---|
| S35 | P1 | Open search from home and type vase | Focus moves to field and suggestions appear | Demo unavailable | Blocked | ENV-01 |
| S36 | P2 | Press Escape then reopen and close with X | Both methods dismiss search | Demo unavailable | Blocked | ENV-01 |
| S37 | P1 | Search cup then CUP | Same set of three seeded cup SKUs | Demo unavailable | Blocked | ENV-01 |
| S38 | P2 | Search cer | No match for a partial token | Demo unavailable | Blocked | ENV-01 |
| S39 | P2 | Search cups | No automatic stemming to cup | Demo unavailable | Blocked | ENV-01 |
| S40 | P1 | Search coffee cup then cup coffee | Identical SKU sets | Demo unavailable | Blocked | ENV-01 |
| S41 | P2 | Search microwave | White cup included by description | Demo unavailable | Blocked | ENV-01 |
| S42 | P2 | Search thermos -black | White and yellow thermoses only | Demo unavailable | Blocked | ENV-01 |
| S43 | P1 | Search an unknown term then replace it with vase | Empty state clears and vase results appear | Demo unavailable | Blocked | ENV-01 |
| S44 | P2 | Submit an empty header search | Guest returns to home per route logic | Demo unavailable | Blocked | ENV-01 |
## R9 · Live navigation and discovery

Start with the search overlay unless another state is specified.

| Case | Priority | Action or data | Expected | Observed | Verdict | Evidence |
|---|---|---|---|---|---|---|
| S45 | P1 | Enter black and compare heading to complete grid | Count equals distinct results across pages | Demo unavailable | Blocked | ENV-01 |
| S46 | P1 | Use keyboard Tab then Enter on a suggestion | Matching detail page opens | Demo unavailable | Blocked | ENV-01 |
| S47 | P2 | Search from a category and inspect breadcrumb | Search route and current keyword visible | Demo unavailable | Blocked | ENV-01 |
| S48 | P2 | Refresh a submitted search | Same term and matching products restored | Demo unavailable | Blocked | ENV-01 |
| S49 | P1 | Tap a suggestion on a narrow mobile viewport | Correct product opens without horizontal scrolling | Demo unavailable | Blocked | ENV-01 |
## R10 · Variant and cart handoff

Use an empty test cart and follow the three steps in order.

| Case | Priority | Action or data | Expected | Observed | Verdict | Evidence |
|---|---|---|---|---|---|---|
| S50 | P1 | Open black thermos from results and select yellow | Title and SKU change to yellow | Demo unavailable | Blocked | ENV-01 |
| S51 | P1 | Add one yellow thermos to an empty test cart | Cart shows yellow variant at quantity one | Demo unavailable | Blocked | ENV-01 |
| S52 | P1 | Open cart and remove the test item | Cart returns to empty | Demo unavailable | Blocked | ENV-01 |
