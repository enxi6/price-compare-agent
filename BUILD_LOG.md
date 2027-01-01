# Public Build Log (Build in Public)

This file is the vehicle for "open-sourcing the whole process": what was done at each step,
why, and how it turned out — recorded truthfully, including ugly numbers.

## 001 — 2026-10-31: Project kickoff

- Trigger: reading Stripe CEO Patrick Collison's 2026-10-09 long post (personal agents
  comparing prices for buyers, rewarding good products), and deciding to build the
  "price comparison" piece hands-on.
- Done today:
  - Repository skeleton: README / PLAN / ARCHITECTURE / DECISIONS / LICENSE / CONTRIBUTING
  - Minimal compare core + mock merchants + tests; `python3 -m price_agent.cli compare` runs
  - Five non-negotiable principles set (see DECISIONS 001–005)
- Current status: skeleton runs, merchants are mock data; real merchant integration not started.
- Pending: how to publish the public GitHub repository, first category, target market
  (defaults: United States + standardized electronics models).
- Next: Phase 1 same-product identifier normalization + landed total price + transparent bill;
  first define a 20-model eval set.

## 002 — 2026-10-31: Phase 1 kickoff (eval set + identifier matching + catalog snapshot)

- User said "start" without changing defaults: proceeding per DECISIONS 005 (US market,
  standardized electronics models).
- GitHub public repository created: https://github.com/enxi6/price-compare-agent (Public),
  13 Phase 0 files uploaded via the web UI; note that local git history and remote upload
  history are out of sync — Phase 1 uses local commits only, and the history difference must
  be handled before pushing (see pending items at the end).
- Done today:
  - 20-model eval set (`price_agent/catalog.py`): 6 identifiers verified (UPC/MPN per retailer
    or manufacturer pages, with variants pinned by color/version — XM5 black vs silver, AirPods
    Lightning vs USB-C, and MX Master 3S versions each have different UPCs; mixing them is an
    error); the other 14 identifiers left blank pending verification, never invented.
  - Identifier matching module (`price_agent/identity.py`): only identifier matches enter the
    main ranking; GTIN-14 and UPC-12 can match after normalization; title similarity goes to
    the suspected table only.
  - Tier-1 adapter (`price_agent/adapters_shopify.py`): Shopify store public product JSON
    endpoint; shipping/tax never invented (shipping unknown, tax 0); raises an error and stops
    when blocked; tests use stub data, no network.
  - Catalog snapshot (`data/eval_snapshots.json`, Meta Catalog collected 2026-10-31): 12 real
    quotes covering 5 verified models; Buds2 Pro white has no clean quote — a coverage gap,
    not $0. The catalog source provides no UPC, so all snapshot quotes land in the suspected
    table with 0 in the main ranking — the rule working as designed, not a bug; the next step
    needs a source that returns identifiers (official API/feed) to raise the match rate.
  - CLI gains `compare --model` and `eval`: `eval` now reports 20 models, 6 verified,
    5 with snapshots, 12 quotes, 0 matched, 12 suspected.
  - Tests grew from 8 to 18, all passing; also fixed the first commit accidentally including
    `__pycache__` (added .gitignore and removed it from the index).
  - Caught anti-gaming examples recorded in the snapshot's excluded_traps: T-Mobile's Bose
    $37.50 is a monthly-installment price, Switch bundles, refurbished units, color mismatches,
    and variant mismatches — ready-made Phase 2 anti-gaming cases.
- Ugly numbers recorded truthfully: 0% match rate, snapshot coverage 5/20, identifiers verified 6/20.
- Pending: how to merge local commits with the remote upload history (decide before pushing);
  Shopify adapter not yet connected to a real store (store domain and product handle must be
  verified first; URLs must not be guessed); 14 remaining model identifiers pending verification.

## 003 — 2026-10-31: First identifier-verification wave (6/7) + live-store CLI

- First wave of 7 models, 6 verified; verified total rises from 6 to 12:
  - WF-1000XM5 Black (WF1000XM5/B): UPC 027242925601 (Adorama + Amazon US + Abt + eBay agree;
    international and bundle UPCs differ and were excluded).
  - AirPods 4 USB-C (MXP63LL/A): UPC 195949688522 (Adorama + B&H + Amazon US agree;
    India version and ANC version are different products and were excluded).
  - Watch SE 2 40mm GPS Midnight (MXE93LL/A): UPC 195949641756 (Micro Center, single source;
    band size unconfirmed in the source and noted on the entry; other colors/bands/cellular/years
    each have different UPCs).
  - Kindle Paperwhite 16GB 2024 Black (B0CFPL6CFY): UPC 840268942847 (PBTech NZ/AU, single seller).
  - MX Keys S: correction — 920-011559 is Pale Grey, not Graphite (Graphite is 920-011406);
    entry renamed and pinned to Pale Grey, UPC 097855187857.
  - Switch Lite Turquoise (HDHSBAZAA): UPC 045496882266 (eBay + Desertcart + Ubuy agree;
    Canada refurbished code excluded).
  - Not verified: Keychron K8 Pro — the direct store uses SKUs (K8P-G1 etc.) rather than UPC,
    and SKUs vary by configuration; the K8 (non-Pro) UPC must not be reused; entry stays pending
    with the reason written down.
- CLI gains `compare --model … --shopify store/handle`: full chain from live-store public product
  JSON → identifier matching → ranking works; stops with an error when blocked, no workarounds.
- Keychron live-store endpoint verification handed to a read-only browser check (store
  www.keychron.com, handle keychron-k8-pro-qmk-via-wireless-mechanical-keyboard, from a search
  result URL); results to be logged when they return; this commit contains no unverified
  live-store claims.
- Tests still 18, all passing; eval now reports 20 models, 12 verified, 5 with snapshots,
  12 quotes, 0 matched, 12 suspected.
- Pending: second wave of 7 model identifiers; Keychron endpoint verification result; local vs
  remote history merge.

## 004 — 2026-10-31: Second identifier-verification wave (6/7), eval set 18/20

- Second wave of 7 models, 6 verified; verified total rises from 12 to 18:
  - Xbox Wireless Controller Carbon Black Series X|S (1914): UPC 196388518159 (PayMore + eBay
    agree; the older QAT-00001 code and another PayMore code excluded as different versions).
  - Quest 3S 128GB (SK-1000926-01): UPC 815820025825 (B&H + Amazon US + PayMore agree;
    Singapore, New Zealand, and refurbished SKUs each differ).
  - Anker 737 120W US plug (A2148): UPC 194644099008 (Swiftsly + Ubuy agree;
    EAN 0194644099008 is the same code in GTIN form; the UK-plug version is a different reference).
  - Magic Mouse USB-C White (MXK53AM/A): UPC 195949655883 (Apple official;
    NZ code and Black version excluded).
  - G Pro X Superlight 2 Black (910-006630): EAN 5099206104525 (multiple EU retailers agree;
    US UPC not separately confirmed, so the GTIN-family EAN is used; 910-006631 differs only in
    regional packaging).
  - Pixel Buds Pro 2 Porcelain US (GA05760-US): UPC 840244604448 (B&H + DirectDial agree;
    the 840244604516 group and AU code are other regional versions).
  - Not verified: DualSense White — three-way UPC conflict (Amazon US 711719574293, NZ/AU
    PBTech 711719575856, other 711719541080); no clean consistent value, so left blank pending
    a second check against a US manufacturer/retailer page.
- Eval set remaining pending: only 2 — Keychron K8 Pro (SKU-based) and DualSense White (UPC conflict).
- Tests still 18, all passing; eval now reports 20 models, 18 verified (snapshot quotes still
  12, matches still 0, because newly verified models have no snapshot quotes yet — identifiers
  are ready, the next step is adding quote sources for them).
- Keychron endpoint browser verification result still not returned; still blocked — no chasing,
  no duplicate dispatch.

## 005 — 2026-10-31: Keychron live-store endpoint verified, eval set 19/20

- Read-only browser verification (nothing added to cart, no sign-in, no purchase): Keychron's
  official-store public product JSON (keychron-k8-pro-qmk-via-wireless-mechanical-keyboard)
  loads fine with no blocking; title Keychron K8 Pro QMK/VIA Wireless Mechanical Keyboard,
  31 variants in total.
- Key correction: the earlier statement "Keychron uses SKUs, not UPC" was wrong — every variant
  in the JSON carries a barcode, e.g. K8P-G1 (Black, Fully Assembled Hot-Swappable, White
  Backlight, Gateron G Pro Red) barcode 4895248806837, K8P-G2 4895248806844. The K8 Pro entry
  is now pinned to the K8P-G1 configuration and promoted to verified; verified total rises to
  19/20, leaving only DualSense White (UPC conflict).
- One real bug: the endpoint's variant objects carry no available field; the old adapter logic
  treated a missing field as out of stock, sinking all variants to the bottom. Fixed: a missing
  field = stock not asserted (treated as listed), with the CLI live-store path printing a note
  that stock must be verified on the product page; regression test added.
- Tests grew from 18 to 19, all passing.
- Pending: DualSense White UPC conflict second check; local vs remote history merge.

## 007 — 2026-10-31: Apple model cluster joins the eval set (8/8 verified)

- After user approval, 8 Apple models added, each pinned to a base configuration + color part
  number; eval set grows from 20 to 28, verified from 19 to 27, leaving only DualSense White pending:
  - MacBook Air 13 M4 Starlight (MW0Y3LL/A): UPC 195949837197
    (eBay + Bestpeek agree; Best Buy US confirms the MPN).
  - MacBook Air 15 M4 Sky Blue (MC7A4LL/A): UPC 195949893162 (two distinct eBay listings agree).
  - MacBook Pro 14 M4 Space Black (MW2U3LL/A): UPC 195949507786
    (two distinct eBay listings + Back Market agree; UK/AU suffixes are regional).
  - Mac mini M4 (MU9D3LL/A): UPC 195949080296 (many distinct listings agree).
  - iPad A16 Silver (MD3Y4LL/A): UPC 195950086232 (Best Buy bundle pages + eBay agree).
  - iPad Air M3 Purple (MCA04LL/A): UPC 195949997952 (two distinct listings agree).
  - iPad Pro M4 Space Black (MVV83LL/A): UPC 195949222467 (many distinct listings agree).
  - AirPods Max USB-C Midnight (MWW43AM/A): UPC 195949543890
    (Best Buy US + many eBay listings agree; another code from an eBay catalog page excluded).
- Lesson of this wave: for Apple, color = a different part number, so entries must pin color;
  Wi-Fi + Cellular versions, the Lightning version, and regional-suffix versions are all different
  SKUs and were excluded in the source notes.
- iPhone still excluded (carrier financing / network lock makes "cheapest" non-comparable);
  an Apple showcase page is deferred to Phase 4; next step is adding quote sources for the Apple
  cluster (Apple's own site, Amazon, and Best Buy are not Shopify — new adapters needed).

## 008 — 2026-10-31: Apple quote-source first test — Meta Catalog is not enough

- Ran Meta Catalog against the 8 Apple part numbers: 50 results, only 3 survive curation into
  the snapshot (data/eval_snapshots_apple.json; eval: 28 models, 3 with quotes):
  iPad A16 Silver Abt $427, iPad Pro M4 Space Black Staples $1,023.99,
  AirPods Max Midnight P.C. Richard $449.98.
- Excluded traps and new findings of this wave: PayMore storefront quotes whose condition is not
  asserted as new (suspected used/refurbished) all excluded; open-box, drop-shippers, and
  non-US merchants excluded; M5-generation MacBooks are already out, so M4 entries are
  previous-generation and their clearance-price context differs; MacBook Air/Pro M4 base configs
  and iPad Air M3 Purple 128GB have 0 clean new-unit quotes in this batch — a coverage gap,
  not a price signal.
- Conclusion: Meta Catalog alone cannot carry Apple new-unit pricing; the real adapter work
  (Best Buy / B&H / Amazon official channels or browser read-only verification) is still pending;
  snapshot quotes all carry identifier=None and by rule can only enter the suspected table.
- Pending: DualSense White UPC conflict second check; local vs remote history merge.

## 009 — 2026-10-31: Retailer-page check — M4 Air 13 discontinued as new

- Read-only browser check (nothing added to cart, no sign-in, no purchase; both sites reachable,
  no blocking): MacBook Air 13 M4 Starlight (MW0Y3LL/A) shows as no longer sold new at both
  Best Buy US and B&H (Best Buy: "no longer available in new condition";
  B&H: "No Longer Available", noting a used model exists, which is not cited under the
  new-unit criterion).
- Significance: M4 entries' live new-unit quote coverage at major retailers will naturally decay,
  which explains part of the gap in 008; adapters must be able to express the "discontinued"
  state rather than going silent when no price is available or substituting a similar model.
  M5 prices appearing on B&H search pages must never be mixed into this SKU.
- Next: re-test with a current model (iPad A16 Silver MD3Y4LL/A) at the same two stores to verify
  whether the adapter pattern holds on an in-stock SKU; whether M4 entries become clearance
  tracking or gain M5 successors is for the user to decide.

## 010 — 2026-10-31: Current-model re-test passes — iPad A16 $399 at both stores

- Read-only browser re-test (nothing added to cart, no sign-in, no purchase; both sites
  reachable, no blocking): iPad A16 Silver 128GB Wi-Fi (MD3Y4LL/A) new standalone units are $399
  at both Best Buy and B&H (comparable value $449, saving $50), both in stock; Best Buy free
  shipping is the browser-location rate (not the user's address); B&H shipping is charged
  separately and the delivered total was not verified (no checkout entered).
- Excluded confounders: the 256GB model at $499, open-box/refurbished price ranges, and B&H's
  AppleCare+ bundle at $478 — none mixed into the standalone price. The B&H quote is noted as
  ending 10-31 23:59 ET, limited quantity — a promotional price, not an everyday price.
- Snapshot updated (data/eval_snapshots_apple.json; eval: 3 with quotes, 5 quotes total):
  iPad A16 compare output shows Best Buy $399 = B&H $399 tied, Abt $427; because catalog sources
  provide no UPC, snapshot quotes can still only enter the suspected table — the rule working.
- Conclusion: retailer pages as browser-verified quote sources (Tier 4) hold on current SKUs;
  but turning HTML scraping into automatic adapters is fragile and risks tripping retailer
  limits, so no Best Buy/B&H scraper adapters are built at this stage — snapshots + browser
  verification are the right shape for this tier. Automatic fetching must go through official
  channels (requiring API access) — a separate decision.

## 011 — 2026-10-31: Apple cluster refreshed — discontinued generations replaced with current models

- User-confirmed replacement list (DECISIONS 006: in-sale new products only;
  9 replaced, 3 kept; eval set still 28 models, verified identifiers 27 -> 26):
  - MacBook Air 13 M4 Starlight MW0Y3LL/A -> M5 13 Midnight MDHE4LL/A,
    UPC 195950690200 (Best Buy US SKU 6397846 + B&H agree).
  - MacBook Air 15 M4 Sky Blue MC7A4LL/A -> M5 15 Midnight MDVH4LL/A,
    UPC 195950697087 (Best Buy US SKU 6571043 + eBay listings).
  - MacBook Pro 14 M4 Space Black MW2U3LL/A -> M6 14 Space Black MHWT4LL/A,
    16GB/1TB, $1,999, pre-order shipping 2026-11-06; UPC not yet published,
    so the entry stays pending with empty identifiers (never matched)
    until a retailer listing states the UPC. User chose the M6 base over
    the in-stock M5 24GB/1TB (MDE34LL/A, Best Buy $2,049).
  - Mac mini M4 MU9D3LL/A -> M6 MHQK4LL/A, UPC 195951021089 (Adorama spec
    table, single source; Best Buy US SKU 6566933 confirms the MPN).
  - iPad Air M3 Purple MCA04LL/A -> M4 11 Space Gray MH304LL/A,
    UPC 195950823578 (eBay US + Amazon-derived listings; Best Buy US
    SKU 6586895 confirms the MPN; OnBuy code 195950823516 excluded as a
    suspected non-US variant).
  - iPad Pro M4 Space Black MVV83LL/A -> M5 11 Space Black MDWK4LL/A,
    UPC 195950395419 (Micro Center SKU 941617 + multiple listings;
    single-seller eBay code 195950391077 excluded).
  - AirPods Max USB-C Midnight MWW43AM/A -> AirPods Max 2 Midnight MHWK4AM/A,
    UPC 195951039060 (Abt + Best Buy US SKU 6494847).
  - AirPods Pro 2 Lightning MQD83AM/A -> AirPods Pro 3 MFHP4LL/A,
    UPC 195950543698 (Best Buy US SKU 6376563 + eBay GTIN agree).
  - Watch SE 2 40mm GPS Midnight MXE93LL/A -> Watch SE 3 GPS 40mm Midnight
    MEH94LW/A, UPC 195950387070 (multiple eBay listings agree; Best Buy's
    current GPS 40mm Midnight listings are Navy Blue band variants, band
    detail to pin at snapshot time).
  - Kept (still current): iPad A16 Silver MD3Y4LL/A, AirPods 4 MXP63LL/A
    (Best Buy in stock), Magic Mouse USB-C MXK53AM/A (Best Buy/B&H in stock).
- Keys renamed to the new generations (e.g. apple-macbook-air-13-m4 ->
  apple-macbook-air-13-m5) so old snapshot quotes cannot silently attach
  to new models. The Apple snapshot (data/eval_snapshots_apple.json) still
  holds quotes for the retired models and needs a fresh collection round
  for the new ones; it is dated evidence and was not edited here.
- Test update: test_eval_set_shape now expects 26 verified and pending ==
  {sony-dualsense-white, apple-macbook-pro-14-m6}.
- Non-Apple entries were not re-checked for discontinuation in this pass.
- Also fixed in passing: the catalog module docstring said 20 models (stale
  since the set grew to 28), and a stale "pending" section header above
  already-verified entries.

## 012 — 2026-10-31: Fresh quote collection for the new Apple generation

- First quote round for the 9 replacement + 3 kept Apple models (011 swapped the
  keys; the old Apple snapshot still holds retired-model quotes and was left
  untouched as dated evidence). New file: data/eval_snapshots_apple_2026-10-31.json.
- Method, same as 008/010: Meta Catalog first (2 batches, 100 raw listings),
  then read-only browser verification for the gaps. No cart, no sign-in, no
  checkout. URLs cleaned of fbclid/utm; shipping unknown, tax not included,
  stock not asserted by the snapshot.
- Result: 23 quotes across 11 of 12 Apple models. Per model:
  - Air 13 M5 Midnight: Abt $1,234, CDW $1,319 (Meta Catalog, authorized retailers).
  - Air 15 M5 Midnight: Best Buy $1,349 in stock, save $150 off $1,499 (browser).
  - Pro 14 M6 Space Black: Best Buy $1,999 PRE-ORDER, release 2026-11-06 (browser).
    The page is the exact config returned by searching Best Buy for MHWT4LL/A;
    the part number itself was not shown in the visible model field, and the
    free $100 e-gift card offer was not netted into the price.
  - Mac mini M6: Abt $899 (Meta Catalog).
  - iPad Air M4 Space Gray: B&H $699, Abt / RC Willey / Staples $749,
    Quill $823.99 (page-verified new standalone).
  - iPad Pro M5 Space Black: BJ's $1,099.99, Walmart $1,150, Staples $1,199,
    Quill $1,228.49.
  - AirPods Max 2 Midnight: Best Buy $499, Staples $549.
  - AirPods Pro 3: Staples $249.
  - iPad A16 Silver: Best Buy $399, B&H $399 (both promos ending 2026-10-31
    23:59 ET / "deal ends tomorrow" — valid at collection time, stale after 24h
    per snapshot rules), Abt $427.
  - AirPods 4: Abt $109.99, Staples $129.
  - Magic Mouse USB-C: Staples $79.
- Coverage gap, kept honest: Watch SE 3 (apple-watch-se3-40mm) has 0 quotes.
  Apple.com configurator shows $249 for a 40mm GPS Midnight case + S/M Sport
  Band, but the band is labeled "Navy Blue" there and MEH94LW/A is not displayed
  on the page, so the quote was NOT attached to the pinned entry. Best Buy's
  S/M and M/L Navy Blue variants are different part numbers and were not
  substituted. The pinned band-color mapping needs one part-number-level check.
- Rejected claims worth recording:
  - Quill catalog-feed iPad Air $600.99: the product page shows $823.99 new
    standalone. The feed price was not carried into the snapshot.
  - DataVision $898 mini / $249 Pro 3: excluded because the listings do not
    assert new condition (same rule as the PayMore storefronts in 008).
  - Non-US merchants (ar-lb.com, syscom.com.lb) and title/URL variant
    mismatches (Clemson "Midnight" title vs "Sky Blue" URL slug; sigmatiendas
    256GB title vs 512GB MDWM4LL/A URL) excluded.
- Verification: `eval --snapshot data/eval_snapshots_apple_2026-10-31.json`
  reports 28 models, 11 with snapshot quotes, 23 total quotes, 0 identifier
  matches (expected: snapshot offers carry identifier=None, so all 23 land in
  the suspected table, never the ranking). Tests: 19 passed.
- Still open: Watch SE 3 band mapping (above); M6 Pro UPC (pending until
  post-launch retailer pages show it); DualSense White UPC conflict.

## 013 — 2026-10-31: Non-Apple quote round — Phase 1 coverage now 25 of 28

- Same method as 012 (Meta Catalog 3 batches, 150 raw listings; Keychron
  official-store adapter; read-only browser verification; no cart, no sign-in).
  New file: data/eval_snapshots_nonapple_2026-10-31.json (18 quotes, 10 models).
  The 4 models already quoted in data/eval_snapshots.json (Sony XM5, Bose QC
  Ultra 2, Switch OLED, MX Master 3S, collected the same day) were not
  duplicated; all four are manufacturer-current, so the discontinuation check
  for them is today's own listings.
- Per model (new-unit, shipping unknown, tax excluded):
  - WF-1000XM5 Black: Suncoast Audio Direct $299.99.
  - DualSense White: PlayStation Direct $74, Kohl's / Macy's / GameStop /
    Best Buy $74.99 (5 quotes).
  - Xbox Carbon Black 1914: Newegg $49, MaxLevel $49.99.
  - Quest 3S 128GB: Abt / B&H $349.99 (four US retailers agree on $349.99;
    bundle, 256GB, Business, and refurbished rows excluded).
  - Switch Lite Turquoise: Walmart $229, NFM $229.99.
  - MX Keys S Pale Grey 920-011559: ThinkEdu $138.99 (the $109.99 "for Mac"
    row is 920-011622, a different SKU, excluded).
  - G Pro X Superlight 2 Black: Sweetwater / Logitech G direct $159.99
    (all DEX / SE / 2c variants and open-box excluded).
  - Kindle Paperwhite 16GB 2024 Black: Best Buy $199.99 — this resolves a
    feed conflict (the same Best Buy URL appeared at $199.99 and $229.99;
    the page shows $199.99 new standalone, $229.99 is marketplace range).
  - Pixel Buds Pro 2 Porcelain: Best Buy $169.00 (Holiday Deal, GA05760-US
    confirmed; the B&H $229.99 catalog row was the Hazel variant, excluded).
  - Keychron K8 Pro K8P-G1: official store $49.99 after a $25 discount off
    $74.99 list. The store CLI identifier-matched this variant (EAN
    4895248806837) — the only live identifier match so far; the snapshot
    format carries identifier=None, so it lands in the suspected table here.
    That is a format limitation, not a data problem.
- Three models still without quotes, each for a different stated reason:
  - Buds2 Pro White (SM-R510NZWAXAR): discontinued as new. B&H search says
    "no longer available", Best Buy shows only Buds3/Buds4 plus a sold-out
    refurbished Graphite unit, Samsung US has no model page. Per DECISIONS
    006 there is NO auto-swap: the replacement (Buds3 Pro? drop the entry?)
    needs a user decision. SM-R510NLVAXAR is a different regional suffix
    and was not substituted.
  - Anker 737 120W (A2148): gap, NOT declared discontinued. Not found on
    Anker US or Best Buy pages; Amazon US refused AI-agent access and was
    treated as unavailable, not bypassed. Needs one more check before any
    discontinuation claim.
  - Watch SE 3 (Apple): still 0 new-unit quotes, but the mapping question
    moved: a Best Buy refurbished listing displays MEH94LW/A for exactly
    GPS 40mm Midnight, S/M, Midnight Sport Band. Refurbished is excluded
    per DECISIONS 006, so this corroborates the mapping in the catalog
    notes without becoming a quote.
- Two identifier findings, neither silently resolved:
  - DualSense UPC conflict is now FOUR codes: the Best Buy spec-comparison
    table gives 711719023197 for the standard White column (other columns:
    Chroma Teal 711719022497, GTA VI LE 711719072683, 007 LE 711719027119).
    Entry stays pending; the tiebreaker (physical box barcode or a Sony
    spec sheet) is still missing. Catalog notes updated with all four.
  - G Pro X Superlight 2 SKU question: Logitech's US store URL for the
    $159.99 Black mouse shows 910-006628, while the eval entry pins
    910-006630 from EU retailers. Flagged in the snapshot traps, NOT
    changed in the catalog — the URL slug alone is not conclusive proof
    the US SKU differs.
- Verification: eval on the new file reports 10 models with quotes, 18 total
  quotes, 0 identifier matches (expected: snapshot offers carry no
  identifier). Combined coverage across the three snapshot files is now
  25 of 28 models (main 4 + Apple 11 + non-Apple 10). Tests: 19 passed.
  One self-inflicted syntax slip (a stray parenthesis in the catalog edit)
  was caught by the test run and fixed before commit.

## 014 — 2026-10-31: Buds2 Pro retired, Buds4 Pro White takes its place (user-confirmed)

- Trigger: BUILD_LOG 013 found the Buds2 Pro US white model discontinued as
  new. The user chose Buds4 Pro over Buds3 Pro and over dropping the entry
  (DECISIONS 009).
- New entry: samsung-buds4-pro-white — Galaxy Buds4 Pro, White, US version
  SM-R640NZWAXAR (released 2026-03-11, MSRP $249.99). Old key
  samsung-buds2-pro-white is retired, never reused; no quote carried over.
  No test referenced the old key, so no test change was needed.
- Identifier: UPC 198957273582, agreed by three sources — Best Buy spec
  page, a distributor catalog (GTIN 0198957273582, the same code), and
  T-Mobile's URL sku. Entry status: verified (26 verified identifiers
  maintained: one out, one in).
- Quotes (new file data/eval_snapshots_buds4pro_2026-10-31.json, 3 quotes):
  Samsung direct $249.99, B&H Photo $249.99, Abt $249.99. Excluded: a
  DataVision row whose title said White SM-R640NZWAXAR but whose URL slug
  said Black SM-R640NZKAXAR; an Ayoub $162 row with a truncated model
  code; the Amazon SM-R640NZWFXAR variant; MEA / Latino Americana
  suffixes; Buds4 non-Pro rows; open-box rows.
- Eval on the new file: 1 model with quotes, 3 total quotes, 0 identifier
  matches (expected, snapshot format). Combined coverage across all four
  snapshot files is now 26 of 28 models; still missing: Anker 737 (gap,
  not declared discontinued) and Watch SE 3 (0 new-unit quotes).
- Tests: 19 passed.

## 015 (2026-10-31): Superlight 2 US identifier corrected (DECISIONS 010)

- The eval entry pinned the European reference (910-006630 / EAN
  5099206104525). Re-checking against US sources: Abt (US) Model
  910-006628 + UPC 097855177797 + Black, DirectDial MFG part + UPC
  agreement, Best Buy Canada Model 910-006628 Black, Logitech G US store
  URL 910-006628. Entry corrected to MPN 910-006628 / UPC 097855177797;
  key unchanged; the two $159.99 quotes stand, and the Logitech G quote
  now identifier-matches its own entry instead of contradicting it.
- The superseded European reference stays recorded in DECISIONS 010, not
  deleted. The dated 2026-10-31 non-Apple snapshot file is left untouched
  (append-only record); its trap note describing the old flag is now
  historical.
- Tests: 19 passed (re-run after the edit).

## 016 (2026-10-31): Anker 737 re-check — still no qualifying US offer (DECISIONS pending)

- Meta Catalog (40 results, USD, Anker-restricted) returned two 737 rows
  worth checking: Ayoub Computers $99 and Newegg $158.58. Both failed
  browser verification 2026-10-31 20:09-20:11 PT (read-only, no cart):
  Ayoub is fulfilled from Lebanon with prices excluding 11% VAT, MPN
  A2148311 (not the pinned A2148111), plug type unstated — not a US
  offer. Newegg is third-party marketplace seller TECHVAULT shipping
  from China, no condition label, no MPN/UPC, title omits brand and
  color, brand-path mismatch, wrong category — excluded on five
  independent grounds.
- Supporting traces, none qualifying: ShopAbunda lists the charger but
  out of stock; Bluum (distributor) lists A2148111 with no price or
  stock asserted; Anker AU single unit sold out. The charger is alive
  internationally (EG/PK/BD/KE/MY/PT/AU listings) but no US new-unit
  offer qualifies as of 2026-10-31.
- Entry keeps 0 quotes. No auto-replacement per DECISIONS 006: the
  entry's fate (keep as documented gap / replace with a current Anker
  model / drop) is a user decision, requested 2026-10-31.
- DualSense note updated in the same round: fifth UPC code 711719541226
  (eBay + refurbished store); Amazon/Camel code 711719574293 tied to
  model CFI-ZCT1W. Still no tiebreaker; entry stays pending.
- Tests: 19 passed (re-run after the edits).

## 017 (2026-10-31): Watch SE 3 first new-unit quote — BJ's $239.99, mapping confirmed

- Meta Catalog (Apple-restricted, USD) returned the exact configuration;
  browser verification 2026-10-31 20:10-20:12 PT (read-only, no
  sign-in, no cart) confirmed: Apple Watch SE 3 (GPS) 40mm Midnight
  Aluminum Case with Midnight Sport Band - S/M, $239.99, Condition New,
  Model Number MEH94LW/A, UPC 195950387070. The price was visible to a
  non-signed-in visitor and not labeled member-only. This independently
  confirms the MEH94LW/A mapping that previously rested only on a
  refurbished listing, and confirms the entry's UPC.
- Fulfillment is mixed and recorded as such, not simplified: Free
  Shipping In Stock (3-5 business days); Pickup and Delivery sold out
  at the displayed club. Snapshot format carries identifier=None, so
  the quote lands in the suspected table; the MPN/UPC evidence is
  preserved in the offer title.
- Excluded in the same round: BrandsMart title-S/M vs URL-M/L
  mismatch; Apple.com MEHC4LW/A (M/L sibling); Clemson wrong product
  (44mm loop); an $8.34 garbage row; a $299.99 Navy Blue S/M row whose
  title omits GPS vs cellular while its price matches the cellular
  tier (ambiguous, not confirmed).
- New file data/eval_snapshots_watchse3_2026-10-31.json (1 quote).
  Combined coverage across all five snapshot files is now 27 of 28
  models; only Anker 737 still holds 0 quotes (fate pending user
  decision, BUILD_LOG 016).
- Tests: 19 passed (re-run after the edit).

## 018 (2026-10-31): Anker 737 replaced by Prime 100W (DECISIONS 012) — entry swap done, quote verification running

- Old entry anker-737-120w deleted from the catalog (Buds2 Pro
  precedent: retired keys are removed, never reused); new entry
  anker-prime-100w added with UPC 194644040635 / MPN A2688 (see
  DECISIONS 012 for the full identifier case). The dated snapshot
  files mentioning the 737 are left untouched (append-only record).
- The Prime 100W quote ($69.99, Anker direct + B&H, Meta Catalog)
  is held for browser verification of the Anker US page before it
  enters a snapshot file; this entry records the swap, and the
  snapshot + commit follow the verification result.

## 019 (2026-10-31): Prime 100W quote verified — Anker direct $69.99 in stock, swap complete

- Browser verification 2026-10-31 21:39-21:40 PT (read-only, no
  sign-in, no cart): Anker US page confirms Prime Charger 100W,
  3 ports (2 USB-C + 1 USB-A), GaN, Model A2688, $69.99, In Stock,
  delivery 3-7 business days. The page shows a $10 auto-applied-code
  promotion; the recorded price is the shown $69.99 with no further
  discount applied. No official color name appears on the page, so
  the variant carries no color; the page shows no UPC (the UPC comes
  from the multi-source agreement) and does not explicitly label
  condition (regular direct listing, separate from the Certified
  Refurbished promotion).
- New file data/eval_snapshots_ankerprime_2026-10-31.json (2 quotes:
  Anker direct $69.99, B&H $69.99). Combined coverage across all six
  snapshot files is now 28 of 28 models. The Anker 737 gap is closed
  by replacement, not by a new 737 offer.
- Tests: 19 passed (re-run after the edit).

## 020 (2026-10-31): Apple official-catalog sweep, first brand (DECISIONS 013)

- Read-only sweep of apple.com US regular store, 2026-10-31
  21:40-21:49 PT (no sign-in, no cart). One early click landed on
  the education store and was corrected; all prices below are
  regular-store prices. Pickup/delivery wording was for the
  browser's approximated location and is not recorded as a
  universal fact.
- Result: 10 of 12 entries CURRENT, 1 LISTED-PRE-ORDER, 1
  DISCONTINUED.
  - Current (Apple direct price, regular store): Air 13 M5 $1,299;
    Air 15 M5 $1,499; mini M6 $899; iPad A16 $449; iPad Air M4
    $749; iPad Pro M5 11 $1,199 (the entry pins 256GB Wi-Fi Space
    Black, exactly the configuration verified); Max 2 $549;
    Pro 3 $249; Watch SE 3 $249 (verification used Black Sport
    Band S/M; band is not part of the entry); Magic Mouse $79.
  - Listed, pre-order only: Pro 14 M6 $1,999, "Available starting
    11.6"; delivers/pickup from Nov 6. No UPC on the page, so the
    entry stays pending and the 2026-11-07 re-check stands.
  - Discontinued: AirPods 4 (MXP63LL/A). Its buy page redirects
    to the AirPods 5 page and its product page states it is no
    longer available on apple.com; the catalog lists only
    AirPods 5, Pro 3, Max 2. Replacement (AirPods 5) needs user
    confirmation per DECISIONS 013; no catalog change made yet.
- Method caveat, stated plainly: Apple buy pages for entries 1-11
  did NOT display part numbers, so this sweep confirms line /
  configuration currency, not MPN mappings. The one exception is
  Magic Mouse: its accessory page shows "UPC or EAN No.:
  195949655883", independently confirming that entry's
  identifier.
- Candidate lines observed (NOT approved additions): MacBook Neo
  from $699; Pro 14/16 PROLED XDR from $2,899 (pre-order 11.6);
  iMac from $1,499 (pre-order 11.6); Mac Studio from $2,499;
  Studio Display $1,599 / XDR $3,299; iPad Pro 13 from $1,499;
  iPad Air 13 from $949; iPad mini (new, A20 Pro) from $699
  (pre-order); Watch Series 12 from $399; Watch Ultra 4 from
  $799; AirPods 5 $129 (wireless charging case $149); Magic
  Trackpad $129 and Magic Keyboards $99-$199; Apple adapters
  and cables $19-$159; third-party accessories incl. Logitech
  MX Master 4 $119.95. iPhones were excluded from the sweep by
  scope (DECISIONS 006/013).

## 021 (2026-10-31): AirPods 4 replaced by AirPods 5 USB-C case (DECISIONS 014)

- Old entry apple-airpods-4-usbc deleted from the catalog (retired
  keys are removed, never reused); new entry apple-airpods-5-usbc
  added with UPC 195951378978 / MPN MKFW4LL/A (see DECISIONS 014
  for the identifier case). The dated Apple snapshot file
  mentioning AirPods 4 is left untouched (append-only record).
- New file data/eval_snapshots_airpods5_2026-10-31.json (3 quotes,
  all $129: Staples + Abt via Meta Catalog, Best Buy via search
  snippet — catalog-grade, page not browser-verified; Apple direct
  $129 from the apple.com sweep corroborates but is not a row,
  since no verified product URL for the USB-C case was found).
  Combined coverage stays 28 of 28 models.
- Tests: 19 passed (re-run after the edit).

## 022 (2026-10-31): Sony official-catalog sweep, second brand (DECISIONS 013)

- Read-only sweep of Sony Electronics US + PlayStation US, 2026-10-31
  22:51-22:55 PT (no sign-in, no cart). Sources reached through the
  sites' own navigation after first guessed URLs 404'd.
- Result: all 3 entries CURRENT.
  - WH-1000XM5 Black: current, Sony direct sale $228.00 (was
    $399.99). Direct-delivery shown out of stock at check time
    (email-me-when-available) — listing current, not Sony-direct
    availability; eval quotes come from retailers and are
    unaffected.
  - WF-1000XM5 Black: current, Sony direct sale $249.99 (was
    $329.99). Same direct-delivery out-of-stock note.
  - DualSense White: current, PlayStation Direct $74.00.
- DualSense identifier: still unresolved on official evidence. No
  official Sony/PlayStation page states a UPC, and none of the five
  conflicting codes appears on official pages. New partial evidence:
  PlayStation Support lists CFI-ZCT1W as a DualSense model code
  (manuals page + serial-number article), but neither page ties it
  to White or states a UPC — recorded in the entry notes as a
  general model-code confirmation, not a white-specific identifier
  and not a UPC resolution. Entry stays pending.
- Candidate lines observed (NOT approved additions): WH-1000XM6
  $459.99, WF-1000XM6 $329.99, WH-1000XM4C $299.99, ULT WEAR
  $249.99, LinkBuds Clip/Fit/Open $229.99, WH-CH720N $89.99,
  WF-C710N $129.99, WF-C510 $69.99, INZONE line, MDR pro line
  (MDR-7506 $114.99, MDR-M1 $269.99, MDR-MV1 $339.99); DualSense
  Edge $199, Access controller $89, PlayStation Portal $249,
  PS5 Pro $899, PS5 1TB $649, PS5 Digital 825GB $599, PULSE Elite
  $149, PULSE Explore $149, PULSE headset $99 (pre-order).
  Refurbished lines and third-party controllers on PlayStation
  Direct are excluded from candidacy by scope (DECISIONS 006).

## 023 (2026-10-31): Nintendo official-catalog sweep, fourth brand (DECISIONS 013)

- Read-only sweep of nintendo.com US, 2026-10-31 23:19-23:21 PT
  (no sign-in, no cart). Consoles + controllers families only;
  games, amiibo, cases, docks, chargers, cameras, and other
  accessories were out of scope.
- Result: both entries CURRENT.
  - Switch OLED White: $399.99, Add to cart shown, not sold out.
  - Switch Lite Turquoise: $229.99, Add to cart shown, not sold
    out.
- Candidate lines observed (NOT approved additions): Switch 2
  system $499.99; Switch 2 bundles $549.99 (Mario Kart World),
  $529.99 (Sports Resort), $519.99 (Zelda 40th, sold out); OLED
  Neon set $399.99; Switch Neon $339.99; Lite Yellow/Blue $229.99
  (Gray/Coral sold out); Switch 2 Pro Controller $89.99, Switch
  Pro Controller $79.99, Joy-Con 2 pairs $99.99, Joy-Con pairs
  $89.99, single Joy-Con $44.99-$54.99, retro controllers
  $34.99-$69.99; third-party controllers $22.99-$69.99.
  Refurbished variants are excluded from candidacy by scope
  (DECISIONS 006); controller grips/straps/wheels are accessories,
  not controllers. OLED Mario Red Edition $349.99 (sold out) was
  found via the product selector, not the main grid.

## 024 (2026-10-31): Logitech official-catalog sweep, third brand (DECISIONS 013)

- Read-only sweep of logitech.com + logitechg.com US, 2026-10-31
  23:19-23:23 PT (no sign-in, no cart). Catalogs walked in full:
  Mice 65 products, Keyboards 49, G Mice 23, G Keyboards 19.
  Many prices are LogiWork Deal Days special pricing through Nov 1
  11:59pm PDT (regular price in parentheses where shown).
  Webcams, headsets, and other families were out of scope.
- Result: 2 current, 1 not current as pinned.
  - MX Master 3S standard edition 910-006557: NOT CURRENT as a
    plain consumer model — absent from the 65-product Mice
    catalog; the line's current flagship is MX Master 4.
    Related variants still sold (different products, not
    equivalents): MX Master 3S Bluetooth Edition 910-007499
    ($79.99, reg $99.99, in stock) and MX Master 3S for Business
    ($109.99). Replacement decision pending user; no catalog
    change made yet.
  - MX Keys S pale grey 920-011559: CURRENT, $119.99 special
    (reg $129.99), in stock. Official spelling is "Pale Gray"
    vs the entry's "Pale Grey" — cosmetic, model matches.
  - Superlight 2 black 910-006628: CURRENT, $159.99, in stock.
    Specs confirm Black 910-006628 (White 910-006636, Magenta
    910-006795). UPC not displayed on the official page —
    unchanged (retailer agreement).
- Candidate lines observed (NOT approved additions): MX Master 4
  $119.99 (+ for Mac, Special Edition), MX Anywhere 3S $69.99,
  Lift $69.99, MX Vertical $99.99, G502 X PLUS $149.99,
  Superlight 2 DEX $159.99, Superstrike $179.99, MX Keys Mini
  $89.99, MX Mechanical $149.99, ERGO K860 $119.99, Wave Keys
  $69.99, POP Keys $99.99, G915 X $129.99, PRO X TKL $219.99, and
  dozens more across the four catalogs. MX Keys S Combo is a
  bundle, not a standalone line.

## 025 (2026-10-31): Small-brands official-catalog sweep, fifth part (DECISIONS 013)

- Read-only sweep of Samsung, Bose, Google, Amazon, Meta, Xbox,
  Keychron US pages, 2026-10-31 23:19-23:24 PT (no sign-in, no
  cart). Same-family candidates only; no new categories.
- Result: 5 current, 1 listed-but-sold-out, 1 unverified-blocked.
  - Samsung Buds4 Pro White: CURRENT, from $249.99, White shown.
    Model number not displayed on the overview page — name +
    color match, not an MPN mapping.
  - Bose QC Ultra Earbuds 2nd gen Black: CURRENT, $229 (was
    $299).
  - Pixel Buds Pro 2 Porcelain: CURRENT, $169 (was $229). Model
    number not displayed — name + color match.
  - Quest 3S 128GB: CURRENT, $349.99 (256GB is a storage variant
    of the same line).
  - Xbox Wireless Controller Carbon Black 1914: CURRENT, $49.49
    (was $64.99). Model number not displayed — name + color
    match.
  - Keychron K8 Pro K8P-G1: LISTED BUT SOLD OUT on keychron.com
    (0 in stock; sale $74.99, reg $99.99). Page points to
    successors K8 HE & K8 Ultra 8K. Sold-out is not
    discontinuation; handling pending user decision. Entry
    unchanged.
  - Kindle Paperwhite 16GB (2024) Black: NOT VERIFIED — amazon.com
    refused AI-agent access (Conditions of Use wall). Entry
    unchanged; neither confirmed nor removed. Needs live-browser
    takeover or a retailer currency check.
- Candidate lines observed (NOT approved additions): Galaxy Buds4
  $179.99, Buds3 FE $149.99; Bose Ultra Open 2nd gen $299, Sport
  Open $199, QC Earbuds $129, NC Wired $99; Pixel Buds 2a $129;
  Quest 3 $599.99 (512GB shown); Elite Series 2 $167.99, Elite
  Core $111.74-$139.99, Nano $49.99, Adaptive Controller $99.99,
  Adaptive Joystick $29.99, special editions $49.06-$98.97 (some
  sold out); Keychron K8 HE $139.99, K8 Ultra 8K $119.99, K8
  $59.99+, Q6/Q1/Q11 lines $229.99-$254.99, B40 $49.99, B39
  $54.99 (Keychron's All Keyboards collection showed 339 items,
  so the keyboard candidate list is representative, not
  exhaustive). Refurbished lines excluded by scope.

## 026 (2026-11-01): MX Master 3S replaced by MX Master 4 Graphite (DECISIONS 017) — entry swap done, quote verification running

- Old entry logitech-mx-master-3s-graphite deleted from the catalog
  (retired keys are removed, never reused); new entry
  logitech-mx-master-4-graphite added with UPC 097855207623 / MPN
  910-007558 (see DECISIONS 017 for the full identifier case).
  The dated snapshot files mentioning the 3S are left untouched
  (append-only record).
- The MX Master 4 quote ($119.99, Logitech direct + retailers,
  Meta Catalog) is held for browser verification of the Logitech
  US Graphite page before it enters a snapshot file; this entry
  records the swap, and the snapshot + commit follow the
  verification result.

## 027 (2026-11-01): MX Master 4 Graphite quote verified — Logitech direct $119.99 in stock, swap complete

- Browser verification 2026-11-01 08:11-08:12 PT (read-only, no
  sign-in, no cart): Logitech US Graphite page confirms standard
  consumer MX Master 4 (not for Mac/Business/Special Edition),
  Graphite swatch selected, $119.99, In stock. Ready to ship;
  Specs confirm Graphite 910-007558 (Pale Gray 910-007559, Black
  910-007560). No UPC on the page (UPC comes from the
  Camel/WantItAll agreement).
- New file data/eval_snapshots_mxmaster4_2026-11-01.json (1 quote:
  Logitech direct $119.99). Two Meta Catalog rounds found no US
  retailer Graphite row — Pale Gray rows are a different variant,
  Ayoub 910-007562 is non-US + a different code, RC Willey states
  no color — so retailer Graphite coverage is an open follow-up,
  not a gap in the entry. Combined coverage stays 28 of 28 models.
- Nuance recorded: the Meta Catalog feed still shows a 910-006557
  product page ($99.99), but the live 65-product Mice catalog walk
  (BUILD_LOG 024) found no plain 3S listing. Feed rows can lag,
  so the live-catalog finding stands; the swap decision is
  unaffected.
- Tests: 19 passed (re-run after the edit).

## 028 (2026-11-01): Amazon strategy written (DECISIONS 018, AMAZON_STRATEGY.md)

- Trigger: the Kindle Paperwhite case exposed Amazon's AI-access
  wall as a plan-level constraint, not a one-off failure. Research
  (2026-11-01) found PA-API 5.0 reportedly deprecated in favor of
  the Creators API, with a rolling referred-sales gate — meaning a
  new site cannot get official API access before it has Amazon
  referral traffic. Licensed providers (Keepa API from ~EUR
  49/month, Rainforest API from $23/month) are the industry route.
- Decision recorded: no bypass scraping; Amazon layer in Phase 2;
  ranking identical across tiers with Pro paying for depth. Pro
  price, refresh cadence, and provider choice explicitly deferred
  to Phase 2 evaluation, not launch-day decisions.
- Tests: 19 passed (re-run after the edit; no code changed).

## 029 (2026-11-01): K8 Pro replaced by K8 Ultra 8K (DECISIONS 019) — entry swap done, quote verification running

- Old entry keychron-k8-pro deleted from the catalog (retired
  keys are removed, never reused); new entry keychron-k8-ultra-8k
  added with SKU K8U-J1 (see DECISIONS 019). The dated snapshot
  files mentioning the K8 Pro are left untouched (append-only
  record).
- The K8 Ultra 8K quote ($119.99, Keychron direct, Meta Catalog)
  is held for browser verification of the Keychron official page
  before it enters a snapshot file; the per-variant barcode check
  via the public product JSON is running in the same verification.
  This entry records the swap, and the snapshot + commit follow
  the verification result.
- Consequence stated plainly: the K8 Pro $49.99 quote was the only
  quote entering the main ranking. Until an identifier-matched
  Ultra 8K quote lands, the main ranking holds no verified quote
  again — that is the rule working, not a regression.

## 030 (2026-11-01): K8 Ultra 8K quote verified — Keychron direct $119.99 in US warehouse, swap complete

- Browser verification 2026-11-01 08:25-08:26 PT (read-only, no
  sign-in, no cart): Keychron US page confirms K8 Ultra 8K (not
  Pro/HE/Q-series); only Type Fully Assembled, only Color Black;
  three switch variants all $119.99, all stocked in the US
  warehouse: Red K8U-J1 (page default), Brown K8U-J3, Banana
  K8U-J4. The Red pinning matches the page default.
- New file data/eval_snapshots_k8ultra_2026-11-01.json (1 quote:
  Keychron direct $119.99, Red K8U-J1, free US shipping, 2-5
  days). Combined coverage stays 28 of 28 models. The main
  ranking holds no identifier-matched quote for this entry yet
  (the old K8 Pro $49.99 quote is not carried over) — stated
  plainly, not hidden.
- Open follow-up: no UPC/EAN/barcode on the visible page. The
  per-variant barcode check via Keychron's public product JSON
  (the K8 Pro precedent) is running as a follow-up; if barcodes
  surface, the entry gains an EAN in a follow-up commit.
- Tests: 19 passed (re-run after the edit).

## 031 (2026-11-01): K8 Ultra 8K per-variant barcodes found in Keychron's public product JSON

- Follow-up to BUILD_LOG 030: the visible page showed no barcode,
  but the public product JSON (same product, id 8205260095577)
  carries a barcode per variant, all available, all $119.99:
  Red K8U-J1 4894979057969, Brown K8U-J3 4894979057976,
  Banana K8U-J4 4894979057983.
- Entry updated: identifiers now EAN 4894979057969 + SKU K8U-J1.
  Field note, stated plainly: the JSON field is named 'barcode'
  only (no separate GTIN/UPC/EAN field); recorded as EAN
  following the K8 Pro precedent (13-digit barcodes). No barcode
  type beyond the field name is asserted by the JSON itself.
- Tests: 19 passed (re-run after the edit).

## 032 (2026-11-01): Selection methodology decided (DECISIONS 020) — deal sites rejected as selector

- Trigger: user proposed referencing deal sites (DealMoon) for
  non-Apple selection, inviting a professional override.
- Verdict: proposal partially overturned. DealMoon is not adopted
  as the selection source (audience skew, deal-ephemerality,
  commercial bias — see DECISIONS 020). Brand official catalogs
  stay the backbone; demand prioritization is added as a layer
  (bestseller lists + review volume first, deal sites only as a
  secondary gap-check/alert signal). The user's core point —
  selection needs a demand filter — is kept in this form.
- Tests: 19 passed (re-run after the edit; no code changed).

## 033 (2026-11-01): MX Master 4 retailer Graphite hunt — Best Buy checked, no standard Graphite listing
- Third Meta Catalog round + Best Buy direct check (read-only,
  2026-11-01 08:54-08:57 PT, no cart, no sign-in): Best Buy does
  NOT list the standard consumer MX Master 4 Graphite 910-007558
  in this check — full search for "Logitech MX Master 4 Graphite"
  (22 results) plus an exact part-number search returned only
  adjacent variants, none substituted:
  Pale Gray 910-007559 (SKU 6640819, $119.99), Black 910-007560
  (SKU 12565546, $126.81, marketplace $126.81-$152.00), Adobe
  Edition Black 910-007561 (SKU 6640829, $119.99), for Mac, for
  Business. The Adobe Edition code 910-007561 is newly recorded
  here and excluded as a special edition (different product).
- Conclusion, stated plainly: retailer Graphite coverage remains
  OPEN. The entry keeps its single verified quote (Logitech
  direct $119.99). This check narrows the hunt (Best Buy ruled
  out for now) but does not prove no US retailer carries
  Graphite; the next branches are other major retailers, when
  the catalog refreshes.
- Tests: 19 passed (re-run after the edit; no code changed).

## 034 (2026-11-06): First daily price refresh — all 28 models re-queried

- Trigger: user asked for daily updates on the price comparison
  project. First daily run under the new cadence: every one of
  the 28 eval models re-run through the Meta Catalog CLI
  (`catalog-search --intent targeted --currency USD --retries 2`),
  same query style as the 10-31 rounds. 28 raw files,
  `data/meta_catalog_raw_*_2026-11-06.json` (gitignored),
  549 raw listings total. One new snapshot file,
  `data/eval_snapshots_2026-11-06.json`; no old dated snapshot
  overwritten, no catalog or DECISIONS change, no new models,
  no Amazon touch.
- Result: 56 quotes across 23 of 28 models (prior round: 59
  quotes across 28 models). Eval: 56 quotes, 0 identifier-
  matched, 56 suspected — the catalog source gives no UPC, so
  every quote stays in the suspected table; that is the rule
  working, not a bug.
- Headline finding, stated plainly: **no same-merchant price
  changed at all.** Every continuing merchant held its price
  (Dell XM5 $399.99, Logitech MX Master 4 $119.99, Nintendo
  OLED $399.99, B&H Buds4 Pro $249.99, Staples AirPods 5 $129,
  Best Buy Kindle $199.99, Keychron $119.99, Kohl's DualSense
  $74.99, Anker/B&H $69.99, Sweetwater Superlight 2 $159.99,
  Best Buy Pixel Buds $169). All movement is merchant churn:
  quotes appearing at new merchants, or disappearing from the
  feed. Per-model diff (prior -> new):
  - Anker Prime 100W 2 -> 4 (+Newegg, CDW, all $69.99).
  - AirPods 5 3 -> 4 (Abt/Best Buy $129 gone; Apple $129,
    T-Mobile $129.99, BJ's $129.99 new).
  - AirPods Max 2 2 -> 2 (Best Buy $499 deal and Staples $549
    gone; Apple $549, Sam's Club $549 new).
  - AirPods Pro 3 1 -> 3 (Staples $249 gone; Apple $249,
    T-Mobile $249.99, AT&T $249.99 new).
  - iPad A16 3 -> 0; iPad Pro M5 11 4 -> 0; MacBook Air 13 M5
    2 -> 0; MacBook Air 15 M5 1 -> 0; Watch SE 3 1 -> 0 (see
    feed-gap note below).
  - iPad Air M4 5 -> 1 (Apple direct $749 new; B&H $699 deal
    gone with the rest).
  - Mac mini M6 1 -> 1 (Abt $899 gone, B&H $899 new, same
    price; URL confirms MHQK4LL/A, 16GB/256GB).
  - Magic Mouse 1 -> 2 (Staples $79 gone; Target $79.99,
    Sweetwater $79 new).
  - Bose QC Ultra 2 4 -> 2 (Macy's $398.46,
    RC Willey $449.99, NFM $369, Lenovo $369 all gone;
    Crutchfield Black $449, T-Mobile Black $449.99 new).
  - Pixel Buds Pro 2 1 -> 1 (Best Buy $169 sale, unchanged).
  - K8 Ultra 8K 1 -> 1 (Keychron $119.99, unchanged).
  - Kindle 1 -> 5 (Best Buy $199.99 held; Electronic Express
    $199.99, Abt $199.99, Staples $199.99 new; NFM $196.99
    new low, -$3).
  - Superlight 2 2 -> 4 (Logitech direct gone; Lenovo $159.99
    sale, iBUYPOWER $159.99, Target $159.99 new; Sweetwater
    held).
  - MX Keys S 1 -> 3 (ThinkEdu Pale Grey $138.99 gone — the
    feed's ThinkEdu row is now Graphite 920-011406; Staples
    $129.99 with 920-011559 in the title, Lenovo Pale Grey
    $129.99, Newegg Pale Grey $117 sale new).
  - MX Master 4 1 -> 1 (Logitech direct $119.99, unchanged).
  - Quest 3S 2 -> 4 (Abt/B&H gone; T-Mobile $349.99, QVC
    $349.00, NFM $349.99, Newegg $349.99 new, same level).
  - Switch Lite 2 -> 1 (NFM/Walmart gone; Nintendo direct
    Turquoise $229.99 new, same level).
  - Switch OLED 4 -> 2 (Sam's Club, GameStop,
    iCuracao gone; Nintendo direct $399.99 held, Target
    $399.99 new).
  - Buds4 Pro 3 -> 4 (Abt/Samsung direct gone; AT&T, T-Mobile,
    NFM $249.99 new; B&H held).
  - DualSense White 5 -> 1 (only Kohl's $74.99 held; Best Buy,
    GameStop, Macy's, PlayStation Direct rows absent from the
    feed this round).
  - WF-1000XM5 Black 1 -> 3 (Suncoast $299.99 gone; Best Buy
    $248 sale, P.C. Richard $248 sale, FocusCamera $199.99
    new — street price down $52-$100 vs the prior single
    quote).
  - WH-1000XM5 Black 2 -> 2 (Target $399.99 gone; Dell $399.99
    held, Macy's Black $398 new).
  - Xbox Carbon Black 2 -> 3 (Newegg $49, MaxLevel $49.99
    gone; Lenovo $64.99, ThinkEdu $61.99 sale, iBUYPOWER
    $49.99 sale new — the $49 level survives via iBUYPOWER).
  - MacBook Pro 14 M6 1 -> 2 (see launch-day note below).
- Five models with zero qualifying rows — feed gap, not a
  delisting (stated plainly, each checked): Watch SE 3 (only
  carrier monthly/installment rows, a 44mm BJ's row, wrong
  colors); MacBook Air 13 M5 (Apple rows carry other part
  numbers MDHG4LL/A/MDH74LL/A; campus-bookstore rows are
  education pricing); MacBook Air 15 M5 (only a Silver Best
  Buy row, wrong color); iPad A16 (only carrier $16.67/mo rows
  and accessories — the 10-31 $399 promos expired 10-31 23:59
  ET, per the Apple snapshot traps); iPad Pro M5 11 (only
  1TB/2TB/13-inch/cellular rows; the Staples $1,399 row is
  cellular ME2N4LL/A).
- MacBook Pro 14 M6 launch day (2026-11-06): the catalog round
  returned no $1,999 base row (Apple $2,499 row is a higher
  config). The snapshot's 2 quotes (Apple $1,999, Best Buy
  $1,999, both in stock) come from the launch-day browser
  check done the same day — Apple page still shows no UPC, so
  the 2026-11-07 10:00 PT UPC check cron stands, and the
  catalog.py pre-order note ("pre-order, ships 2026-11-06")
  is left untouched in this commit per the refresh limits
  (it now reads stale: the model is in stock, not pre-order).
  Best Buy's $100 gift-card promo does not change the $1,999
  price.
- MX Master 4 Graphite, still open: no US retailer Graphite
  row again — Best Buy and Newegg rows this round are Pale
  Gray; Lenovo "for Business, Brown Box - Graphite" excluded
  as a business edition; B&H was also checked in the
  launch-day pass and does not list standard Graphite either
  (second retailer ruled out after Best Buy). Only Logitech
  direct $119.99 stands.
- Kindle: entry unchanged (still pinned B0CFPL6CFY, user
  undecided). RC Willey $199.99 excluded although the price
  matches — its URL carries B0CFPJYX7P (the US code from the
  pending decision) and is left out to keep the pinning clean.
  Target Graphite $199.99 excluded (2026-release naming);
  Kohl's $149.99 excluded (base Kindle, not Paperwhite).
- Flags for a merchant-page recheck (no browser recheck in
  this run): FocusCamera WF-1000XM5 $199.99 is a >$5 move vs
  the prior $299.99 quote; NFM Kindle $196.99 is a new low;
  Newegg MX Keys S $117 sale is well under the $129.99
  standard.
- Tests: 19 passed (eval + full suite re-run on the new
  snapshot; no code changed).

## 035 (2026-11-06): Launch-day browser check — MacBook Pro 14 M6 in stock; B&H has no MX Master 4 Graphite

- MacBook Pro 14 M6 base (MHWT4LL/A, 16GB/1TB, Space Black), launch day 2026-11-06, read-only browser check (no cart, no sign-in): Apple US store $1,999.00, in stock — "Pick up Today at Apple South Coast Plaza", 2-hr delivery from store $9, free delivery Mon Nov 9; no "pre-order" wording. Best Buy $1,999.00, in stock — "Pickup FREE Today" (Orange, "Only 2 left!"), "Shipping FREE Tomorrow"; Model MHWT4LL/A, SKU 6565882; a "Free $100 gift card included" offer does not change the $1,999 price. Catalog note fixed in this commit: "pre-order, ships 2026-11-06" → "in stock from launch day 2026-11-06 (Apple + Best Buy, $1,999)" (the 034 refresh had left it stale per its limits).
- Apple UPC: still not published — buy page, specs page, and site search for MHWT4LL/A show no part number or UPC. The 2026-11-07 10:00 PT UPC recheck cron stands. Availability wording is location-specific (Apple 92701 / South Coast Plaza; Best Buy Orange); bag/checkout orderability was not verified (read-only stop).
- MX Master 4 Graphite standard (910-007558, UPC 097855207623): B&H does NOT list it — part-number search, UPC search, name search, and the family variant selector all come back without it (Black 910-007560 $119.99 in stock and Pale Gray 910-007559 are listed; the "for Business (Graphite)" 910-007616 is a different part). B&H is the second retailer ruled out after Best Buy (BUILD_LOG 033). Only Logitech direct $119.99 stands; not listing at B&H does not prove unavailability everywhere.
- Merchant-page rechecks flagged by the 034 refresh (FocusCamera WF-1000XM5 $199.99, NFM Kindle $196.99, Newegg MX Keys S $117) were sent to a separate browser pass the same day; results to be recorded when they return.
- Tests: 19 passed (re-run after the catalog note edit; no code changed).

## 036 (2026-11-06): Merchant-page rechecks — FocusCamera $199.99 is Silver, NFM Kindle $196.99 confirmed, Newegg $117 is a marketplace seller

- WF-1000XM5 Black, FocusCamera $199.99: **NOT confirmed**. The $199.99 on FocusCamera belongs to the Silver model (SKU WF1000XM5S, in stock). A search by the black SKU (WF1000XM5B) returned only Used black units ($229.95 and $214.95, very low stock). The 034 snapshot's FocusCamera $199.99 row is therefore misattributed for the black model — recorded here as the correction, the dated snapshot file itself is not rewritten (snapshots are append-only). Real black street price stands at $248 (Best Buy / P.C. Richard, both sale).
- Kindle Paperwhite 16GB Black, NFM $196.99: **CONFIRMED**. NFM page: "Amazon Kindle Paperwhite E-reader 7\" 16GB in Black | Wi-Fi", $196.99 (Comp. Value $199.99), SKU 67502252, UPC 840268989538, Model B0CFPJYX7P; "In Stock in Omaha Store", pickup today. Caveat: this page's title does not include "(2024)"; the 2024 identification rests on Model B0CFPJYX7P + 7" screen + "next-generation 7\" Paperwhite display" description, identical to NFM's Jade listing explicitly titled "(2024)" (Model B0CFPHV9ZN, also $196.99). Evidence note for the pending Kindle decision: NFM independently confirms B0CFPJYX7P as the US black model with its own UPC 840268989538 — the pin itself is unchanged (still B0CFPL6CFY) until the user decides.
- MX Keys S Pale Grey (920-011559), Newegg $117: **NOT confirmed as a Newegg-sold price**. The page does show $117.00 (was $129.99), right model and part number — but "Sold by Astonlink | Shipped by Astonlink | Ships from China", free delivery Nov 20–Dec 02, quantity 1, no explicit in-stock wording. Newegg's own listing for the same keyboard is $129.99 with free shipping. The $117 is a marketplace-seller price, not a Newegg price.
- Method note: Google Search returned an "unusual traffic" page during this pass; it was not used or worked around — checks went directly to each merchant's own site search instead.
- Tests: 19 passed (re-run after the log edit; no code changed).

## 037 (2026-11-06): Selection and quote-eligibility rules set (DECISIONS 021)

- User decision (2026-11-06): third-party sellers not touched for
  now, non-US-market goods not touched, selection stays each
  brand's mainstream or new products with gradual expansion later.
- Operational effect from the next daily run: marketplace /
  third-party seller rows are excluded from snapshots entirely
  (not just flagged) — the Newegg $117 Astonlink row from the
  2026-11-06 snapshot is out. Non-US rows stay excluded as
  before, now under a named rule. No catalog entry changes: no
  current eval model is itself a third-party or non-US product.
- Daily cron `price-compare-daily-refresh` body updated with the
  three rules so every future run applies them.
- Tests: 19 passed (re-run after the docs edit; no code changed).

## 038 (2026-11-06): Expansion batch 1 — 5 models added, 28 → 33 (user-approved)

- Switch 2, base system (BEE-001): identifiers VERIFIED — UPC
  045496885816 (Nintendo US store page itself, GTIN 00045496885816,
  + Visions + eBay) and MPN BEE-001 (Nintendo Support + iFixit +
  eBay). Quotes (5): Nintendo direct $499.99 (page-verified,
  InStock, SKU 123669), Dell $499.99 (page-verified InStock — the
  feed row's $449.99 was contradicted by the merchant page and is
  excluded as captured), BrandsMart USA $499.99, BJ's $499.99,
  ShopMyExchange $499.99 (military community store; membership-
  gated retailers such as BJ's are already in the set). Nothing
  pending.
- WH-1000XM6 Black (WH1000XM6/B): identifiers VERIFIED — UPC
  027242930698 (B&H kit page + DataVision + Visions + Walts +
  Amazon.ca agree) and MPN WH1000XM6/B (Best Buy US SKU 6620467 +
  Sony). Conflicting code 094148746326 (Sony manual on
  manuals.plus, single source) noted, not used. Quotes (3): Sony
  direct $379.99 (was $459.99, page-verified price), T-Mobile
  $459.99 (business-channel page; the consumer page shows a $38.34
  monthly installment, not an outright price), Best Buy $378.00
  (page-verified bare unit, InStock, sold by Best Buy; Early Black
  Friday, comp. value $458 — the feed carried only the $378
  accessories bundle, so this is a fresh page-verified quote).
  Still pending: Sony direct stock was NOT confirmed in the page
  text (a 2026-11-03 report noted an availability-alert button on
  the page) — the $379.99 is recorded as price-only, flagged in the
  snapshot notes.
- Watch Series 12 GPS 42mm Black Aluminum, Black Sport Band S/M
  (MJEA4LS/A): identifiers PENDING (M6 precedent) — MPN MJEA4LS/A
  confirmed by Abt (US) + iClarified + Apple's own buy-page URL
  parameter, but no US source states a UPC; PBTech NZ UPC
  195951225470 (MJEA4X/A) and Very UK EAN 195951225395 are
  regional and were not used. Quotes (2): Apple direct $399.00
  (page-verified JSON-LD for the exact variant), BJ's $389.99
  (exact variant). Still pending: US UPC — needs a US retailer
  spec page or a physical box barcode.
- MX Anywhere 3S Graphite (910-006928): identifiers VERIFIED — UPC
  097855184030 + MPN 910-006928 (Logitech's own spec sheet + B&H
  spec table + Staples Model # / Color Graphite + Woot). The NZ
  graphite 910-006932 / UPC 097855184047 is a different regional
  SKU, excluded. Quotes (3): B&H $89.99 (page-verified, InStock,
  UPC 097855184030), Sweetwater $89.99, Lenovo $89.99 (all listed
  as "Black" — B&H/Staples/Lenovo/Sweetwater naming for Logitech's
  Graphite). Correction: the BUILD_LOG 024 candidate $69.99 was
  the Pale Grey sale price (Newegg), not Graphite; graphite street
  is $89.99. Still pending: no Logitech-direct Graphite quote —
  the direct page read showed Pale Grey $89.99 (910-006926).
- Galaxy Buds4 Black (SM-R540NZKAXAR): identifiers VERIFIED — UPC
  198957277207 (Abt US + ChannelOnline agree) and MPN
  SM-R540NZKAXAR (Samsung US buy-page URL + Abt). EU EAN
  8806097998563 and MEA SM-R540NZKAMEA excluded as regional.
  Quotes (3): Samsung direct $179.99 (page-verified), NFM $179.99,
  Best Buy $179.99. Nothing pending.
- MX Master 4 Graphite retailer hunt, third retailer ruled out
  (from the parent's 2026-11-06 check, recorded here as arranged):
  Adorama has no standard Graphite 910-007558 listing — part-number
  search, UPC search, and name search all return 0 results or only
  Black / Pale Gray / Mac / for-Business variants. Adorama is the
  third retailer ruled out after Best Buy (BUILD_LOG 033) and B&H
  (BUILD_LOG 035); the entry still holds only the Logitech direct
  $119.99 quote.
- Eval on the new snapshot: 33 models, 30 verified identifiers, 5
  with quotes, 16 total quotes, 0 identifier-matched, 16 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 28 →
  33 / 26 → 30 for the approved expansion).

## 040 (2026-11-06): Expansion batch 3 — 4 new models added, 38 → 42 (user-approved)

- Apple AirPods 5 — NOT added: already in the eval set since
  2026-10-31 as `apple-airpods-5-usbc`, USB-C case (MKFW4LL/A),
  UPC 195951378978, verified (B&H Photo spec + eBay GTIN agree;
  Best Buy US confirms Model MKFW4LL/A, SKU 6376553, $129). The
  Meta Catalog round still ran for it (20 rows; Apple direct
  $129 MKFW4LL/A and $149 MKFT4LL/A wireless-charging-case
  variant both present) — the $149 variant is a different
  configuration and was not added per DECISIONS 015. Batch 3 is
  therefore 4 new models, not 5.
- PlayStation 5 Pro 2TB, White, all-digital (1000046529 /
  CFI-7019B01X): identifiers VERIFIED — UPC 711719595946 (Best
  Buy US, Model 1000046529, SKU 10145289 + Amazon US ASIN
  B0DGY63Z2H + Desertcart + SeekMonkey EAN 0711719595946 agree)
  and MPN 1000046529. The guess 711719581124 appears nowhere in
  any source and was not used. Flagged, not assumed:
  PlayStation's current PDP lists model CFI-7021 and Best Buy's
  current listing (SKU 6601524) shows Model 1000046529/1000050805,
  so the UPC is verified for the launch revision; a separate
  CFI-7021 UPC was not found. Quotes (4): PlayStation Direct
  $899.00 (direct.playstation.com lists $899; US MSRP $899.99
  since 2026-04-02, up from $699.99 launch — stock not confirmed,
  Oct 2026 coverage reports Direct out of stock), Best Buy
  $899.99 (page-verified, sold by Best Buy, SOLD OUT), NFM
  $899.99, GameStop $899.99 (new, Currently Unavailable).
  Excluded: Best Buy marketplace $1,519.99-$1,672.90, Walmart
  $1,644.99 marketplace / $1,919.99 3TB bundle, FlexShopper
  bundle $998.99, renewed $1,264.49, drop-shipper $789.99, and
  all non-US rows (Siman, ZoneTecno, Titan, Distritech, 961souq,
  Outgeeked, Pixels-Bytes, GadgetLB, Boolchand); MDG $29.90 and
  GetItNow $28.05 are nonsense/installment rows, not prices.
- Switch - OLED Model, Neon Blue/Neon Red set (HEGSKABAA; SKU
  115464): identifiers VERIFIED — UPC 045496883409 (Nintendo US
  store page itself, GTIN 00045496883409 + Micro Center SKU 642595
  + J&L Game + eBay agree) and MPN HEGSKABAA (Best Buy Model).
  Console model HEG-001. Quotes (2): Nintendo direct $399.99
  (page-verified JSON-LD, InStock), Best Buy $399.00 (Model
  HEGSKABAA, SKU 11897850, Add to cart present). Excluded: White
  set $399.99 (different color, already in the set), Splatoon 3
  edition $359.99, Mario Red / Zelda rows ($44.99-$54.99, feed
  price errors for game rows), Walmart $399.99 (seller not
  confirmed), Walmart bundles $419.99-$459.99, CDW $532.99 /
  $552.99 (above MSRP), Ayoub $329 (non-US), Walmart JP import
  $385 (non-US).
- Logitech Lift Graphite, standard right-handed (910-006466):
  identifiers VERIFIED — UPC 097855170927 (Logitech's own spec
  sheet, Part # 910-006466, Bar code 097855170927 + Desertcart
  multiple regions, GTIN 00097855170927 + Ubuy agree) and MPN
  910-006466. Quotes (3): Logitech direct $79.99 (page-verified
  JSON-LD, Graphite, In stock. Ready to ship), Dell $69.99
  (graphite, sale), B&H $74.99 (InStock, JSON-LD). Excluded:
  for-Business and for-Mac rows, left-handed rows, Rose /
  Off-White / Sand rows, EMEA rows, Newegg rows (variant/seller
  unclear), Sears $116.89 (above MSRP).
- Meta Quest 3 512GB (899-00583-01): identifiers VERIFIED — UPC
  815820024071 (B&H Photo BH # MEQ3512, MFR # 899-00583-01 +
  Amazon US ASIN B0CD1JTBSC + Amazon.ca + Desertcart/Ubuy agree)
  and MPN 899-00583-01 (B&H MFR # + Best Buy Model + Abt). The
  128GB Quest 3 was phased out in 2024; 512GB is the only current
  tier. Quotes (4, all $599.99): Meta direct $599.99 (meta.com
  JSON-LD, InStock; re-checked by VR.org 2026-11-05), NFM
  $599.99, Abt $599.99 (899-00583-01), Newegg $599.99 (sold by
  Newegg). Excluded: Target $599.99 GOLF+ bundle (bundle), QVC
  $649.99 and CDW $699.99 (above MSRP), Quest 3S rows (different
  model, already in the set), accessories ($37.99/$39.99 facial
  interface), Aaron's / Mike's rent-to-own $100/$30 (rental, not
  sale), Virtuix $599 (third-party checkout).
- Eval on the new snapshot: 42 models, 38 verified identifiers, 4
  with quotes, 13 total quotes, 0 identifier-matched, 13 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 38 →
  42 / 34 → 38 for the approved expansion; the pending set is
  unchanged: DualSense, M6 Pro, Watch Series 12, Watch Ultra 4).

## 039 (2026-11-06): Expansion batch 2 — 5 models added, 33 → 38 (user-approved)

- WF-1000XM6 Black (WF1000XM6/B): identifiers VERIFIED — UPC
  027242933460 (Abt US product page + B&H Photo spec page + eBay
  product identifiers agree) and MPN WF1000XM6/B. Amazon bundle
  UPC 196641206649 and renewed UPC 728434235248 are different
  products, not used. Quotes (4, all $298.00 sale): Sony direct
  $298.00 (was $329.99 — price from Sony's own page via search
  index; the Sony page itself returned 403 on direct fetch, so
  stock is NOT confirmed, price-only), B&H $298.00 (was $328),
  Walts $298.00 (was $328), P.C. Richard $298.00 (was $329.95).
  Excluded: Nordstrom $328 (color unconfirmed in the feed row),
  Platinum Silver rows ($298), Best Buy / Moon Audio / DataVision
  care-program and accessory bundles ($298-$328.48), Target
  earbud-tips bundle $328.48.
- Watch Ultra 4 GPS + Cellular 49mm Natural Titanium, Sand Trail
  Loop M/L (MJAQ4LS/A): identifiers PENDING (M6 precedent) — MPN
  MJAQ4LS/A confirmed by Apple's own buy-page URL parameter +
  Best Buy US (Model MJAQ4LS/A, SKU 6597850) + EveryMac (Apple
  Order No MJAE4LS/A* for the Desert Alpine Loop variant, Model
  No A3579). GPS + Cellular only — no GPS-only tier exists
  (Apple buy page, EveryMac). The only US UPC found,
  195951394480 (Natural M/L Sand Trail Loop), appears in a single
  source (Adorama's spec table) and was NOT used; UK EAN
  195951218090 (Black Burgundy Trail Loop S/M, Very UK) is
  regional. Quotes (2, both $799.00): Apple direct $799.00
  (page-verified JSON-LD for the exact variant; stock not
  confirmed in page text), Best Buy $799.00 (unlocked, sold by
  Best Buy). Excluded: T-Mobile $799.99 Black Titanium Ocean Band
  (different variant), Best Buy AT&T $799.99 (carrier-activated),
  Abt MJA94LS/A Milanese Loop $870 (different variant), Costco
  Black Titanium (different variant), Adorama S/M $939
  (different size, above MSRP, backordered to 01/2027). Still
  pending: US UPC — needs a second independent US source.
- Switch 2 Pro Controller Black (BEE-008): identifiers VERIFIED —
  UPC 045496885861 (Nintendo US store page itself, SKU 123674,
  UPC 00045496885861, + Dell manufacturer part + eBay GTIN
  0045496885861 + PayMore + Ubuy) and MPN BEE-008 (Nintendo
  Support US: "All official Nintendo Switch 2 Pro Controllers
  have the model number BEE-008"). Retail SKU BEE-A-FSSKA.
  Conflicting codes excluded: 0219341384384 (single eBay listing,
  uncorroborated) and 4902370552843 (Japan JAN). Quotes (5):
  Nintendo direct $89.99 (page-verified, InStock), GameStop
  $89.99, R.C. Willey $89.99, Dell $89.99 (manufacturer part
  045496885861), JustPressPlay $79.99. Excluded: Macy's $99.99
  and JNL Game $99.99 (above MSRP; seller not confirmed as the
  merchant itself), Newegg $138.99 (marketplace-style row), Zelda
  40th Anniversary $99.99 and Resident Evil Requiem $119
  (different editions), Japan import $123.31 (non-US).
- MX Keys Mini Black (920-010475): identifiers VERIFIED — UPC
  097855169617 + MPN 920-010475 (Logitech's own spec sheet, P.C.
  Richard-hosted PDF, + manuals.plus + Adorama + DirectDial
  agree). Best Buy Q&A (answered by Logitech) confirms
  920-010475 is Black and 920-010388 is Graphite — different
  SKUs, not one board under two names. Quotes (3, all $89.99):
  Logitech direct $89.99 (was $99.99, page-verified, In stock),
  Staples $89.99 (Model # 920-010475), Lenovo $89.99 (sale, was
  $99.99). Excluded: for-Mac (920-010389 / 920-012644) and
  for-Business (920-010594) rows, Pale Grey (920-010473) and Rose
  (920-010474) rows, Newegg marketplace rows.
- Galaxy Buds3 FE Black (SM-R420NZKAXAR): identifiers VERIFIED —
  UPC 0198957213090 (ChannelOnline multiple storefronts + eBay
  GTIN agree) and MPN SM-R420NZKAXAR (Samsung US buy-page URL +
  SHI Mfr Part # + Newegg Part Number). Regional codes excluded:
  SM-R420NZKAASA (AU), SM-R420NZKAXSE, SM-R420ZNAXNU,
  SM-R420NZAFXAR. Quotes (5, all $149.99): Samsung direct
  $149.99 (page-verified JSON-LD, InStock), T-Mobile $149.99,
  Newegg $149.99 (sold by Newegg, shipped by Newegg), CDW
  $149.99, ShopMyExchange $149.99 (sale, was $249). Excluded:
  Target international version $99.99 sale (non-US), Target
  $117.97 (seller not confirmed), Macy's $149.99 shipped and sold
  by DataVision (marketplace, DECISIONS 021), Ayoub
  SM-R420NZAFXAR $120 (regional suffix), Samsung Latin $114 and
  Newegg LatAm $136.99 (non-US), refurbished rows (DECISIONS
  006). Gray SM-R420NZAAXAR is a different SKU.
- Eval on the new snapshot: 38 models, 34 verified identifiers, 5
  with quotes, 19 total quotes, 0 identifier-matched, 19 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 33 →
  38 / 30 → 34 for the approved expansion).

## 041 (2026-11-06): Expansion batch 4 — 5 models added, 42 → 47 (user-approved)

- Membership check (skill): read the 42-model key list from
  `price_agent/catalog.py` before adding anything. No candidate
  matched an existing model by name, MPN, or UPC: no `ipad-mini`,
  `ps5-digital`, `joy-con-2`, `g502`, or `pixel-buds-2a` key existed;
  the set's iPads are A16/Air M4/Pro M5 (no mini), the only PS5 is
  PS5 Pro, the only Joy-Con is the Switch 2 Pro Controller, the
  only Logitech gaming mice are Superlight 2 and Lift, and the only
  Pixel Buds entry is Pixel Buds Pro 2 Porcelain. All five were
  added; none was dropped. (Batch 3's AirPods 5 precedent was
  checked against and did not recur.)
- Apple iPad mini (A20 Pro), Wi-Fi 128GB Standard Glass, Starlight
  (MJ6J4LL/A, Model A3595) — identifiers VERIFIED: UPC 195951205595
  (B&H spec page + Adorama spec table agree), MPN MJ6J4LL/A (Best
  Buy US SKU 6638325 + CDW CDW# 9296012 + EveryMac + B&H). Released
  2026-11-06, 8.5-inch OLED, A20 Pro, Wi-Fi 7. Quotes (3, all
  $699.00): Apple direct $699.00 (apple.com US buy page JSON-LD,
  price-only), Best Buy $699.00 (sold by Best Buy, InStock), B&H
  $699.00 (In Stock, New Release). CDW $699.00 also seen. Excluded:
  feed Apple brand_direct rows ($599-$849, Space Gray/Purple/Blue)
  are the outgoing A17 Pro model; NFM $999/$1,249 rows are the
  512GB A20 Pro variant; Midnight (MJ6F4LL/A) and 256GB (MJ6R4LL/A)
  are different SKUs.
- Sony PlayStation 5 Slim Digital Edition 825GB, White (CFI-2015)
  — identifiers VERIFIED: UPC 711719541035 (PayMore US spec table
  + eBay GTIN agree), MPN CFI-2015 (PayMore + eBay + pawn listings).
  Best Buy Model 1000049898, SKU 6646420. Quotes (2): Best Buy
  $599.99 (sold by Best Buy, Add to cart, JSON-LD InStock on the
  page read 2026-11-06; one earlier crawl showed Unavailable for
  shipping — mixed signals, flagged), Sam's Club $599.00 (feed,
  authorized_retailer). Excluded: 1TB CFI-2015 revision UPC
  711719548539 (different revision); CFI-1015B launch digital
  $409.99 (marketplace, different model); $519.97 row (seller
  unconfirmed); $716.99-$1,107.99 import/reseller rows; bundles
  (Fortnite $709-$793, Marvel's Wolverine $925.99-$980). Candidate
  price $599 corrected to $599.99.
- Nintendo Joy-Con 2 (L)/(R) Light Blue / Light Red pair
  (BEEAJAAAA) — identifiers VERIFIED: UPC 045496885892 (Nintendo
  US official page, SKU 123677, UPC 00045496885892 + Snapklik Model
  BEEAJAAAA, UPC 045496885892 agree), MPN BEEAJAAAA. Quotes (2):
  Nintendo direct $99.99 (JSON-LD InStock, page read 2026-11-06),
  Electronic Express $94.99 (feed, authorized_retailer). Excluded:
  PBTech NZ UPC 045496321413 (regional); Newegg $99 row (seller
  not confirmed as merchant itself); Light Purple/Light Green and
  Blue/Light Yellow pairs (different SKUs); single Joy-Con 2 (L)/(R)
  $54.99 singles.
- Logitech G502 X PLUS Black, HERO 25K (910-006160) — identifiers
  VERIFIED: UPC 097855166951 (ErgoDirect + Desertcart + Amazon US
  + DirectDial + eBay agree), MPN 910-006160. Quotes (4):
  Logitech direct $159.99 list (current PDP defaults to the HERO
  44K Black/Purple 910-007808 at the same price, In stock),
  Best Buy $159.99 (HERO 25K Black), Adorama $159.99 (InStock),
  Staples $188.99 (Black 910-006160). Excluded: G502 X wired
  $75.99/$99.99 rows (different model); White $159.99-$326.66 rows
  (910-006169/910-006172, different SKU); Millennium Falcon edition
  $242; $160.99 marketplace row; $123.79 row (seller not
  confirmed). HERO 44K refresh: part numbers conflict (910-007808
  vs 910-007812 for Black/Purple/Dark Lilac) and no UPC was found
  for any 44K part number — open item, 25K UPC not carried over.
  Candidate price $149.99 was stale; street price is $159.99.
- Google Pixel Buds 2a, Hazel (GA06155-US) — identifiers VERIFIED:
  UPC 840353930506 (eBay product catalog MPN GA06155US, GTIN
  0840353930506 + Poshmark US seller GA06155-US, UPC 840353930506
  + Snapklik/ImportItAll/WantItAll agree), MPN GA06155-US (Best
  Buy US SKU 6642707 + B&H BH # GOPBUD2AHAZ agree). Quotes (4):
  Google Store $129.00 (Google support compare page lists From
  $129, price-only), Best Buy $129.00 (sold by Best Buy, InStock),
  B&H $129.00 (In Stock), T-Mobile $129.99 (feed, brand_direct).
  Excluded: OnBuy UK conflicting UPC 840353930520 (single UK
  source, not used; JP 840353933019, EU 840353930537 are regional);
  Best Buy $119.99 row (SKU 12951378, sold by TheRightOne,
  marketplace, DECISIONS 021); AT&T $129.99 seen in feed
  (brand_direct, not carried); Iris/Fog/Berry (different colors).
- Eval on the new snapshot: 47 models, 43 verified identifiers, 5
  with quotes, 15 total quotes, 0 identifier-matched, 15 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 42 →
  47 / 38 → 43 for the approved expansion).

## 042 (2026-11-06): Expansion batch 5 — 5 models added, 47 → 52 (user-approved)

- Membership check (skill): read the 47-model key list from
  `price_agent/catalog.py` before adding anything. No candidate
  matched an existing model by name, MPN, or UPC: no `ipad-air-13`,
  `dualsense-edge`, `joy-con-pair`, `mx-vertical`, or `qc-earbuds`
  key existed; the set's iPad Air is the 11-inch M4 only, the only
  DualSense is the standard White, the only Joy-Con is the Switch 2
  pair, the only Logitech vertical mice are Lift, and the only Bose
  earbuds entry is QC Ultra 2 Black. All five were added; none was
  dropped. (Batch 3's AirPods 5 precedent was checked against and
  did not recur.)
- Apple iPad Air 13-inch (M4), 128GB Wi-Fi, Space Gray (MH5N4LL/A)
  — identifiers VERIFIED: UPC 195950797817 (Abt US Model MH5N4LL/A
  + iGiftcardz MPN MH5N4LL/A, EAN 0195950797817 agree), MPN
  MH5N4LL/A (Staples US + Quill + Best Buy US SKU 6586913 agree).
  Regional part numbers MH5N4TY/A (CY), MH5N4QA/A (ZA), MH5N4X/A
  (AU), MH5N4KN/A (IE) excluded as different SKUs. Quotes (2, both
  $949.00): Apple direct $949.00 (apple.com US buy page JSON-LD,
  price-only), Best Buy $949.00 (sold by Best Buy, InStock, SKU
  6586913). Excluded: Wi-Fi + Cellular 128GB $1,099 (MH9D4LL/A,
  different SKU); 256GB/512GB/1TB rows; Magic Keyboard $319 rows;
  T-Mobile/AT&T $30.56 installment rows; HSN $1,629.99 bundle.
- Sony DualSense Edge, Black & White (CFI-ZCP1) — identifiers
  PENDING: MPN CFI-ZCP1 confirmed (PlayStation official page +
  PBTech + Desertcart + eBay), but the UPC is unresolved:
  711719444190 (Desertcart GTIN 00711719444190 + Albagame barcode
  711719444190 + itworkup EAN + startech24 datasheet EAN
  0711719444190) vs 711719585552 (eBay product catalog ePID
  10058650690, Glacier White, repeated across eBay listings) vs
  711719586555 (PBTech NZ, regional) — no two independent US sources
  agree, so identifiers stay empty per the DualSense White
  precedent. Midnight Black (MPN 1000046706, UPC 711719596554) is a
  different colorway with Amazon-derived-only support (Desertcart +
  Ubuy, ASIN B0DSQQ1P8D), not pinned. Quotes (4, all $199.99):
  Kohl's $199.99 (Black & White), P.C. Richard $199.99 (Black &
  White, Model 1000035016), R.C. Willey $199.99 (Black and White),
  Abt $199.99 (Model 1000035016). Excluded: direct.playstation.com
  $30 row (not a real price); Macy's $224.95 (above MSRP); Ayoub
  $187/$199 rows (overseas seller); standard DualSense color rows
  ($74.99-$87.25, different model); Target $199.99 MSRP seen but
  not carried.
- Nintendo Joy-Con (L)/(R) Neon Red/Neon Blue pair (HACAJAEAA) —
  identifiers VERIFIED: UPC 045496590130 (Nintendo US official
  store page, SKU 104882, UPC 00045496590130 + eBay product catalog
  MPN HACAJAEAA, UPC 0045496590130 + PayMore US spec table MPN
  HAC-015, UPC 045496590130 agree), MPN HACAJAEAA (eBay + PicClick).
  HAC-015/HAC-016 are the individual left/right controller model
  numbers; the retail pair MPN is HACAJAEAA. Quotes (2, both
  $89.99): Nintendo direct $89.99 (JSON-LD InStock, SKU 104882),
  NFM $89.99. Excluded: Best Buy $115.61 (above MSRP); Newegg
  $89.99 (seller not confirmed as merchant itself); Ayoub $79
  (overseas seller); singles $34.99/$44.99; refurbished rows;
  other color pairs (Neon Purple/Neon Orange, Pastel Purple/Green,
  Neon Pink/Neon Green); one PayMore storefront's outlier UPC
  190403045002, not used.
- Logitech MX Vertical, Graphite (910-005447) — identifiers
  VERIFIED: UPC 097855144461 (Govets Part # 910-005447 + Compsource
  MPN 910-005447 + Desertcart GTIN 00097855144461 + CamelCamelCamel
  UPC 097855144461, Model 910-005447, list $119.99 agree), MPN
  910-005447. Quotes (3, all $99.99 sale): Logitech direct $99.99
  (sale, was $119.99, In stock, JSON-LD), Staples $99.99 (sale, was
  $119.99, Graphite 910-005447), Dell $99.99 (sale, was $119.99).
  Candidate price $99.99 is the current sale price; list is
  $119.99. Excluded: B&H feed sale figure $74.99 (not
  page-verified, not carried; list $119.99); second conflicting Dell
  feed row ($99.99 / sale $89.99); Lift rows ($59.99-$79.99,
  different model); 910-005449 row (different regional SKU);
  drop-shipper rows.
- Bose QuietComfort Earbuds (2024), Black (888507-0100) —
  identifiers VERIFIED: UPC 017817853460 (Abt US Model 888507-0100
  + Adorama spec table Black Earbuds 017817853460 + Ubuy GTIN
  00017817853460 + Desertcart GTIN 00017817853460, ASIN B0D8BZDPXB
  + eBay MPN 888507-0100 agree), MPN 888507-0100 (P.C. Richard +
  Abt + Adorama MFR). Quotes (4): Bose direct $119.00 (sale, was
  $179.00, ends 2026-11-08), P.C. Richard $129.00 (sale, was
  $179.00), Macy's $179.00, CDW $179.00 (Black). Candidate price
  $129 was wrong as a list price: list is $179.00; $129 is
  P.C. Richard's sale price and $119 is Bose direct's current sale
  price. Excluded: 2020 QC Earbuds 831262-0010 (UPC 017817804516,
  different model); QC Earbuds II $279 row (different model);
  refurbished $149 row; White Smoke 888507-0200 (different SKU);
  Ayoub $224 (overseas seller).
- Eval on the new snapshot: 52 models, 47 verified identifiers, 5
  with quotes, 15 total quotes, 0 identifier-matched, 15 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 47 →
  52 / 43 → 47 for the approved expansion).

## 043 (2026-11-06): Continuous expansion starts — authorization recorded (DECISIONS 027)

- User authorized continuous expansion 52 → 200 models without
  per-batch approval (2026-11-06, "这个不需要我每5款确定一次，效率
  太低，目前就按照这个流程，一直加到200款"). Batches of 5 remain
  the documentation unit only.
- Starting state (verified 2026-11-06 09:54 PT): HEAD cfcae58, 52
  models, 47 verified identifiers, 19 tests passing.
- Work queue, in order: (1) remaining candidates from the five brand
  sweeps (BUILD_LOG 020/022/023/024/025); (2) new-brand sweeps
  (Anker, JBL, Razer, Corsair, Dell, HP, Lenovo, ASUS, Microsoft,
  Garmin, …), one brand at a time, official US catalog first,
  candidates list-only until added.
- Coordination: one batch at a time in the repo — never two writers
  on catalog.py/DECISIONS.md/BUILD_LOG.md at once; commits serialized.
  Progress reports at 75, 100, 125, 150, 175, 200 models.

## 044 — 2026-11-06: Expansion batch 6 — 52 → 57 models (DECISIONS 028)

- Membership check (against the 52-model set, by name, MPN and UPC —
  no matches, all 5 are new lines):
  - iPad Pro 13 M5 (MDYJ4LL/A, UPC 195950398090) vs
    apple-ipad-pro-m5-11 (MDWK4LL/A, UPC 195950395419): distinct
    size, MPN and UPC — not a duplicate.
  - PlayStation Portal (MPN 1000041319, UPC 711719579779): no Portal
    in the set; closest are DualSense controllers (different product
    class, different codes) — not a duplicate.
  - Switch Neon (HADSKABAA, UPC 045496883775) vs
    nintendo-switch-oled-neon (HEGSKABAA, UPC 045496883409),
    nintendo-switch-oled-white (UPC 045496883386) and the Joy-Con
    pair (HACAJAEAA, UPC 045496590130): distinct non-OLED console
    line — not a duplicate.
  - G Pro X Superlight 2 DEX Black (910-007328) vs
    logitech-g-pro-x-superlight-2-black (910-006628, UPC
    097855177797): distinct ergonomic asymmetric variant, different
    MPN — not a duplicate.
  - Bose Ultra Open Earbuds 2nd Gen Black (897806-0010, UPC
    017817862714) vs bose-qc-earbuds-black (888507-0100, UPC
    017817853460) and bose-qc-ultra-2-black (890101-0100, UPC
    017817859585): distinct open-ear line — not a duplicate.
- Apple iPad Pro 13-inch M5, 256GB Wi-Fi, Space Black (MDYJ4LL/A) —
  identifiers VERIFIED: UPC 195950398090 (Adorama US spec table,
  Space Black 256GB Wi-Fi Standard Glass + eBay US, MPN MDYJ4LL/A,
  agree), MPN MDYJ4LL/A (Apple direct URL + Best Buy US SKU 6586881
  + Abt + Adorama agree). Excluded: Amazon renewed UPC 728434107965
  (conflicting, renewed-only). Quotes (3): Apple direct $1,499.00
  (page-verified JSON-LD), Staples $1,499.00, Abt $1,424.00 (Comp.
  Value $1,499). Candidate price $1,499 confirmed as the 256GB list
  price; PhoneArena's $1,299 MSRP figure is wrong/stale.
- Sony PlayStation Portal Remote Player, White (1000041319) —
  identifiers VERIFIED: UPC 711719579779 (eBay US, White, MPN
  1000041319 + Snapklik, Model 1000041319 + Canex CA SKU agree),
  MPN 1000041319 (R.C. Willey + Abt Midnight Black is 1000044180, a
  different colorway). Excluded: regional barcode 711719580782
  (LDLC/Gamesmen AU); Ayoub $240 row (CFI-Y1018, overseas seller).
  Quotes (3): PlayStation Direct $249.00 (price-only; crawl mixed
  Currently Unavailable / Low stock flags), NFM $249.99 (JSON-LD
  InStock), R.C. Willey $249.99 (Model 1000041319). Manual model is
  CFI-Y1001; retail MPN is 1000041319.
- Nintendo Switch, Neon Blue/Neon Red set (HADSKABAA; SKU 117972) —
  identifiers VERIFIED: UPC 045496883775 (Nintendo US official store
  page itself, SKU 117972, GTIN 00045496883775 + Amazon B0BFJWCYTL,
  Model HADSKABAH, agree), MPN HADSKABAA (Amazon B07VGRJDFY +
  BuyDig agree; Best Buy/Amazon B0BFJWCYTL spell it HADSKABAH —
  recorded in the entry notes). The older HADSKABAA UPC 045496882174
  (ASIN B07VGRJDFY, 2019 red-box) conflicts with Nintendo's current
  page and was not pinned; HACSKABAA is the 2017 original revision,
  a different SKU. Quotes (3): Nintendo direct $339.99 (JSON-LD
  InStock), NFM $339.99, Best Buy $334.00 (Model HADSKABAH, SKU
  10951790, search-index read, below MSRP).
- Logitech G Pro X Superlight 2 DEX, Black (910-007328) —
  identifiers PENDING (identifiers empty, DualSense Edge precedent):
  MPN 910-007328 confirmed (Logitech G US store URL + Best Buy SKU
  12726725 + Quill) but no US retailer spec page states the UPC
  after repeated searches. B&H White 910-007363 is UPC 097855200471
  and Magenta 910-007371 is UPC 097855200457; the B&H Black page
  (LOPROXS2DBLK) exists but its UPC is not surfaced in the search
  index. Regional part numbers 910-007358/910-007359 and the DEX SE
  (910-007831, $129.99) are different models, excluded. Quotes (3):
  Logitech G direct $159.99 (In stock. Ready to ship, JSON-LD
  InStock), Best Buy $159.99, CDW $159.99.
- Bose Ultra Open Earbuds (2nd Gen), Black (897806-0010) —
  identifiers VERIFIED: UPC 017817862714 (B&H Photo US spec page,
  Black, 897806-0010 + Snapklik, Model 897806-0010 + Harvey Norman
  AU agree), MPN 897806-0010 (Abt US + B&H + Bose URL agree).
  Announced 2026-09-17, US launch 2026-10-01, $299. Quotes (3):
  Bose direct $299.00 (price-only on page text; $299 confirmed by
  Bose press release 2026-09-17), Abt $299.00 (JSON-LD InStock),
  B&H $299.00 (In Stock). 1st-gen Ultra Open rows ($349/$299) are a
  different model, excluded.
- Eval on the new snapshot: 57 models, 51 verified identifiers, 5
  with quotes, 15 total quotes, 0 identifier-matched, 15 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 52 →
  57 / 47 → 51 for the approved expansion).

## 045 — 2026-11-06: Expansion batch 7 — 57 → 62 models (DECISIONS 029)

- Membership check (against the 57-model set, by name, MPN and UPC —
  no matches, all 5 are new lines):
  - MacBook Neo (MHFH4LL/A) vs apple-macbook-pro-14-m6 (MHWT4LL/A),
    apple-macbook-air-13-m5, apple-macbook-air-15-m5,
    apple-mac-mini-m6: distinct entry-laptop line, different MPN —
    not a duplicate.
  - PS5 1TB disc (1000049888, UPC 711719021452) vs
    sony-ps5-digital-825gb (1000049898, UPC 711719021483) and
    sony-ps5-pro (CFI-7021): distinct disc console, different MPN
    and UPC — not a duplicate.
  - Switch Pro Controller (HACAFSSKA, UPC 045496590161) vs
    nintendo-switch-2-pro-controller (BEE-008, UPC 045496885861):
    distinct original line, different MPN and UPC — not a
    duplicate.
  - MX Mechanical Tactile Quiet Graphite (920-010547, UPC
    097855174659) vs logitech-mx-keys-mini-black (920-010475) and
    logitech-mx-keys-s-pale-grey (920-011559): distinct mechanical
    line, different MPN and UPC — not a duplicate. The MX
    Mechanical Mini (Dell $149.99 rows) is a different model and
    was not added.
  - Xbox Elite Series 2 Black (FST-00001, UPC 889842196344) vs
    xbox-wireless-controller-black (1914, UPC 196388518159):
    distinct pro line, different MPN and UPC — not a duplicate.
    The Elite Series 2 Core (4IK-00001/4IK-00002, $134.99–$149.99)
    is a different line and was not added.
- Apple MacBook Neo 13-inch, A18 Pro, 8GB/256GB, Blush (MHFH4LL/A) —
  identifiers PENDING (identifiers empty, DualSense Edge / DEX
  precedent): MPN MHFH4LL/A confirmed (Apple US buy page title
  "Buy MacBook Neo, Blush, 256GB" + Best Buy US Model MHFH4LL/A,
  SKU 6615878) but no US source states a UPC for the Blush
  variant. The only Neo UPC found, 195950852745, is Indigo
  MHFF4LL/A's (B&H standalone page + Canex CA + eBay agree) and
  was not copied across colors; Courts Barbados lists it against
  MHFH4LL/A but its fields are garbled (GTIN 472384200015) and it
  mislabels the color. EveryMac's $599 256GB figure is stale/wrong
  against live $699. Quotes (2): Apple direct $699.00 (Meta
  Catalog brand_direct row), Best Buy $699.00 (page-verified
  JSON-LD InStock). Excluded: NFM $854 (Silver 256GB + 3-year
  AppleCare+ bundle), 512GB tiers $799 (MHFC4LL/A, MHFJ4LL/A,
  MHFE4LL/A, MHFG4LL/A), education-store rows ($738–$850).
- Sony PlayStation 5 Slim Console 1TB, disc, White (CFI-2100 model
  group; retail MPN 1000049888) — identifiers VERIFIED: UPC
  711719021452 (Amazon B0FRGTYSL5, Model Number CFI-2100, MPN
  1000049888 + two eBay US listings agree), MPN 1000049888 (Best
  Buy Model + Amazon MPN agree). Correction: the US disc model is
  NOT CFI-2016 (EU disc code; 15 = US, 16 = EU — eBay US lists the
  CFI-2000-group disc as CFI-2015, UPC 711719573364; PCShop.ge
  lists the CFI-2100-group disc as CFI-2116); the current US disc
  is the CFI-2100 group (CFI-2115 per JNLGame). Quotes (3):
  PlayStation Direct $649.00 (price-only; crawl mixed Currently
  Unavailable / Coming Soon / Low stock flags), Best Buy $649.99
  (page-verified, sold by Best Buy, SKU 6646419), Sam's Club
  $649.00 (standalone feed row). Excluded: Staples $722.99 (old
  CFI-2000 model 1000039671), marketplace rows $789–$1,246.99,
  game bundles ($1,040.99/$799.99/$699.99), rental rows
  ($26.99/$29.99/$100).
- Nintendo Switch Pro Controller, Black (HAC-013; retail MPN
  HACAFSSKA) — identifiers VERIFIED: UPC 045496590161 (Amazon
  B01NAWKYZ0, GTIN 00045496590161 + Abt page title + Newegg URL
  slug + Poggers item UPC agree), MPN HACAFSSKA (Amazon model
  number + MPN; HAC-013 is the hardware model per Nintendo Support
  US + Wikipedia). Quotes (3): Dell $79.99, NFM $79.99, Target
  $79.98 (product-page JSON-LD InStock, A-52180631; Target search
  listings show $79.99). Nintendo direct store page not re-reached
  (2026-10-31 sweep had $79.99 on nintendo.com); Abt lists it as
  no longer available. Excluded: Zelda/Smash/Splatoon special
  editions ($54.99–$140.99), third-party pads, Switch 2 Pro
  Controller rows. Wikipedia notes EU discontinuation February
  2027; the US listing is current as of 2026-11-06.
- Logitech MX Mechanical, full-size, Tactile Quiet, Graphite
  (920-010547) — identifiers VERIFIED: UPC 097855174659 (Amazon
  B09LK1P1RD, GTIN 00097855174659 + eBay UPC 0097855174659 agree),
  MPN 920-010547 (Amazon + eBay + Best Buy SKU 6502579 + Target +
  Staples agree). MPN mapping corrected: 920-010547 is Tactile
  Quiet; 920-010548 is Linear (Best Buy + BuyDig agree; its UPC
  097855174666 excluded). Quotes (3): Logitech direct $179.99
  (page-verified JSON-LD InStock, "In stock. Ready to ship"),
  Dell $169.99, Best Buy $179.99 (page-verified JSON-LD InStock,
  sold by Best Buy). Target $179.99 (JSON-LD InStock) also
  confirmed. Candidate price $149.99 corrected: it was the Oct 31
  LogiWork Deal Days sale price; current full-size list is
  $179.99 and the $149.99 rows today are the Mini (different
  model, excluded).
- Microsoft Xbox Elite Wireless Controller Series 2, Black
  (FST-00001) — identifiers VERIFIED: UPC 889842196344 (Amazon
  B07SFKTLZM first-listed + eBay agree for FST-00001 Black), MPN
  FST-00001 (Amazon item model number + eBay MPN + Microsoft Store
  product ID 8RSN7J6375GG cross-ref). Amazon's other two codes
  (889842613926, 750466003847) are unattributed variants, excluded;
  Core codes 4IK-00001/4IK-00002 are a different line. Quotes (3):
  Microsoft direct $167.99 (page-verified JSON-LD; stock not
  confirmed in page text), Target $167.99, Best Buy $159.99 sale
  (list $179.99). CDW $183.99 not used. Amazon flags the ASIN
  "discontinued by manufacturer" but Microsoft/Target/Best Buy all
  list it new on 2026-11-06, so it stays in as a current US line.
- Eval on the new snapshot: 62 models, 55 verified identifiers, 5
  with quotes, 14 total quotes, 0 identifier-matched, 14 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 57 →
  62 / 51 → 55 for the approved expansion).

## 046 — 2026-11-06: Expansion batch 8 — 62 → 67 models (DECISIONS 030)

- Membership check (against the 62-model set, by name, MPN and UPC —
  no matches, all 5 are new lines):
  - iMac M6 10-core Blue (MH094LL/A, UPC 195950838091) vs
    apple-mac-mini-m6 (MHQK4LL/A, UPC 195951021089),
    apple-macbook-pro-14-m6 (MHWT4LL/A), apple-macbook-air-13-m5,
    apple-macbook-air-15-m5, apple-macbook-neo-13-256gb-blush
    (MHFH4LL/A): no iMac in the set at all; distinct desktop line,
    different MPN and UPC — not a duplicate. The M4 iMac rows in
    the feed (MWV13LL/A etc., $1,699) are the outgoing model and
    were not added.
  - WH-1000XM4C Black (WH1000XM4C/B) vs sony-wh1000xm5-black
    (WH1000XM5/B, UPC 027242923232) and sony-wh1000xm6-black
    (WH1000XM6/B, UPC 027242930698): distinct 2026 M4-refresh line,
    different model number — not a duplicate. The original XM4
    (WH1000XM4/B, UPC 027242919419) is a different model and was
    not added.
  - PULSE Elite Midnight Black (1000044173) vs
    sony-playstation-portal (1000041319, UPC 711719579779),
    sony-dualsense-white, sony-dualsense-edge-black-white: no
    PULSE headset in the set; distinct headset line, different MPN
    — not a duplicate. The PULSE 3D (CFI-ZWH1) and PULSE Explore
    earbuds (CFI-ZWE1) are different models and were not added.
  - ERGO K860 Graphite (920-009166, UPC 097855151667) vs
    logitech-mx-keys-s-pale-grey (920-011559), logitech-mx-keys-mini-
    black (920-010475), logitech-mx-mechanical-tactile-quiet-
    graphite (920-010547): distinct split ergonomic line, different
    MPN and UPC — not a duplicate. The K860 for Business
    (920-010175, Logi Bolt) is a different SKU and was not added.
  - K8 HE Special Edition Black (K8H-F1, EAN 4894979028990) vs
    keychron-k8-ultra-8k (K8U-J1, EAN 4894979057969): distinct Hall
    Effect line, different SKU and EAN — not a duplicate. The K8
    HE Standard Version (K8H-J1), All-Wood Special Edition
    ($199.99) and Lime-switch variants are different variants and
    were not added.
- Apple iMac 24-inch M6, 10-core CPU/GPU, 16GB/256GB, Blue
  (MH094LL/A) — identifiers VERIFIED: UPC 195950838091 (B&H Photo
  US spec page for the exact MPN — single source so far, launch
  day; EveryMac still lists M6 iMac identifiers as Pending, so
  re-confirm on the next refresh), MPN MH094LL/A (Apple US buy
  page + Best Buy Model + EveryMac + MacSolutions Plus agree).
  Correction: the new iMac is M6, not M5 — it skips M5 entirely
  (announced 2026-10-27, pre-orders Oct 28, availability Nov 6,
  today). Quotes (3): Apple direct $1,499.00 (US buy page
  MH094LL/A, JSON-LD price; stock not stated in the page-text
  crawl), Best Buy $1,499.00 (page-verified JSON-LD InStock, sold
  by Best Buy, SKU 6566940), B&H $1,499.00 (New Release, In Stock,
  JSON-LD InStock). The Meta Catalog feed returned no M6 rows at
  all (all M4/M3/M1), so all three quotes are page-verified.
  Excluded: M4 iMac rows ($1,499–$2,099, incl. Apple direct M4
  colors $1,699), 12-core tiers ($1,699–$2,099), nano-texture
  ($1,899, MH2U4LL/A), M1 marketplace/rental rows.
- Sony WH-1000XM4C, Black (WH1000XM4C/B) — identifiers PENDING:
  MPN WH1000XM4C/B confirmed (Best Buy Model + Sony US store +
  Adorama + Canada Computers + Abt WH1000XM4CB agree) but no UPC
  found for Black in any US source. The only XM4C barcode found,
  4548736181861, is the Platinum Silver EAN (Harvey Norman AU,
  WH1000XM4CS) and was not copied across colors; the original XM4
  Black UPC 027242919419 (Abt) belongs to WH1000XM4/B and was
  excluded. Quotes (3): Best Buy $299.99 (WH1000XM4C/B, SKU
  6689199, sold by Best Buy), Target $299.99 (JSON-LD InStock,
  A-1012764580), Sweetwater $298.00 (feed row, WH1000XM4CB). Sony
  direct lists the model at $299.99 (store JSON-LD, same price all
  colors; Sony Sept 7 2026 announcement) and Abt/Nordstrom/
  Crutchfield $298.00 also confirmed. The XM4C is a 2026 hardware
  refresh of the 2020 XM4 (retuned sound, 10-band EQ, Bluetooth
  6.0, replaceable battery), announced Sept 7 2026. Excluded:
  original XM4 rows ($312.99–$349.99), XM4C Silver/Lavender
  colorways, FocusCamera/BuyDig accessory bundles.
- Sony PULSE Elite Wireless Headset, Midnight Black (retail MPN
  1000044173) — identifiers PENDING: MPN 1000044173 confirmed
  (Best Buy Model + P.C. Richard MODEL + ShopCGX + Big Apple Buddy
  agree) but the UPC was not verified from a non-Amazon US source.
  The only UPC seen, 711719588009, appears on a single Amazon
  listing (hardware model CFI-ZWH2) with no second source, so it
  was not recorded. The EU retail code 1000044483 (barcode
  711719590392) is a different retail code and was not copied.
  CFI-ZWH1 is the PULSE 3D headset, not the Elite. Quotes (3):
  PlayStation Direct $149.00 (price-only; crawl mixes Currently
  Unavailable / Low stock / Coming Soon flags), Best Buy $149.99
  (page-verified JSON-LD InStock, sold by Best Buy, SKU 6614841),
  P.C. Richard $149.99 (JSON-LD InStock, ships by Mon, Nov 9).
  Newegg $149.99 and Walmart $149.00 also confirmed (feed rows).
  Midnight Black released 2025-02-20; the White Elite is a
  different colorway. Excluded: PULSE 3D ($99.99), PULSE Explore
  earbuds ($149.99–$199.99), White Elite ($149), skins-voucher
  bundle ($229.99), earpads accessory ($19.99).
- Logitech ERGO K860, Graphite, standard edition (920-009166) —
  identifiers VERIFIED: UPC 097855151667 (Adorama US spec page,
  MFR 920-009166 + B&H kit pages, K860 section + eBay US item
  specifics agree), MPN 920-009166 (Dell manufacturer part + Best
  Buy Model + Adorama MFR + CompSource + DirectDial agree).
  Correction vs the 2026-10-31 candidate price: $119.99 was an
  Amazon-only sale price (TechTimes 2026-10-19, 20% off the
  $149.99 MSRP) and no Amazon price is used; the current
  first-party list is $149.99. The feed's Dell $129.99 row is stale
  (Dell page text now $149.99) and the feed's B&H $159.99 row is
  the K860 for Business (920-010175, Logi Bolt). Quotes (3): Best
  Buy $149.99 (page-verified JSON-LD InStock, sold by Best Buy,
  SKU 6395346), Dell $149.99 (page text, MPN 920-009166), Newegg
  $149.99 (feed row, 920-009166). Logitech US direct lists the
  Business variant, not the standard consumer page, so no
  Logitech-direct quote this batch. Excluded: K860 for Business
  (920-010175, $139.99–$193.99), regional MPNs 920-009167/
  920-010107/920-010348, K860+mouse kits ($224.98) and Mk860
  bundle ($338.99), Woot $109.99 (deal-site row, not used).
- Keychron K8 HE, Special Edition, Black, Gateron Double-Rail
  Magnetic Nebula Switch (K8H-F1) — identifiers VERIFIED: EAN
  4894979028990, SKU K8H-F1 (Keychron official store public
  product JSON, browser-verified 2026-11-06; Special Edition
  White K8H-Q1 is 4894979029003, Standard Black K8H-J1 is
  4894979028952). Correction vs the 2026-10-31 candidate note:
  $139.99 is the Special Edition (OSA double-shot PBT, wood
  trim); the Standard Version is $129.99 (K8H-J1) and is currently
  unavailable at Keychron. The feed's keychron.com $139.99 row is
  the Japan JIS Layout product, a different layout, and was not
  used. Quotes (1): Keychron direct $139.99 (official store JSON,
  available: true; the K8 HE is sold only through Keychron's own
  store). Excluded: Newegg rows $221.48–$273.99 (third-party
  inflated), All-Wood Special Edition ($199.99), Lime-switch
  variants (unavailable, no barcode), K8/K8 Pro/K8 Max/K8 Ultra
  8K and Q1/Q5/Q6/J2/K10 HE rows.
- Eval on the new snapshot: 67 models, 58 verified identifiers, 5
  with quotes, 13 total quotes, 0 identifier-matched, 13 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 62 →
  67 / 55 → 58 for the approved expansion).

## 047 — 2026-11-06: Expansion batch 9 — 67 → 72 models (DECISIONS 031)

- Membership check (against the 67-model set, by name, MPN and UPC —
  no matches, all 5 are new lines):
  - Mac Studio M5 Max 36GB/512GB Silver (MHL64LL/A, UPC
    195951078564) vs apple-mac-mini-m6 (MHQK4LL/A, UPC
    195951021089), apple-imac-m6-24-10core-blue (MH094LL/A, UPC
    195950838091), apple-macbook-pro-14-m6 (MHWT4LL/A),
    apple-macbook-air-13-m5, apple-macbook-air-15-m5,
    apple-macbook-neo-13-256gb-blush (MHFH4LL/A): no Mac Studio
    in the set at all; distinct desktop line, different MPN and
    UPC — not a duplicate. The M4 Max (MU963LL/A), M3 Ultra
    (MU973LL/A), M2 Max/Ultra rows in the feed are outgoing
    generations and were not added.
  - ULT WEAR Black (WHULT900N/B, UPC 027242928688) vs
    sony-wh1000xm5-black (WH1000XM5/B, UPC 027242923232),
    sony-wh1000xm6-black (WH1000XM6/B, UPC 027242930698),
    sony-wh1000xm4c-black (WH1000XM4C/B): distinct ULT Power
    Sound bass line (WH-ULT900N, 2024), different model number
    and UPC — not a duplicate.
  - PULSE Explore Midnight Black (retail MPN 1000044170, CFI-ZWE1)
    vs sony-pulse-elite-midnight-black (retail MPN 1000044173),
    sony-playstation-portal (1000041319, UPC 711719579779),
    sony-dualsense-white, sony-dualsense-edge-black-white: no
    PULSE earbuds in the set; the Elite is the over-ear headset
    (different MPN), the Explore is the earbuds line — not a
    duplicate. The PULSE 3D (CFI-ZWH1) is a different headset and
    was not added.
  - Wave Keys Graphite (920-011898) vs logitech-ergo-k860-graphite
    (920-009166, UPC 097855151667), logitech-mx-keys-s-pale-grey
    (920-011559), logitech-mx-keys-mini-black (920-010475),
    logitech-mx-mechanical-tactile-quiet-graphite (920-010547):
    no Wave Keys in the set; distinct wavy-keyframe ergonomic
    keyboard, different MPN — not a duplicate. The MK670 combo
    (920-012059), Wave Keys for Business (920-012058) and Wave
    Keys for Mac (920-012402) are different SKUs and were not
    added.
  - Sport Open Earbuds Black (901149-0010) vs
    bose-qc-earbuds-black (888507-0100, UPC 017817853460),
    bose-qc-ultra-2-black (890101-0100, UPC 017817859585),
    bose-ultra-open-earbuds-2nd-gen-black (897806-0010, UPC
    017817862714): distinct 2026 clip-on sport line, different
    MPN — not a duplicate. The original 2021 Sport Open Earbuds
    (857628-0010, UPC 017817826211) are a different product and
    were not added.
- Apple Mac Studio, M5 Max 18-core CPU/32-core GPU, 36GB/512GB,
  Silver (MHL64LL/A) — identifiers VERIFIED: UPC 195951078564
  (B&H US spec page + Adorama US UPC Codes list agree), MPN
  MHL64LL/A (Apple US buy page + B&H + Best Buy US Model +
  EveryMac agree; Mac17,14, A3545). Quotes (3): Apple direct
  $2,499.00 (JSON-LD price; stock not stated in page-text crawl),
  B&H $2,499.00 (page-verified In Stock, JSON-LD InStock), Best
  Buy $2,499.00 (Model MHL64LL/A, SKU 6566932, sold by Best Buy).
  Adorama $2,399.00 also seen. The B&H $2,299 sale price reported
  by MacPrices on Oct 14/28 is gone — the B&H page today shows
  $2,499.00. Excluded: M5 Ultra ($5,499, MHL74LL/A), 40-core GPU
  tiers (48GB/1TB $3,399 Z1U4000E9), M4 Max/M3 Ultra/M2
  marketplace rows, the feed's MU963LL/A $2,499 row (old MPN,
  new price), UK MHL64B/A (UPC 195951078380) and AU MHL64X/A
  (UPC 195951078724) regional variants.
- Sony ULT WEAR, Black (WHULT900N/B) — identifiers VERIFIED: UPC
  027242928688 (Amazon.com WHULT900NB.UC + Simcoe AV Canada
  authorized-dealer barcode + ShopCGX US Style agree), MPN
  WHULT900N/B (Best Buy Model + Crutchfield MFR + BuyDig agree).
  Quotes (3): Best Buy $148.00 (SKU 6576179, Holiday Deal, comp
  value $248.00), Crutchfield $148.00 (In Stock, Item 158ULT900B,
  $100 off $248.00), BuyDig $148.00 (WHULT900N/B). Correction vs
  the 2026-10-31 candidate price: $249.99 is the list price; the
  current street price is $148 at all three retailers. Excluded:
  headphone+adapter/stand/warranty bundles ($169.99-$386),
  Target gSport case bundle ($249.99, third-party seller),
  Coolblue NL $106 (non-US), the $25 copy row, Macy's SD-card
  bundle ($386), White UPC 027242929449.
- Sony PULSE Explore Wireless Earbuds, Midnight Black (retail MPN
  1000044170, CFI-ZWE1) — identifiers PENDING: MPN 1000044170
  confirmed (Best Buy Model + ShopCGX + P.C. Richard MODEL + Big
  Apple Buddy agree) but the UPC was not verified from a
  non-Amazon US source. The only US UPC seen, 711719587972,
  appears on Amazon listings (ASIN B0DSQSX7FB) with no second
  source; the UK/AU barcode 711719590231 (HMV + Gamesmen) is a
  different regional code and was not copied. Quotes (3): Best
  Buy $149.99 (page-verified JSON-LD InStock, Model 1000044170,
  SKU 6614843, sold by Best Buy), Target $149.99 (feed row,
  A-94472835), GameStop $149.99 (feed row). ShopCGX $149.99
  (feed row, Model 1000044170, InStock) also confirmed. P.C.
  Richard $199.99 OutOfStock is the list price. Excluded: White
  Explore, PULSE Elite (1000044173), PULSE 3D (CFI-ZWH1),
  PlayStation Link USB adapter ($24.99-$30), the $114.99
  secret-castle row (unverified seller).
- Logitech Wave Keys, Graphite (920-011898) — identifiers PENDING:
  MPN 920-011898 confirmed (Amazon.com US Mfr Part Number +
  Ryans Graphite agree) but the UPC 097855191533 appears only on
  that Amazon listing, with no second US source. Quotes (3):
  Logitech direct $69.99 (page-verified JSON-LD InStock; page
  default color Off-white, price uniform $69.99 across colors),
  Lenovo $69.99 (feed row, 'Wave Keys Wireless Ergonomic
  Keyboard - Graphite' — suspected, no identifier in the feed
  row), Newegg $69.99 (feed row — suspected). Correction vs the
  2026-10-31 candidate note: $69.99 is the current price (the
  2023 launch price was $59.99 per Logitech's blog). Excluded:
  MK670 combo 920-012059 ($89.99), Wave Keys for Business
  920-012058 ($76.99-$139.99), Wave Keys for Mac 920-012402,
  Sand 920-013925 2026 refresh (B&H $69.99, Staples $77.27),
  Wave Keys + Lift combos ($119.99), Rose / Off-White (Off-White
  is 920-012275), US International layout 920-012304 (EAN
  5099206117471), AU Graphite 920-012281, 920-013269 (a
  single-source roundup figure conflicting with 920-011898),
  the $50.97 / $81.10 / $86 Newegg rows (unverified variants).
- Bose Sport Open Earbuds, Black (901149-0010) — identifiers
  PENDING: MPN 901149-0010 confirmed (Best Buy Model + Abt +
  The Good Guys AU + BuyDig feed agree) but no UPC was found for
  the Black variant in any US source. B&H publishes only the
  Eucalyptus Green UPC 017817865449, which was not copied across
  colors. Quotes (3): Best Buy $199.00 (page-verified JSON-LD
  InStock, Model 901149-0010, SKU 6688450, sold by Best Buy),
  Abt $199 (page-verified price), Lenovo $199 (feed row,
  brand_direct — suspected, no identifier in the feed row).
  Bose direct price was not shown in the bose.com page text this
  batch. Excluded: the original 2021 Sport Open Earbuds
  857628-0010 (UPC 017817826211, ASIN B08VRLZGMF — a different
  in-ear product), Eucalyptus Green 901149-0030 / White Smoke
  901149-0020, Best Buy charger bundle ($202.99), BuyDig $204.
- Eval on the new snapshot: 72 models, 60 verified identifiers, 5
  with quotes, 15 total quotes, 0 identifier-matched, 15 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 67 →
  72 / 58 → 60 for the approved expansion).

## 048 — 2026-11-06: Expansion batch 10 — 72 → 77 models (DECISIONS 032)

- Membership check (against the 72-model set, by name, MPN and UPC —
  no matches, all 5 are new lines):
  - Studio Display (2026), Standard glass, Tilt-adjustable stand
    (MFEX4LL/A, UPC 195950529173) vs apple-mac-studio-m5-max-36gb-
    512gb-silver (MHL64LL/A, UPC 195951078564),
    apple-imac-m6-24-10core-blue (MH094LL/A, UPC 195950838091),
    apple-mac-mini-m6 (MHQK4LL/A, UPC 195951021089): no monitor in
    the set at all; distinct display line, different MPN and UPC —
    not a duplicate. The 2022 Studio Display (MK0U3LL/A, UPC
    0194253030447) is the superseded generation and was not added;
    the Studio Display XDR (from $3,299) is a separate line and was
    not added.
  - LinkBuds Fit Black (WFLS910N/B, UPC 027242929289) vs
    sony-wf1000xm5-black (WF1000XM5/B, UPC 027242925601),
    sony-wf1000xm6-black (WF1000XM6/B, UPC 027242933460),
    sony-wh1000xm5-black, sony-wh1000xm6-black, sony-wh1000xm4c-
    black, sony-ult-wear-black (WHULT900N/B, UPC 027242928688):
    distinct open-fit LinkBuds line (WF-LS910N, 2024, Air Fitting
    Supporters), different model number and UPC — not a duplicate.
    The LinkBuds Open (also $228) is a different line and was not
    added.
  - Access Controller White (retail MPN 1000037579, CFI-ZAC1) vs
    sony-dualsense-white, sony-dualsense-edge-black-white
    (CFI-ZCP1), sony-playstation-portal (1000041319, UPC
    711719579779), sony-pulse-elite-midnight-black (1000044173),
    sony-pulse-explore-midnight-black (1000044170): no
    accessibility controller in the set; the Access (CFI-ZAC1) is
    the PS5 accessibility kit, different MPN from every controller
    in the set — not a duplicate.
  - POP Keys Cosmos (920-011233) vs logitech-mx-mechanical-tactile-
    quiet-graphite (920-010547, UPC 097855174659),
    logitech-mx-keys-s-pale-grey (920-011559),
    logitech-mx-keys-mini-black (920-010475),
    logitech-ergo-k860-graphite (920-009166, UPC 097855151667),
    logitech-wave-keys-graphite (920-011898): no POP Keys in the
    set; distinct typewriter-style emoji-key keyboard, different
    MPN — not a duplicate. The POP Icon Keys ($49.99) are a
    different keyboard line and were not added; Blast Yellow
    920-010707, Heartbreaker Rose 920-010709, Mist 920-011232 and
    Daydream are different colorways and were not added.
  - Elite Wireless Controller Series 2 – Core White (4IK-00001) vs
    xbox-elite-series-2-black (FST-00001, UPC 889842196344),
    xbox-wireless-controller-black (1914, UPC 196388518159):
    distinct cheaper Elite line (Core, no component pack / dock /
    case), different MPN — not a duplicate. The 2025 Core
    colorways (Blue, Red and Blue, Green and Blue, Astral Purple,
    Gray, Dark Green) are different models and were not added.
- Apple Studio Display (2026), Standard glass, Tilt-adjustable
  stand (MFEX4LL/A) — identifiers VERIFIED: UPC 195950529173
  (B&H US spec page for the exact MPN + the B&H Studio Display
  with AppleCare+ page, which lists the same display UPC
  195950529173 alongside the kit UPC 195951182148, agree), MPN
  MFEX4LL/A (Abt US Model + Apple US buy page agree; UK MFEX4B/A
  GTIN 195950528992 excluded). Quotes (3): Apple direct $1,599.00
  (buy page "from $1,599", base tilt config; page JSON-LD $1,999
  is a different selected config), B&H $1,549.00 (page-verified
  In Stock, JSON-LD InStock; Holiday Savings $50 off $1,599,
  limited supply at this price), Abt $1,599.00 (Model MFEX4LL/A,
  JSON-LD InStock). Correction vs the 2026-10-31 candidate note:
  the current Studio Display is the March 2026 refresh (A19,
  Thunderbolt 5, 12MP Center Stage with Desk View, 27-inch 5K
  60Hz 600-nit panel, on sale 2026-03-11), not the 2022 model
  (A13, Thunderbolt 3, MK0U3LL/A, UPC 0194253030447). Excluded:
  Studio Display XDR (from $3,299, MFE* XDR codes), MFEW4LL/A
  tilt-and-height $1,999, MFEY4LL/A VESA $1,599, MFF14LL/A nano
  tilt $1,899, MFF04LL/A nano tilt-and-height $2,299, MFF24LL/A
  nano VESA, the 2022 MK0U3LL/A, the feed's $5,499 Mac Studio row
  (a computer, not a display), Samsung/VITURE monitor rows.
- Sony LinkBuds Fit, Black (WFLS910N/B) — identifiers VERIFIED:
  UPC 027242929289 (B&H US spec page for the exact MPN + Tanotis
  WFLS910N/B agree), MPN WFLS910N/B (Best Buy US Model, SKU
  6594431 + B&H agree). Quotes (3): Best Buy $199.99 (Model
  WFLS910N/B, SKU 6594431, JSON-LD price; stock not stated in the
  page-text crawl), B&H $198.00 (page-verified; Special Order,
  expected availability 2-4 Weeks — not in stock at B&H; Holiday
  Savings $30 off $228.00), Crutchfield $198.00 (feed row —
  suspected, no identifier in the feed row). Correction vs the
  2026-10-31 candidate price: $229.99 is the list price; the
  current street price is $198–$199.99. Dell Black $229.99
  (brand_direct) and Sony direct Pink $229.99, sale $199.99, also
  seen. Excluded: LinkBuds Open ($228, different line), White /
  Sage Green / Pink / Violet colorways, LinkBuds Fit + accessories
  combos (Sony Panama store), the NZ EAN 4548736157897.
- Sony Access Controller, White (retail MPN 1000037579, CFI-ZAC1)
  — identifiers PENDING: retail MPN 1000037579 confirmed (Best
  Buy US Model, SKU 12348387) and hardware model CFI-ZAC1
  confirmed (playstation.com + SIE manuals), but no UPC was
  verified from a US source. The only barcode seen, 711719567929,
  is a UK EAN (Very.co.uk) with no US source and was not copied.
  Quotes (3): PlayStation Direct $89.00 (page-verified, Color:
  White, release 12/06/2023; stock not stated in the page-text
  crawl), GameStop $89.99 (feed row — suspected), Target $87.99
  (Target search listing — suspected). Correction vs the
  2026-10-31 candidate price: $89 is $89.00 direct / $89.99 list
  (Best Buy comp value $89.99). Excluded: Best Buy $79.95 (sold
  by marketplace seller A2Z Games Inc, DECISIONS 021), CDW
  $117.99 (inflated vs list), Siemens industrial "access
  controller" rows (different products), the $250 961souq row
  (non-US). White is the only colorway.
- Logitech POP Keys, Cosmos (920-011233) — identifiers PENDING:
  MPN 920-011233 confirmed (Dell US Manufacturer Part Number +
  Colamco + BuyDig + iFixit agree; logitech.com product URL
  carries .920-011233), but the UPC 097855179401 appears only on
  the Amazon listing (ASIN B0BMX9KRDN), with no second US source,
  so identifiers stay empty per the Wave Keys precedent. Quotes
  (3): Logitech direct $99.99 (page-verified JSON-LD InStock;
  Color Cosmos), Dell $89.99 (feed row, brand_direct — suspected;
  sale off the $99.99 list), Colamco $99.99 (search-verified, MPN
  920-011233 stated). Correction vs the 2026-10-31 candidate note:
  $99.99 is confirmed current. Excluded: Blast Yellow 920-010707
  (Best Buy $69.99 sale), Heartbreaker Rose 920-010709 ($117.22),
  Mist 920-011232, Daydream, the POP Icon Keys line ($49.99),
  POP Mouse rows ($29.99–$39.99), the AU Cosmos Lavender
  920-011227 (GTIN 097855179340), the POP Keys + POP Mouse combo,
  Target $111.22 (marketplace seller Mega Retail Store), the
  920-010817 feed row (not Cosmos — Cosmos is 920-011233).
- Xbox Elite Wireless Controller Series 2 – Core, White
  (4IK-00001) — identifiers PENDING: MPN 4IK-00001 confirmed
  (Best Buy US Model + P.C. Richard MODEL + ThinkEdu + Microsoft
  Store agree), but the UPC was not verified from a US source.
  The only barcodes seen conflict and are both non-US: Gamesmen
  AU 889842717082 vs a Latvian listing 889842717075; neither was
  copied. Quotes (3): Microsoft direct $111.74 (page-verified
  JSON-LD price; stock not confirmed in the page text), Best Buy
  $149.99 (Model 4IK-00001, SKU 6514400, price shown on the Best
  Buy reviews-page crawl), P.C. Richard $149.99 (MODEL:
  4IK-00001, JSON-LD). Correction vs the 2026-10-31 candidate
  range $111.74–$139.99: $111.74 is the current Microsoft Store
  sale price and $149.99 is the current retailer list (Kohl's and
  Lenovo also $149.99; Target lists it at $109.99); the $139.99
  ShopCGX feed row is titled "Series 2", not Core, and was not
  used. Excluded: the full Elite Series 2 Black (FST-00001,
  $159.99–$179.99), the 2025 Core colorways (Blue, Red and Blue,
  Green and Blue, Astral Purple, Gray, Dark Green, all $149.99
  at Best Buy), the $289.98 dual-controller bundle, NFM $106.99
  sale (unverified), DreamController custom-painted rows
  ($279.99–$299.99).
- Eval on the new snapshot: 77 models, 62 verified identifiers, 5
  with quotes, 15 total quotes, 0 identifier-matched, 15 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 72 →
  77 / 60 → 62 for the approved expansion).

## 049 — 2026-11-06: Expansion batch 11 — 77 → 82 models (DECISIONS 033)

- Membership check (against the 77-model set, by name, MPN and UPC —
  no matches, all 5 are new lines):
  - Magic Trackpad USB-C White (MXK93AM/A, UPC 195949654305) vs
    apple-magic-mouse-usbc (MXK53AM/A, UPC 195949655883): the
    set's only Apple pointing device is the Magic Mouse; the
    Trackpad is the distinct glass-trackpad line, different MPN
    and UPC — not a duplicate. The Black trackpad (MXKA3AM/A,
    $149) is a different colorway and was not added.
  - WH-CH720N Black (WHCH720N/B, UPC 027242925397) vs
    sony-wh1000xm5-black, sony-wh1000xm6-black,
    sony-wh1000xm4c-black, sony-ult-wear-black (WHULT900N/B, UPC
    027242928688): distinct lightweight mid-range
    noise-cancelling line (WH-CH720N, 2023, Integrated
    Processor V1), different model number and UPC — not a
    duplicate. Blue/White/Pink are different colorways and
    were not added.
  - G915 X LIGHTSPEED full-size Tactile Black (920-012670, UPC
    097855195005) vs logitech-mx-mechanical-tactile-quiet-
    graphite (920-010547), logitech-mx-keys-s-pale-grey
    (920-011559), logitech-mx-keys-mini-black (920-010475),
    logitech-ergo-k860-graphite (920-009166), logitech-wave-
    keys-graphite (920-011898), logitech-pop-keys-cosmos
    (920-011233): no G915 line in the set; distinct Logitech
    G low-profile wireless gaming keyboard, different MPN —
    not a duplicate. The Linear (920-012696), Clicky
    (920-012704), TKL and wired variants are different
    configurations and were not added.
  - Xbox Adaptive Controller White (JMU-00003) vs
    xbox-wireless-controller-black (1914, UPC 196388518159),
    xbox-elite-series-2-black (FST-00001, UPC 889842196344),
    xbox-elite-series-2-core-white (4IK-00001): no
    accessibility controller in the set; the Adaptive
    Controller is the large-button hub for external switches,
    different MPN from every controller in the set — not a
    duplicate. The Adaptive Joystick ($29.99) and Adaptive
    Dual Button ($59.99) are companion accessories, not the
    controller, and were not added.
  - Keychron K8 hot-swappable Red (K8-G1, UPC 617748997921) vs
    keychron-k8-he-special-black (K8H-F1, EAN 4894979028990),
    keychron-k8-ultra-8k (K8U-J1, EAN 4894979057969): distinct
    base K8 line — the original tenkeyless keyboard, not the
    Hall Effect or 8K-polling successor — different SKU and
    barcode — not a duplicate. The K8 Max, K8 Pro and K8 HE
    lines are different models and were not added.
- Apple Magic Trackpad (USB-C), White Multi-Touch Surface
  (MXK93AM/A) — identifiers VERIFIED: UPC 195949654305 (Apple US
  official store page for MXK93AM/A, Part Number UPC or EAN No.:
  195949654305 + Adorama US spec, SKU ACMXK93AMA, MFR MXK93AM/A,
  UPC 195949654305 + eBay US product identifiers, GTIN
  0195949654305, MPN MXK93AMA, agree), MPN MXK93AM/A (Apple +
  Adorama agree). Quotes (3): Apple direct $129.00 (US store
  page JSON-LD, InStock, page-verified 2026-11-06), CDW $129.00
  (feed row, White/Silver, authorized retailer — suspected, no
  identifier in the feed row), Target $129.99 (feed row, White
  Multi-Touch Surface, authorized retailer — suspected).
  Correction vs the 2026-10-31 candidate price: $129 is the White
  price; the Black trackpad (MXKA3AM/A) is $149 at Apple direct,
  Staples and P.C. Richard ($149.99 at Best Buy). Excluded: Black
  rows ($149/$149.99), iStyles skins ($13.59–$15.99, accessories),
  non-US rows (961souq $230, icon.co.cr $174.99/$184.99,
  soytechno $268), bkstr campus-store $129 rows (same price, not
  needed), DataVision White $134 (not needed).
- Sony WH-CH720N, Black (WHCH720N/B) — identifiers VERIFIED: UPC
  027242925397 (B&H Photo US spec page, BH #SOWHCH720NB, UPC
  027242925397 + eBay US product identifiers, MPN WH-CH720N/B,
  UPC 027242925397 + Ubuy, Model WHCH720N/B, UPC 027242925397 +
  Amazon.ca, Model WHCH720N/B, UPC 027242925397, ASIN B0BS1QCFHX,
  agree), MPN WHCH720N/B (Sony US page + B&H + Crutchfield MFR #
  agree). Quotes (3): Sony direct $89.99 (electronics.sony.com
  WHCH720N/B page, JSON-LD $89.99, Save $90.00 off $179.99; free
  shipping, est. delivery Nov 3-4, page-verified 2026-11-06),
  BJ's $179.99 (feed row, authorized retailer — suspected),
  P.C. Richard $179.95 (feed row, WHCH720N-B, authorized
  retailer — suspected). Correction vs the 2026-10-31 candidate
  price: $89.99 is the current Sony direct sale price, not a
  stale figure — the launch MSRP was $149.99 (Sony press release
  2023-02-21) while Sony's own page now lists MSRP $179.99 and
  a $90 saving; retailer street price is $178–$180 (B&H $178.00
  InStock, page crawled 2026-09-12 — dated; OfficeDepot $179.99
  also seen). Excluded: DataVision $130 (condition not asserted,
  BUILD_LOG 012 precedent), BuyDig $129.99 E993 kit SKU (bundle,
  not the bare unit), the +26-month-extended-warranty bundle
  $129.99, Newegg rows (Blue $179.99, WHCH720NL Blue $195.99,
  $160.99/$140.99 seller-ambiguous), GearOne $201.56 (inflated),
  shopcgx $69.99 (below cost, suspicious), pens.com $981.05
  (garbage), Target $183.34 (not needed), iCuracao $179.99
  (non-US), the Blue WHCH720N/L UPC 027242925502 and the EU
  WHCH720NB.CE7 EAN 4548736142428 (different variants).
- Logitech G915 X LIGHTSPEED, Full-size, GL Tactile (Brown),
  Black (920-012670) — identifiers VERIFIED: UPC 097855195005
  (B&H Photo US spec page for 920-012670 + Abt US, Model
  920-012670, UPC 097855195005, Tactile Wireless in Black +
  Amazon US, Model 920-012670, UPC 097855195005, ASIN B0DB1WNZJY
  + Desertcart, Mfr Part 920-012670, UPC 097855195005, agree),
  MPN 920-012670 (Best Buy US Model + Quill + B&H agree).
  Quotes (3): Logitech G direct $259.99 (logitechg.com
  .920-012670 page, JSON-LD InStock, page-verified 2026-11-06;
  Color Black), Best Buy $259.99 (Model 920-012670, SKU
  6595193, Sold by Best Buy, JSON-LD InStock, page-verified
  2026-11-06), B&H $219.99 (sale, was $259.99, In Stock,
  search-index). Correction vs the 2026-10-31 candidate price:
  $129.99 was an Amazon Clicky-switch deal price (Grail Alerts
  2026-11-01; pricehistory.app Clicky 920-012704 at $129.99),
  not the standard US Tactile price. Variant pinning, recorded
  explicitly: logitechg.com defaults to the full-size
  LIGHTSPEED line at $259.99 with per-switch URLs (.920-012670
  Tactile, .920-012696 Linear UPC 097855195166, .920-012704
  Clicky UPC 097855195029); the pinned variant is the Tactile
  (Brown) full-size Black, the line's standard US variant.
  Excluded: Clicky 920-012704 and Linear 920-012696 (both
  $259.99, different switches), TKL Tactile 920-012726
  ($229.99), wired Linear 920-012950 ($199.99; $169.99 at
  Staples), the feed's Best Buy $259.99 Tactile row (White
  variant, SKU 6595195, 920-012685 — not used for the Black
  price), Lenovo brand_direct rows (variant-ambiguous across
  the three switch types), Ayoub $143 (non-US), fnac $173.16
  (non-US marketplace). Quill $259.99 (Model 920-012670) also
  seen as corroboration.
- Microsoft Xbox Adaptive Controller, White (JMU-00003) —
  identifiers PENDING: retail MPN JMU-00003 confirmed (Best Buy
  US current listing, Model JMU-00003, SKU 6455394, Sold by Best
  Buy, $99.99, JSON-LD InStock; Microsoft Store product page
  $99.99, xbox.com JSON-LD InStock), but the UPC is unresolved:
  889842295368 (eBay product identifiers, GTIN 0889842295368,
  MPN JMU-00003) vs 889842439038 (PriceCharting, model 1836;
  also an eBay listing ties this code to JMU-00003) — two codes
  circulate for the same MPN and no US retailer spec page
  states a UPC, so identifiers stay empty per the DualSense
  Edge / DEX / Neo / PULSE Elite precedent. The older Best Buy
  listing JMU-00001 (SKU 6381218) is no longer available in new
  condition and was not used. Quotes (2): Microsoft direct
  $99.99 (microsoft.com / xbox.com JSON-LD; stock not confirmed
  in the microsoft.com page text — price-only), Best Buy $99.99
  (Model JMU-00003, SKU 6455394, JSON-LD InStock). Correction
  vs the 2026-10-31 candidate price: $99.99 is confirmed current
  at both Microsoft Store and Best Buy. Excluded: CDW $128.99
  and BuyDig $124.99 (above list), FlexShopper $123.99
  (marketplace, DECISIONS 021), the Adaptive Joystick ($29.99)
  and Adaptive Dual Button ($59.99, different accessories).
- Keychron K8, White Backlight, Keychron Super Switch
  (Hot-Swappable), Red (K8-G1) — identifiers VERIFIED: UPC
  617748997921 (Keychron official store public product JSON,
  product id 4669741170777, variant 32018252791897, SKU K8-G1,
  barcode 617748997921, $69.99 + Desertcart spec table, Mfr Part
  Number K8 G1, UPC 617748997921, ASIN B0875W65Z2, agree), SKU
  K8-G1 (Keychron JSON + Desertcart agree). Quotes (1): Keychron
  direct $69.99 (keychron.com K8 page, variant K8-G1,
  price-only: K8-G1 shows out of stock in the 2026-11-06 JSON
  read but was Available in the search-index crawl 2 days
  earlier, and the Blue/Brown hot-swappable siblings K8-G2/K8-G3
  are in stock — inventory churn, not discontinuation). Variant
  pinning: the base K8 line has 36 variants (White/RGB
  backlight, plastic/aluminum frame, Gateron G Pro / Keychron
  Super / Gateron Optical / Keychron Optical, Red/Blue/Brown);
  the pinned variant mirrors the K8 Pro precedent
  (hot-swappable, White Backlight, Red). The page-default K8-A1
  (White Backlight, Gateron G Pro Mechanical, Red, $59.99,
  barcode 4897115556074) is the soldered version, not
  hot-swappable, and is also out of stock in this read, so it
  was not pinned; the RGB hot-swappable Red K8-H1 ($79.99, in
  stock, barcode 617748997952) and the aluminum-frame variants
  ($79.99–$89.99) are different configurations. Correction vs
  the 2026-10-31 candidate price: the base K8 starts at $59.99
  (K8-A1) and the hot-swappable Red is $69.99. The old-K8
  barcode 753610396260 does not appear in the current JSON and
  was not used; 617748997846 is K8-A2 (Blue, Gateron G Pro), a
  different variant. Excluded: Newegg K8 rows ($127.99 Version
  2 QMK, $126.55 White Backlight — third-party/unclear variant,
  DECISIONS 021), Newegg K8 HE $221.48 and K8 Pro $217.91
  (different models), Woot $39.99 (deal/clearance, variant
  ambiguous, 90-day warranty). Like the K8 HE, the base K8 is
  sold through Keychron's own store only, so it holds a single
  quote.
- Eval on the new snapshot: 82 models, 66 verified identifiers, 5
  with quotes, 12 total quotes, 0 identifier-matched, 12 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 77 →
  82 / 62 → 66 for the continuous expansion).

## 050 — 2026-11-06: Expansion batch 12 — 82 → 87 models (DECISIONS 034)

- Membership check (against the 82-model set, by name, MPN and UPC —
  run programmatically against price_agent/catalog.py, no matches,
  all 5 are new lines):
  - Magic Keyboard Touch ID + Numeric Keypad White (MJM64LL/A, UPC
    195951258324) vs apple-magic-mouse-usbc (MXK53AM/A, UPC
    195949655883) and apple-magic-trackpad-usbc (MXK93AM/A, UPC
    195949654305): the set has no keyboard from Apple at all; the
    Keyboard is the distinct typing line, different MPN and UPC —
    not a duplicate. The Black Keys MJM74LL/A ($199) is a different
    colorway and was not added; the older MXK73LL/A is a superseded
    part number for the same White variant, not a separate model.
  - WF-C710N Black (WFC710N/B, UPC 027242931770) vs
    sony-wf1000xm5-black (UPC 027242923232) and sony-wf1000xm6-black
    (UPC 027242933460): the C710N is Sony's everyday mid-range
    noise-cancelling earbud line, different MPN and UPC — not a
    duplicate. White (UPC 027242931794), Glass Blue (027242931817)
    and Pink are different colorways and were not added.
  - LinkBuds Open Black (WFL910/B, UPC 027242928695) vs
    sony-linkbuds-fit-black (WFLS910N/B, UPC 027242929289): the Open
    is the distinct open-ring open-ear line, different MPN and UPC
    — not a duplicate. The LinkBuds Clip (WFLC900, 2026 clip-on
    line) is a different model and was not added. White (UPC
    027242928701) is a different colorway and was not added.
  - PRO X TKL LIGHTSPEED Tactile Black (920-012127, UPC
    097855188984) vs logitech-g915-x-lightspeed-tactile-black
    (920-012670, UPC 097855195005), logitech-g-pro-x-superlight-2-
    black (910-006628) and -dex-black: the PRO X TKL is Logitech
    G's standard tenkeyless wireless gaming keyboard, different MPN
    and UPC from the low-profile G915 X and the Superlight mice —
    not a duplicate. White 920-012143 and Magenta 920-012154 are
    different colorways, Linear Black 920-012122 a different switch,
    the PRO X TKL RAPID (920-013131) a different wired Hall-Effect
    model, the PRO X 60 a different 60% model — none added.
  - Keychron Q1 Knob Navy Blue Red (Q1-O1Z, EAN 4895248817345) vs
    keychron-k8-hot-swappable-red (K8-G1, UPC 617748997921),
    keychron-k8-he-special-black (K8H-F1) and keychron-k8-ultra-8k
    (K8U-J1): the Q1 is the original 75% full-aluminum Q-series
    line, different SKU and barcode from every K8 line — not a
    duplicate. The Q1 Pro / Max / HE / Ultra 8K are different models
    and were not added.
- Apple Magic Keyboard with Touch ID and Numeric Keypad, US English,
  White Keys (MJM64LL/A) — identifiers PENDING: MPN MJM64LL/A
  confirmed (Apple US store page + Best Buy US Model MJM64LL/A, SKU
  6556937 agree), but UPC 195951258324 is stated on the Apple US
  store page only — no second source surfaced (Adorama lists the
  older MXK73LL/A, Best Buy shows no UPC), so identifiers stay empty
  per the Adaptive Controller / DualSense precedent. Quotes (3):
  Apple direct $179.00 (JSON-LD InStock, page-verified), Best Buy
  $179.99 (Model MJM64LL/A, SKU 6556937, Sold by Best Buy), NFM
  $180.00 (feed row — suspected). Correction vs the 2026-10-31
  candidate range $99-$199: $99 is the plain Magic Keyboard and
  $129 the Numeric-Keypad-only Lightning model — different models;
  the pinned Touch ID + Numeric Keypad USB-C White is $179. The
  2026 MJM64LL/A supersedes MXK73LL/A (Adorama $179.00, on backorder
  to 01/2027). Excluded: Black Keys MJM74LL/A $199 (different
  colorway), plain Magic Keyboard $99 and iPad Magic Keyboards
  $269/$319 (different models), Sweetwater $199 Black Keys (different
  colorway).
- Sony WF-C710N, Black (WFC710N/B) — identifiers VERIFIED: UPC
  027242931770 (Amazon US product info, Model WFC710N/B, UPC
  027242931770, ASIN B0DWHPBK42 + Snapklik, Model WFC710N/B, UPC
  027242931770 + Beach Camera Meta Catalog feed row, brand field
  027242931770, agree), MPN WFC710N/B (Sony + Best Buy agree).
  Quotes (5): Best Buy $98.00 (Model WFC710N/B, SKU 6620461, Sold by
  Best Buy, JSON-LD InStock, page-verified), Dell $129.99 (feed row,
  Black), Beach Camera $98.00, Crutchfield $98.00, Abt $98.00 (feed
  rows, Black). Correction vs the 2026-10-31 candidate price: $129.99
  is the list price (Sony US store); the current street/sale price
  is $98. Sony direct Black price was not freshly confirmed (the
  Sony Black page crawl is stale at the $119.99 launch price; the
  White page shows a $99.99 sale) and is not quoted. Excluded:
  Target $78.99 Pink, Best Buy White $128 / Glass Blue $129.99
  (different colorways), bundle rows, iCuracao / Ayoub / TechStop
  (non-US), Snapklik $124.98/$129.98 (aggregator, seller unclear),
  Macy's $98.00 (shipped/sold by Focus Camera via Macy's storefront).
- Sony LinkBuds Open, Black (WFL910/B) — identifiers VERIFIED: UPC
  027242928695 (Amazon US product info, Model WFL910B.UC, UPC
  027242928695, ASIN B0DGVH7FJV + Simcoe Audio Video, authorized
  Sony dealer, Barcode 027242928695, Black + Ubuy, UPC
  027242928695, Model WFL910B.UC, agree), MPN WFL910/B (Sony + Best
  Buy + Crutchfield agree). Note: an early guess of 027242928694 for
  the Black UPC was wrong — the verified code ends 8695; the guess
  was never recorded. Quotes (4): Sony direct $229.99 (JSON-LD,
  'Only 3 left', page-verified), Dell $229.99 (feed row, Black),
  Best Buy $228.00 (feed row, Black), BuyDig $228.00 (Part #
  WFL910/B, In Stock, page-verified). Correction vs the 2026-10-31
  candidate price: $229.99 is confirmed current at Sony direct and
  Dell. Excluded: bkstr $199.99 (below-list edu-store price, variant
  unconfirmed), FlexShopper $199.99 (marketplace), Macy's $228
  bundle, Beach Camera $239.99 (above list, warranty bundle),
  andreselectronicexperts $29,999 (garbage), LinkBuds Clip rows
  (different model), White rows (different colorway), StackSocial
  open-box $89.99 (not new).
- Logitech PRO X TKL LIGHTSPEED, GX Brown Tactile, Black
  (920-012127) — identifiers PENDING: MPN 920-012127 confirmed
  (Best Buy US Model 920-012127, SKU 10111534 + BuyDig Part #
  920-012127 + manuals.plus spec table + Amazon US ASIN B0BQBSH6NQ
  agree), but UPC 097855188984 appears in eBay product identifiers
  only — no second source surfaced, so identifiers stay empty per
  the Adaptive Controller / DualSense precedent. Quotes (3): Lenovo
  US $219.99 (Black, page-verified 'Available Soon' — price-only,
  stock not confirmed), Focus Camera $219.99 (920-012127, feed row),
  CDW $219.99 (feed row). Correction vs the 2026-10-31 candidate
  price: $219.99 is confirmed as the current list (launch SRP was
  $199); the Logitech G direct US price was not confirmed in page
  text. Excluded: Newegg $299.99 (above list), Compsource Black
  920-012118 $257.17 (above list, OutOfStock, different/older Black
  listing), Woot Magenta open-box $109.99 (deal/clearance, different
  colorway), Target $202.99 (sold by antonline — marketplace),
  Rakuten Magenta $219.99 and Best Buy White $151.99 / Magenta
  $189.99 sale rows (different colorways), shopabunda Linear $164.99
  (different switch, fulfilled by Amazon), PRO X TKL RAPID and PRO
  X 60 rows (different models).
- Keychron Q1 Version 2, Fully Assembled Knob, Navy Blue - B,
  Gateron G Pro Red (Q1-O1Z) — identifiers PENDING: SKU Q1-O1Z and
  EAN 4895248817345 come from the Keychron official store public
  product JSON only (product id 7043863576665, variant 39974600015961,
  available:true, $89.99, compare $189.99) — no second source
  surfaced, so identifiers stay empty per the Adaptive Controller /
  DualSense precedent. Quotes (1): Keychron direct $89.99 (sale, was
  $189.99, JSON available:true, page-verified 2026-11-06). Variant
  pinning: the page-default in-stock variant — Fully Assembled Knob
  / Navy Blue - B / Gateron G Pro Red; the Carbon Black knob Red
  Q1-M1Z (EAN 4895248817284) and all Carbon Black / Silver Grey knob
  variants are out of stock in this read, while Navy Blue - B
  Red/Blue/Brown and the Barebone Knob Carbon Black / Navy Blue are
  in stock. Correction vs the 2026-10-31 candidate range
  $229.99-$254.99: that was the Q-line range (the Q1 Max is $229.99),
  not the base Q1 — the base Q1 V2 fully assembled knob lists
  $189.99 and is currently $89.99 on sale. Excluded: Woot $79.99
  (deal/clearance, Blue switch — different switch), Q1 Pro/Max/HE/
  Ultra 8K rows (different models), Q1 plates and keycap sets
  (accessories), Q1 barebone rows ($59.99-$85.99, different
  configurations). Like the K8, the base Q1 is sold through
  Keychron's own store only, so it holds a single quote.
- Eval on the new snapshot: 87 models, 68 verified identifiers, 5
  with quotes, 16 total quotes, 0 identifier-matched, 16 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 82 →
  87 / 66 → 68 for the continuous expansion).

## 051 — 2026-11-06: Expansion batch 13 — 87 → 92 models (DECISIONS 035)

- Membership check (against the 87-model set, by name, MPN and UPC —
  run programmatically against price_agent/catalog.py, no matches,
  all 5 are new lines):
  - MacBook Pro 14 PROLED XDR (MJ2K4LL/A, UPC 195951196749) vs
    apple-macbook-pro-14-m6 (MHWT4LL/A, UPC pending): the set's M6
    is the separate entry-level M6 line ($1,999, 16GB/1TB); the
    PROLED XDR is the distinct touchscreen tandem-OLED line with
    M5 Pro silicon, different MPN — not a duplicate. The Liquid
    Retina XDR M5 Pro 24GB/1TB (MGDR4LL/A, $2,499) is a different
    display line and was not added; the 16-inch, M5 Max, 48GB/1TB
    MMF64LL/A and Nano-texture configurations are different
    configurations and were not added.
  - WF-C510 Black (WFC510/B, UPC 027242930339) vs
    sony-wf-c710n-black (WFC710N/B, UPC 027242931770) and
    sony-wf1000xm5-black / sony-wf1000xm6-black: the C510 is Sony's
    compact everyday budget earbud line (2024, no noise
    cancelling), different MPN and UPC — not a duplicate. White
    (UPC 027242930346), Blue and Yellow are different colorways
    and were not added.
  - INZONE H5 Black (WHG500/B, UPC 027242927919) vs
    sony-pulse-elite-midnight-black and sony-pulse-explore-midnight-
    black: the set has no INZONE model at all; the H5 (WH-G500,
    2023) is Sony's mid-range wireless gaming headset, different
    MPN and UPC from the PULSE headsets — not a duplicate. White
    (UPC 027242927896) is a different colorway and was not added;
    the INZONE Buds (WF-G700N) and INZONE H9 are different models
    and were not added.
  - PRO X2 SUPERSTRIKE Lunar Eclipse (910-007700, UPC
    097855211309) vs logitech-g-pro-x-superlight-2-black
    (910-006628, UPC 097855177797), logitech-g-pro-x-superlight-2-
    dex-black and logitech-g915-x-lightspeed-tactile-black
    (920-012670): the Superstrike is Logitech G's haptic-trigger
    (HITS) PRO mouse line, different MPN and UPC from the
    Superlight mice and the G915 X keyboard — not a duplicate. The
    newer PRO X3 SUPERSTRIKE (910-007876, $199.99) is a different
    model and was not added; the EU/Asia 910-007777 / 910-007778
    are different regional part numbers and were not added.
  - Keychron B40 Deep Black (B40-K9, no UPC/EAN) vs
    keychron-k8-hot-swappable-red (K8-G1, UPC 617748997921),
    keychron-k8-he-special-black (K8H-F1), keychron-k8-ultra-8k
    (K8U-J1) and keychron-q1-knob-navy-blue-red (Q1-O1Z): the B40
    is Keychron's budget 75% Alice scissor-switch line, different
    SKU from every K8/Q1 line — not a duplicate. The B39 (96%
    Alice, $54.99, B39-K9) is the larger sibling, a different
    model, and was not added.
- Apple MacBook Pro 14-inch with PROLED XDR Display, M5 Pro
  15-core/16-core, 24GB/1TB, Space Black, Standard display
  (MJ2K4LL/A) — identifiers PENDING: MPN MJ2K4LL/A confirmed by
  Best Buy US only (Model MJ2K4LL/A, SKU 6565892; the AU/NZ
  MJ2K4X/A is the same configuration in a different region suffix),
  and UPC 195951196749 is stated in the Adorama spec table only —
  no second source surfaced for either, so identifiers stay empty
  per the Adaptive Controller / DualSense precedent. Quotes (2):
  Apple direct $2,899.00 (US store buy page, "Available starting
  11.6", page-verified — price per the Apple announcement and Best
  Buy, not shown in the page text), Best Buy $2,899.00 (Model
  MJ2K4LL/A, SKU 6565892, Sold by Best Buy, JSON-LD InStock,
  page-verified; free $100 e-gift card promo). Correction vs the
  2026-10-31 candidate note "from $2,899 (pre-order 11.6)":
  confirmed current, on sale from 2026-11-06, and the base 14-inch
  runs M5 Pro — not M6. Excluded: NFM $3,699 48GB/1TB and $3,294
  Silver 2TB (different configurations), all Meta Catalog rows for
  other PROLED configs (16-inch, M5 Max, Nano-texture), the
  Liquid Retina M5 Pro rows (MDE34LL/A / MGDR4LL/A, $2,199-$2,499
  — a different display line), dbrand skins (accessories).
- Sony WF-C510, Black (WFC510/B) — identifiers PENDING: MPN
  WFC510/B confirmed (Best Buy US Model WFC510/B, SKU 6594425 +
  B&H + Sony AU Model WFC510B agree), but UPC 027242930339 is
  stated on the B&H spec page only — no second non-Amazon US
  source surfaced, so identifiers stay empty per the Adaptive
  Controller / DualSense / PULSE Elite precedent. Quotes (6):
  Best Buy $59.99 (Model WFC510/B, SKU 6594425, JSON-LD InStock,
  page-verified), B&H Photo $58.00 (In Stock, was $68.00,
  page-verified), Abt $58.00 (feed row; manufacturer rebate ends
  11/08/2026, comp. value $68), Electronic Express $58.00 and
  Focus Camera $58.00 (feed rows, Black), Fred Meyer $69.99
  (JSON-LD InStock, page-verified — the list price). Correction vs
  the 2026-10-31 candidate price $69.99: that is the list price —
  the current street price is $58. Sony direct Black price was not
  freshly confirmed (no current US Sony store page surfaced) and is
  not quoted. Excluded: ShopMyExchange $49.99 (military exchange,
  restricted eligibility), Newegg $58 rows (seller unclear —
  marketplace risk), Sweetwater $48.00 (backordered + $20-off
  promo), Macy's $68 Yellow and shop.simon $58 Yellow (different
  colorway + marketplace), Ayoub $52 / iCuracao $69.99 (non-US),
  White/Blue/Yellow rows (different colorways).
- Sony INZONE H5, Black (WHG500/B) — identifiers PENDING: MPN
  WHG500/B confirmed (Best Buy US Model WHG500/B, SKU 6562125 +
  Crutchfield MFR # WHG500/B + Abt agree), but UPC 027242927919
  appears in the Sony spec sheet via manuals.plus only — no second
  non-Amazon US source surfaced, so identifiers stay empty per the
  Adaptive Controller / DualSense / PULSE Elite precedent. Quotes
  (3): Focus Camera $128.00 (Black, $128 vs $178, page-verified —
  the feed row for the same URL was $178, so the price has dropped
  since the feed was cut), Datavision $128.00 (feed row, Black),
  Abt $128.00 (page-verified — price-only: "Notify me when this
  item is available", PreOrder; rebate ends 11/22/2026, comp.
  value $178). Correction vs the 2026-10-31 candidate price
  ~$249.99: that matches no current US price — the current street
  price is $128 (comp. value $178); Sony direct lists the White at
  $159.99 sale / $179.99 original (stale category crawl; the Black
  direct price was not confirmed) and is not quoted. Excluded:
  Focus Camera White $128 and Sweetwater White $178 (different
  colorway), INZONE Buds rows ($159.99-$239.99, WF-G700N) and
  INZONE H9 rows (different models), Crutchfield (no price in the
  76-day-old crawl), Best Buy (price not confirmed in page text).
- Logitech PRO X2 SUPERSTRIKE LIGHTSPEED, Lunar Eclipse
  (910-007700) — identifiers PENDING: MPN 910-007700 confirmed
  (B&H + Abt + Electronic Express agree), but UPC 097855211309 is
  stated on the B&H spec page only — no second non-Amazon US
  source surfaced, so identifiers stay empty per the Adaptive
  Controller / DualSense / PULSE Elite precedent. Quotes (5):
  B&H Photo $179.99 (In Stock, page-verified), Abt $179.99
  (Lunar Eclipse, search-index read), Target $179.99, Lenovo
  $179.99 and Electronic Express $179.99 (feed rows, Lunar
  Eclipse). Correction vs the 2026-10-31 candidate note: the
  candidate called this a gaming keyboard — it is a MOUSE (HITS
  haptic triggers, HERO 2, 8 kHz, 61 g, white casing / black
  buttons, the only US colorway). The Logitech G direct US price
  was not confirmed in page text (Notebookcheck reports $179.99
  at the Logitech online store). Excluded: Best Buy $199.99 PRO
  X3 SUPERSTRIKE (910-007876, newer successor, different model),
  Etsy $15 (marketplace), Lethal.gg mouse skates/grips
  (accessories for the Superlight, not the mouse), Newegg $179.99
  (seller unclear — marketplace risk).
- Keychron B40, 75% Alice, Deep Black (B40-K9) — identifiers
  PENDING: SKU B40-K9 comes from the Keychron official store page
  only and no UPC/EAN for the B40 surfaced anywhere, so
  identifiers stay empty per the Adaptive Controller / DualSense
  precedent. Quotes (1): Keychron direct $49.99 (Deep Black
  variant Available, page-verified 2026-11-06). Variant pinning:
  Deep Black is the only colorway sold. Correction vs the
  2026-10-31 candidate price: $49.99 is confirmed current at
  Keychron direct. Excluded: B39 $54.99 (larger 96% sibling,
  different model), B1/B2/B3/B4 Pro rows (different lines), Q/V/K
  rows in the same feed (different models). Like the K8 and Q1,
  the B40 is sold through Keychron's own store only, so it holds a
  single quote.
- Eval on the new snapshot: 92 models, 68 verified identifiers, 5
  with quotes, 17 total quotes, 0 identifier-matched, 17 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 87 →
  92 / verified stays 68 for the continuous expansion; the pending
  set gains the 5 new keys).

## 052 — 2026-11-06: Expansion batch 14 — 92 → 96 models (DECISIONS 036)

- Membership check (against the 92-model HEAD set, by name, MPN and
  UPC — run programmatically against git HEAD price_agent/catalog.py
  before adding anything; no catalog keys matched, all 5 are new
  lines):
  - Apple Pro Display XDR (MWPE2LL/A standard glass / MWPF2LL/A
    nano-texture, $4,999 / $5,999) vs
    apple-studio-display-2026-standard-tilt (MFEX4LL/A, UPC
    195950529173): no match on any field — but NOT ADDED (see below).
    The set's Studio Display 2026 is the separate non-XDR line
    ($1,599, A19, Thunderbolt 5); the Studio Display XDR (from
    $3,299) is a third, distinct line and was not substituted in.
  - Sony MDR-7506 (MDR7506) vs every Sony headphone in the set
    (WH-1000XM5/XM6, WH-1000XM4C, WH-CH720N, ULT WEAR, INZONE H5,
    PULSE Elite/Explore): the set has no MDR model at all; the
    MDR-7506 is Sony's pro studio monitor line, different model
    from every WH/INZONE/PULSE line — not a duplicate. The MDR-V6
    (discontinued 2020) is a different model and was not added.
  - Sony PlayStation Pulse Wireless Headset, White (2026, $99.99,
    pre-order) vs sony-pulse-elite-midnight-black (retail MPN
    1000044173, CFI-ZWH2) and sony-pulse-explore-midnight-black
    (1000044170, CFI-ZWE1): the new Pulse is the base
    planar-magnetic headset line below the Elite, different model
    from both — not a duplicate. The PULSE 3D (CFI-ZWH1, 2020,
    $99.99) is a different, older model and was not added; the
    Pulse Edge (ANC, early 2027, no price yet) is a different model
    and was not added.
  - Sony LinkBuds Clip Black (WFLC900/B, UPC 027242934054) vs
    sony-linkbuds-fit-black (WFLS910N/B, UPC 027242929289) and
    sony-linkbuds-open-black (WFL910/B, UPC 027242928695): the Clip
    (WF-LC900, 2026 clip-on open-ear) is a distinct line, different
    MPN and UPC — not a duplicate. The only HEAD mention of the
    Clip is a notes reference in the Open entry ("a different model
    and was not added") — no catalog key. Greige (UPC
    027242934177), Green and Lavender are different colorways and
    were not added.
  - Nintendo 64 Controller, Gray (HAC-043, Nintendo SKU 128577,
    UPC 00045496894948) vs nintendo-joy-con-2-pair-light-blue-
    light-red, nintendo-joy-con-pair-neon-red-neon-blue and
    nintendo-switch-pro-controller (HACAFSSKA, UPC 045496590161):
    the N64 controller is the distinct retro NSO controller line,
    different model — not a duplicate. Third-party N64-style pads
    (Retro Fighters Brawler64, 8BitDo 64, Retro-Bit Tribute) are
    different models and were not added.
- Apple Pro Display XDR — NOT ADDED: discontinued March 3, 2026
  (EveryMac: "Discontinued Date: March 3, 2026"; AppleInsider: "A
  March 2026 revision introduced the Studio Display XDR, which
  replaced the Pro Display XDR in the lineup"; photoworkout: "The
  old Pro Display XDR ($4,999) is officially discontinued") and
  Apple no longer sells it — apple.com/shop/buy-mac/pro-display-xdr
  now serves the "Buy Studio Display XDR" page. The Meta Catalog
  feed for the query returns Studio Display XDR rows (Apple direct
  MFEP4LL/A nano-texture tilt-height $3,599, MFEQ4LL/A nano VESA
  $3,199; Sweetwater standard-glass tilt-height $3,299; Sam's Club
  $3,299) plus one $4,999 row from mtsproservices.com, an
  unverifiable merchant — not a first-party/retailer-direct quote.
  The $3,299 candidate figure is the Studio Display XDR launch
  price, not a Pro Display XDR configuration. The Studio Display
  XDR (27-inch 5K mini-LED, 120Hz, from $3,299) is a candidate for
  a future batch, not substituted here. No catalog entry, no
  snapshot model.
- Sony MDR-7506, Black (MDR7506) — identifiers PENDING: MPN
  MDR7506 confirmed (Sony US + Abt + Sweetwater agree), but no UPC
  for the MDR-7506 surfaced on any US manufacturer or retailer spec
  page checked (Sony direct, Abt, Sweetwater, B&H), so identifiers
  stay empty per the Adaptive Controller / DualSense / PULSE Elite
  precedent. Quotes (8): Sony direct $114.99 (MSRP, JSON-LD price;
  page crawled 2026-10-17, stock not stated in the page text), Abt
  $113.00 (JSON-LD InStock, page-verified), Sweetwater $113.00
  (Open Graph instock, page-verified), Full Compass $114.99,
  Samy's $114.99, Vintage King $114.99 and Focus Camera $113.00
  (feed rows — suspected, no identifier in the feed rows),
  MusicArts $89.99 (feed row — suspected; the low outlier vs
  $113–$114.99 elsewhere, not page-verified). Correction vs the
  2026-10-31 candidate price $114.99: confirmed current at Sony
  direct; the street price is $113. Excluded: Best Buy $119.99
  (bundle with a desktop headphone stand), Newegg $160.99
  (open-box "Level 2") and $163.99 (International Model, no US
  warranty), Sweetwater $162.99 (bundle with bag), B&H $157.94
  (bundle with earpads and case), Target $114.99 "w/ Nylon Braided
  Cable" row (ambiguous listing phrasing, not used).
- Sony PlayStation Pulse Wireless Headset, White — identifiers
  PENDING: no hardware model number (CFI-...), retail MPN or UPC
  for the new Pulse has been published on any official or retailer
  page yet, so identifiers stay empty per the Adaptive Controller /
  DualSense / PULSE Elite precedent; re-check after the Nov 19
  launch. Quotes (1): PlayStation Direct $99.99 (PRE-ORDER —
  launches 2026-11-19; $99.99 recommended retail price per the
  official PlayStation Blog Oct 21 update; pre-orders via
  direct.playstation.com from Oct 29, 7am PT in the US; no Direct
  product-page URL surfaced, so the announcement URL is the quote
  URL). Best Buy, Walmart and Target pre-order listings at $99.99
  are confirmed by IGN / The Shortcut, but no verbatim Best Buy
  product URL surfaced, so no second quote is recorded — add one
  once a URL surfaces. Correction vs the 2026-10-31 candidate note
  "$99 (pre-order)": the figure is the NEW PlayStation Pulse
  headset (2026, planar magnetic drivers, PlayStation Link +
  Bluetooth, up to 30 hours, White and Midnight Black), NOT the
  PULSE 3D (CFI-ZWH1, 2020, $99.99). White is pinned as the
  first-listed launch colorway in Sony's announcement; Midnight
  Black is the other launch colorway. Excluded: all PULSE 3D rows
  ($99.99–$149.99, CFI-ZWH1), all PULSE Elite rows ($149.99) and
  all PULSE Explore rows ($159.99–$199.99) in the same feed
  (different models), the Pulse Edge (early 2027, no price yet),
  headset cases and accessories.
- Sony LinkBuds Clip, Black (WF-LC900/B) — identifiers PENDING:
  MPN WFLC900/B confirmed (Best Buy US Model WFLC900/B, SKU
  12317215 + Abt Model WFLC900B + BuyDig Part # WFLC900/B + Sony
  AU Model WFLC900B agree; hardware model WF-LC900 / YY2999 per
  the Sony reference guide), but UPC 027242934054 is stated on the
  BuyDig spec table only — no second non-Amazon US source surfaced,
  so identifiers stay empty per the Adaptive Controller / DualSense
  / PULSE Elite precedent. The Greige UPC 027242934177 (BuyDig) is
  a different colorway and was not copied; the AU EAN 4548736173699
  (Sony AU) is a different regional code and was not copied.
  Quotes (5): Best Buy $198.00 (Model WFLC900/B, SKU 12317215,
  JSON-LD InStock, page-verified; comp. value $228.00), Sweetwater
  $198.00 (feed row — suspected, $198 sale vs $228 list), BuyDig
  $198.00 (Part # WFLC900/B, In Stock, page-verified; list
  $229.99), Abt $198.00 (Model WFLC900B, comp. value $228,
  search-index read of the Greige page which lists the Black at
  $198; manufacturer rebate ends 11/08/2026), Sony direct SRP
  $229.99 (Greige page, electronics.sony.com — stale crawl, 270
  days; same SRP across colors per the Jan 2026 announcement).
  Correction vs the 2026-10-31 candidate price $229.99: that is
  the launch SRP — the current US street price is $198. Excluded:
  Datavision / Focus Camera bundle rows (with care program / case
  bundle), ListenUp Greige $198 and Best Buy Greige / Lavender /
  Green rows (different colorways), Best Buy Lavender $129.99 (a
  different colorway on a holiday deal — not the Black price),
  StaplesPromo $975 (3-pack bundle).
- Nintendo 64 Controller, Gray (HAC-043; Nintendo SKU 128577) —
  identifiers PENDING: hardware model HAC-043 confirmed (Nintendo
  Support US: "Nintendo 64 Controller (model No. HAC-043)") and
  Nintendo SKU 128577 confirmed (Nintendo US store page), but UPC
  00045496894948 is stated on the Nintendo US store page only — no
  second US source surfaced, so identifiers stay empty per the
  Adaptive Controller / DualSense / PULSE Elite precedent. Quotes
  (1): Nintendo direct $54.99 (JSON-LD InStock, page-verified
  2026-11-06; the only seller — Nintendo Store exclusive; a paid
  Nintendo Switch Online membership is required to purchase, limit
  four per Nintendo Account, ships to the US and Canada only).
  Correction vs the 2026-10-31 candidate price $49.99: that was
  the 2021 launch price — the current Nintendo direct price is
  $54.99. Excluded: all third-party N64-style pads in the feed
  (Retro Fighters Brawler64 $44.99–$69.99, 8BitDo 64 $37.99–$39.99,
  Retro-Bit Tribute $44.99, Hyperkin Admiral $45.99, Old Skool
  $19.99 — different models), Rock Candy / REMATCH controllers
  (different models), Displate / Intec accessories.
- Eval on the new snapshot: 96 models, 68 verified identifiers, 4
  with quotes, 15 total quotes, 0 identifier-matched, 15 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 92 →
  96 / verified stays 68 for the continuous expansion; the pending
  set gains the 4 new keys).

## 053 — 2026-11-06: Expansion batch 15 — 96 → 100 models (DECISIONS 037)

- Membership check (against the 96-model HEAD set, by name, MPN and
  UPC — run programmatically against git HEAD price_agent/catalog.py
  before adding anything; no catalog keys matched, 4 of 5 are new
  lines, 1 not added):
  - Apple Studio Display XDR, Standard glass, Tilt- and
    height-adjustable stand (MFEL4LL/A, $3,299) vs
    apple-studio-display-2026-standard-tilt (MFEX4LL/A, UPC
    195950529173): no match on any field — the 2026 Studio Display
    is the separate non-XDR line ($1,599, 60Hz, A19); the XDR
    (27-inch 5K mini-LED, 120Hz, 2000 nits peak HDR, Thunderbolt 5,
    released March 11, 2026) is a distinct line. The discontinued
    Pro Display XDR (32-inch 6K, $4,999, discontinued March 3,
    2026) is a different model and was not added.
  - Sony MDR-M1 (MDRM1, $269.99 candidate) vs sony-mdr-7506
    (MDR7506) and every other Sony headphone in the set
    (WH-1000XM5/XM6, WH-1000XM4C, WH-CH720N, ULT WEAR, INZONE H5,
    PULSE Elite/Explore, LinkBuds lines): the M1 (2024, 40mm
    closed-back, 50 ohm, 216 g, 5Hz–80kHz) is Sony's modern pro
    reference closed monitor line, different model from the 1991
    MDR-7506 and from every WH/INZONE/PULSE line — not a
    duplicate. The MDR-M1ST ($389.99, Japan-domestic) is a
    different model and was not added.
  - Sony MDR-MV1 (MDRMV1, $339.99 candidate) vs sony-mdr-7506 and
    sony-mdr-m1 (added in this same batch): the MV1 (2023, 40mm
    open-back, 24 ohm, 223 g, 5Hz–80kHz) is the open-back
    reference monitor sibling of the M1, different model from
    both — not a duplicate.
  - Sony INZONE H7 (WH-G700, ~$349.99 candidate) vs
    sony-inzone-h5-black (WHG500/B): the H7 is the distinct
    mid-range wireless INZONE line (2022, 40-hour battery, no ANC)
    above the H5 — no match — but NOT ADDED (see below).
  - Keychron B39 (B39-K9, $54.99 candidate) vs
    keychron-b40-deep-black (B40-K9, 75% Alice, $49.99) and the
    set's K8 lines (K8-G1, K8 HE, K8 Ultra 8K) and Q1: the B39
    (96% Alice with dedicated numpad) is the larger sibling of
    the B40, a different model — not a duplicate.
- Apple Studio Display XDR, Standard glass, Tilt- and
  height-adjustable stand (MFEL4LL/A) — identifiers PENDING: MPN
  MFEL4LL/A confirmed (Apple US buy page + Best Buy US Model
  MFEL4LL/A, SKU 6505397 + Abt Model MFEL4LL/A agree), but no UPC
  for MFEL4LL/A surfaced on any US retailer spec page checked —
  the B&H UPC 195950527650 belongs to the VESA config (MFEN4LL/A;
  the B&H MFEN page and the VESA + AppleCare+ kit page both list
  it), so it was not copied; the UK GTIN 195950527858 is the
  MFEP4B/A (different region) and was not copied. Quotes (5):
  Apple direct $3,299.00 (US buy page JSON-LD, search-index read;
  stock not stated); Best Buy $3,299.99 (Model MFEL4LL/A, SKU
  6505397, JSON-LD InStock, page-verified, sold by Best Buy); Abt
  $3,299.00 (Model MFEL4LL/A, JSON-LD InStock, page-verified, est.
  delivery Nov 10); Sam's Club $3,299.00 and Sweetwater $3,299.00
  (feed rows — suspected, no identifier in the feed rows).
  Correction vs the 2026-10-31 candidate price $3,299: confirmed
  current — it is the standard-glass tilt-and-height config;
  $2,899 is the standard-glass VESA config (MFEN4LL/A) and
  $3,599 / $3,199 are the nano-texture tilt-height / VESA configs.
  Excluded: refurbished Apple $2,799 (refurbished, not new); NFM
  rows (bundles with 3-year AppleCare+); Melrose Mac $2,899 and
  SVA Campus Store $3,199 (VESA-config prices on tilt-height
  rows); nano-texture rows ($3,499–$3,599); non-US rows (Artifact
  Argentina $5,700, 961souq $3,000); MacExperience $6,998 (Pro
  Display XDR, different model).
- Sony MDR-M1, Black (MDRM1) — identifiers PENDING: MPN MDRM1
  confirmed (Sony US + B&H + Sweetwater agree), but UPC
  027242930612 is stated on the B&H US spec page only — the only
  other source stating it is manuals.plus, which mirrors the
  Amazon ASIN listing, and Amazon is not used for identifier
  corroboration, so identifiers stay empty per the Adaptive
  Controller / DualSense / PULSE Elite precedent; re-check next
  refresh. Quotes (6): Sony direct $249.99 (launch MSRP, page
  crawled 2024-10-22 — stale, stock not stated); B&H $268.00
  (JSON-LD InStock, page-verified); Sweetwater $268.00 (Open Graph
  instock, page-verified); Guitar Center $268.00, Vintage King
  $269.99 and Focus Camera $268.00 (feed rows — suspected, no
  identifier in the feed rows). Correction vs the 2026-10-31
  candidate price $269.99: confirmed current-ish — $268 at B&H
  and Sweetwater, $269.99 at Vintage King; $249.99 is the launch
  MSRP, not the current street price. Excluded: MDR-M1ST $389.99
  (Japan-domestic model), 5-pack $1,002.99 bundle, WUQ / Newegg
  $426.99 (third-party seller row), MercadoLibre $219 (non-US
  marketplace), Walmart $268 feed row (marketplace ambiguity —
  seller not confirmed first-party), MDR-MV1 rows (different
  model), MDR-ZX110NC rows (different model).
- Sony MDR-MV1, Black (MDRMV1) — identifiers PENDING: MPN MDRMV1
  confirmed (Sony AU/NZ Product ID + Macy's + Sweetwater agree;
  EAN 4548736147836 is the AU/NZ regional code and was not
  copied), but UPC 027242926585 appears in an eBay listing only —
  no US retailer spec page surfaced, so identifiers stay empty per
  the Adaptive Controller / DualSense / PULSE Elite precedent;
  re-check next refresh. Quotes (5): Sweetwater $418.00 (Open
  Graph instock, page-verified); Macy's $419.99, SoundPure
  $419.99, Unique Photo $418.00 and Impulse Cameras $419.99 (feed
  rows — suspected, no identifier in the feed rows). Correction vs
  the 2026-10-31 candidate price $339.99: that matches no US
  price — the MSRP is $419.99 (SoundGuys) and the current US
  street price is $418–$419.99; $399 was a launch-era figure in
  some reviews. The Sony direct US page returned 403 on
  2026-11-06, so no direct quote is recorded. Excluded: Target
  $418 bundle (with hard shell case), Newegg 5-pack $1,002.99
  bundle, Greentoe $386 ("make an offer" marketplace-style row),
  Voomisupply $928.42, Walmart $418 feed row (marketplace
  ambiguity), MDR-M1 rows (different model), 360 VME software $269
  and the Mogami cable $204.95 (different products).
- Keychron B39, 96% Alice, Deep Black (B39-K9) — identifiers
  PENDING: SKU B39-K9 comes from the Keychron official store page
  only and no UPC/EAN for the B39 surfaced anywhere, so
  identifiers stay empty per the Adaptive Controller / DualSense
  precedent; re-check next refresh. Quotes (1): Keychron direct
  $54.99 (official store, Deep Black variant Available,
  page-verified 2026-11-06; the only seller — Keychron's own store
  only, so it holds a single quote, like the B40). Correction vs
  the 2026-10-31 candidate price $54.99: confirmed current at
  Keychron direct.
- Sony INZONE H7 — NOT ADDED (batch split, Pro Display XDR
  precedent): discontinued by Sony — Audio46 lists it
  "Discontinued" and Headphone Zone says it is "permanently
  discontinued by the manufacturer"; the Meta Catalog feed for the
  query returns no Sony-direct H7 row and no Best Buy H7 row
  (only H5/H9/H3/H6 rows and H9/H7 earpads); the only remaining US
  listing found is ListenUp $228.00 (Available, page-verified
  2026-11-06). The candidate "~$349.99 launch price" was also
  wrong: the H7 launched in 2022 at $229.99 US (Audio46 $229.99;
  GamesRadar $200 after a launch-price adjustment). Revisit only
  if Sony re-lists it; the H9 (WH-G900N, $329.99) and H9 II are
  the current upper INZONE lines, not substitutes.
- Eval on the new snapshot: 100 models, 68 verified identifiers, 4
  with quotes, 17 total quotes, 0 identifier-matched, 17 suspected
  (snapshot offers carry no identifier — the rule working, not a
  bug). Tests: 19 passed (test_snapshot_eval counts updated 96 →
  100 / verified stays 68 for the continuous expansion; the pending
  set gains the 4 new keys).

## 054 — 2026-11-06: Expansion batch 16 — 100 → 105 models (DECISIONS 038)

- Anker US homepage sweep (anker.com, read-only, 2026-11-06
  ~19:06 UTC): 24 shelf listings, 23 distinct models. Full
  candidate list (list-only): MagGo 2 Pro Magnetic Power Bank
  (10K, Qi2 25W, Active Cooling) $109.99; Laptop Charger Pro
  $49.99 (was $59.99); Nano Charger (45W, Smart Display, 180°
  Foldable) $29.99 (was $34.99) and a second listing $25.99 (was
  $39.99); Desktop USB-C Hub $79.99 (was $99.99); Universal
  Charger (4-in-1, 100W, Smart Display) $79.99; Nano Docking
  Station (13-in-1, Triple Display) $119.99 (was $149.99); Prime
  Power Bank (26K, 300W) $199.99 (was $229.99); Prime Charger
  (160W, 3 Ports, Smart Display) $115.99 (was $149.99); Prime
  DL7400 Docking Station (14-in-1, Triple Display, DisplayLink)
  $299.99; Prime Power Bank (20K, 220W) $129.99 (was $179.99);
  Charger (100W, 3 Ports, Smart Display) $59.99 (was $69.99);
  Prime Wireless Charging Station (3-in-1, MagGo, AirCool, Dock
  Stand) Sold Out; Prime Wireless Car Charger (MagGo, AirCool,
  Pad) $89.99; Nano Power Strip (10-in-1, 70W, Clamp) $69.99;
  Nano Power Bank (5K, MagGo, Slim) $54.99; Nano Charger (45W)
  with USB-C to USB-C Cable $25.99; Nano Charging Station
  (7-in-1, 100W) $79.99; Nano Power Bank (10K, 45W, Built-In
  Retractable USB-C Cable) $59.99; Nano Charger (70W, 3 Ports)
  $39.99; Nano Travel Adapter (5-in-1, 20W, 1-Pack) $25.99;
  Laptop Power Bank (25K, 165W, Built-In and Retractable Cables)
  $119.99; Charger (140W, 4-Port, PD 3.1) with USB-C Cable
  $79.99 (was $89.99); Prime Charger (250W, 6 Ports, GaNPrime)
  $149.99. Soundcore earbuds/speakers are not listed on anker.com
  (separate soundcore.com store) — no Soundcore model picked, per
  the "only what the official US catalog actually lists as
  current" rule; a soundcore.com sweep is a candidate for a later
  batch.
- Membership check (against the 100-model set by name, MPN and
  UPC, 2026-11-06): the only existing Anker entry is
  anker-prime-100w (Prime Charger 100W, A2688, UPC 194644040635).
  All 5 candidates are distinct — no name, MPN or UPC match:
  MagGo 2 Pro A110R (no other magnetic power bank in the set);
  Prime Power Bank 26K A110A (no other high-capacity power bank
  in the set); Desktop USB-C Hub A210C (no hub/dock in the set);
  Prime Wireless Car Charger A2933 (no car charger in the set);
  Nano Charger 70W B121A (no 70W charger in the set; distinct
  from the A2688 100W Prime charger). The homepage "Anker Charger
  (100W, 3 Ports, Smart Display)" $59.99 was NOT added: it may be
  a newer non-Prime 100W charger and its model number was not
  established, so it stays out rather than risk a duplicate of
  the A2688 entry — needs a model-number check before any add.
  The Prime Wireless Charging Station (3-in-1, Dock Stand) was
  NOT added: Sold Out on the Anker homepage.
- Anker MagGo 2 Pro Magnetic Power Bank (10K, Qi2 25W, Active
  Cooling), Phantom Gray (A110R) — identifiers PENDING: MPN
  A110R confirmed (Anker US official page + reviews agree), but
  no UPC for A110R surfaced anywhere, so identifiers stay empty
  per the Adaptive Controller / DualSense / PULSE Elite
  precedent; re-check next refresh. Quotes (2): Anker direct
  $109.99 (JSON-LD InStock, page-verified); Newegg $109.99 (feed
  row — suspected, no identifier in the feed row). Colors:
  Starlight Silver, Polar Night Blue, Phantom Gray, Burgundy Red
  (Android Headlines + Anker page); Phantom Gray pinned — the page
  does not state which Shopify variant is Phantom Gray, so the
  color-to-variant mapping is recorded as unverified; price is
  color-independent ($109.99 for all colors in the feed).
  Excluded: Member Exclusive page (same model/price, duplicate);
  Starlight Silver feed row (different color); bundle kits
  $144.98/$149.98/$229.98 (bundles); MagGo Power Bank (10K)
  $135, MagGo Wireless Charging Station rows, 622/623 chargers
  (different models); refurbished 621 $42.99 (refurbished).
- Anker Prime Power Bank (26K, 300W), Black (A110A) —
  identifiers PENDING: MPN A110A confirmed (Anker US + Best Buy
  US agree), colour Black confirmed (Heavins IE lists A110AH11
  Black — but its EAN 0194644239299 is the EU/IE regional code
  for the H11 variant and was not copied, per the MDR-MV1 EAN
  precedent), but no US UPC for A110A surfaced on any US retailer
  spec page, so identifiers stay empty per the Adaptive
  Controller / DualSense precedent; re-check next refresh. Quotes
  (2): Anker direct $199.99 (sale — $30 off the $229.99 list;
  homepage shelf + "$30 OFF" banner, page-verified; JSON-LD and
  the feed both show $229.99); Best Buy $229.99 (Model A110A,
  SKU 11919239, page-verified; feed row — suspected, no
  identifier in the feed row). Excluded: with Charging Base
  $329.99 (bundle, different SKU B110A); CDW $229.99 feed row
  (title does not name the 26K model); Prime 20K 220W /
  27,650mAh 250W / 12,000mAh 130W / 9.6K 65W Fusion rows
  (different models); no Amazon rows used.
- Anker Desktop USB-C Hub, 10-in-1 Dual 4K (A210C) —
  identifiers PENDING: MPN A210C confirmed (Anker US official
  page), but the only UPC stating a code, 194644340506, comes
  from pickoryx, which mirrors the Amazon ASIN listing
  (B0H36FV12Q) — Amazon is not used for identifier
  corroboration, so identifiers stay empty per the MDR-M1 /
  Adaptive Controller precedent; re-check next refresh. Quotes
  (1): Anker direct $79.99 (sale — $20 off the $99.99 list;
  homepage shelf + Anker blog "$20 OFF, $79.99, Code:
  WSPDV2ONVYED"; JSON-LD and the feed both show $99.99; JSON-LD
  InStock, page-verified; the only seller — Anker's own store
  only, so it holds a single quote, like the B39). Excluded:
  VALORANT Limited Edition $109.99 (same A210C base, different
  edition/price — not pinned); Anker 575 Docking Station $199.99,
  13-port hub $149.99, 332/364/565 and other hubs (different
  models); Walmart/Target/Newegg generic hub rows (different
  models). No color claimed — the Anker page names no colorway
  (an Amazon-derived listing calls it Iron Gray, not
  corroborated).
- Anker Prime Wireless Car Charger (MagGo, AirCool, Pad)
  (A2933) — identifiers PENDING: MPN A2933 confirmed (Anker US
  + manuals.plus agree), colour Matte Black per a Bangladesh
  listing only (not a US source), but no UPC for A2933 surfaced
  anywhere, so identifiers stay empty per the Adaptive
  Controller / DualSense precedent; re-check next refresh. Quotes
  (2): Anker direct $89.99 (JSON-LD InStock, page-verified);
  Target $89.99 (feed row — suspected, no identifier in the feed
  row; title matches the A2933 spec — Qi2 25W + AirCool +
  included 60W adapter). Excluded: anker.com feed row $135
  (stale/conflicting — live page JSON-LD and the us.anker.com
  feed row both say $89.99); Target $69.99 "Anker Prime MagGo
  Wireless Car Charger with AirCool" (title does not establish
  Qi2 25W/A2933 — likely the older 15W MagGo car charger);
  K-Rauta $78.90 (Estonia, non-US); Nano Wireless Car Charger
  bundle $77.98 and Prime Wireless Charging Station rows
  (different products).
- Anker Nano Charger (70W, 3 Ports), Black Stone (B121A) —
  identifiers PENDING: MPN B121A confirmed (Anker US official
  page states Model Number B121A; Notebookcheck and Amazon
  listings call the same charger A121A — the Anker page takes
  precedence and A121A was not recorded as a separate
  identifier); UPC 194644241247 for Black is stated on Amazon
  listings only and Amazon is not used for identifier
  corroboration, so identifiers stay empty per the Adaptive
  Controller / DualSense precedent; re-check next refresh. Quotes
  (3): Anker direct $39.99 (JSON-LD InStock, page-verified);
  Newegg $39.99 (feed row — suspected, no identifier in the feed
  row, no color stated); Impulse Cameras $39.99 (feed row —
  suspected, no identifier in the feed row; names the pinned
  Black Stone colorway). Excluded: Best Buy White $34.99
  (different colorway — white is cheaper than black at Best Buy);
  Walmart $39.99 feed row (marketplace ambiguity); corexlb $45
  (not_a_seller); Nano 70W + Nano Power Bank bundle $99.98
  (bundle); Nano Power Strip $69.99, Zolo 70W, Nano Neo
  (different products). Note: the bundle slug
  "bundle-b121a111-a1638011" hints the black variant MPN may be
  B121A111 (mirroring A121D121 = White, confirmed by Best Buy
  Canada) — unverified, not recorded; check next refresh.
- Anker Nano Charger (45W, Smart Display, 180° Foldable)
  (A121D) — NOT ADDED (batch split, Pro Display XDR / INZONE H7
  precedent): two different US product pages ($34.99 PreOrder on
  the dual-foldable page, variant 46557402398870, vs $39.99
  InStock on the foldable-plug-compact page, variant
  46070529196182) and the page text never states which Shopify
  variant is which color (colors: Aurora White, Misty Blue, Black
  Stone, Orange per the Bangladesh listing; 4–5 colors per the US
  pages), so no color can be pinned cleanly. The Nano 70W
  replaces it as this batch's charger pick. Revisit only if Anker
  consolidates the two US pages or a US retailer spec page
  settles the color-to-variant mapping. (The $25.99 homepage
  listing is the sale price of the $39.99 InStock page; the
  $29.99 homepage listing is the sale price of the $34.99
  PreOrder page — sale prices, not different models.)
- Not added from the sweep (held for later batches, all current
  US models, no defect): Laptop Charger Pro $49.99; Universal
  Charger (4-in-1, 100W) $79.99; Nano Docking Station (13-in-1)
  $119.99; Prime Charger (160W) $115.99; Prime DL7400 Docking
  Station $299.99; Prime Power Bank (20K, 220W) $129.99; Nano
  Power Strip $69.99; Nano Power Bank (5K, MagGo, Slim) $54.99;
  Nano Charger (45W) with cable $25.99 (bundle with cable;
  A121D-adjacent, same pinning problem); Nano Charging Station
  (7-in-1, 100W) $79.99; Nano Power Bank (10K, 45W, retractable
  cable) $59.99; Nano Travel Adapter (5-in-1, 20W) $25.99; Laptop
  Power Bank (25K, 165W) $119.99; Charger (140W, 4-Port, PD 3.1)
  $79.99; Prime Charger (250W, 6 Ports) $149.99.
- Eval on the new snapshot: 105 models, 68 verified identifiers,
  5 with quotes, 10 total quotes, 0 identifier-matched, 10
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 100 → 105 / verified stays 68 for the
  continuous expansion; the pending set gains the 5 new keys).

## 055 — 2026-11-06: Expansion batch 17 — 105 → 110 models (DECISIONS 039)

- JBL US storefront sweep (jbl.com, read-only, 2026-11-06
  ~18:10–19:13 UTC / 10:10–11:13 PT): the homepage text fetch
  returned only a locale prompt ("Want the local experience?"),
  so the sweep is recorded from search-index reads of the US
  storefront and category pages. Homepage shelf observed: JBL
  PartyBox 130 (30% off), Flip 7 (over 10% off), Tune 730BT
  (over 30% off), EON700 Series (save $50–$100), Charge 5
  ($139.95, was $179.95), Live 780NC, Flip Essential 2 ($59.99,
  was $129.95), Sense Lite, PartyBox Club 120, Clip 5. Category
  pages observed: Tour Pro 3 $329.95 (noise-cancelling earbuds,
  12 results), Tour One M3 Smart Tx $449.95 (US over-ear
  catalog). Full candidate list (list-only): Flip 7 $129.95;
  Charge 5 $139.95 (previous generation, still listed); Charge 6
  (2025, not individually priced this sweep); Clip 5; Go 4;
  Xtreme 4 / Boombox 4; Flip Essential 2 $59.99; PartyBox Club
  120; PartyBox Stage 320 $569.95; PartyBox 330 (new Sept 2026,
  US price conflicting — see below); PartyBox Encore 2;
  PartyBox 130; Tour One M3 Smart Tx $449.95; Live 780NC
  $139.95 (comp. value $249.95); Tune 730BT; Tour Pro 3
  $329.95; Live Beam 3; Tune Beam 2; Wave Buds 2; Sense Lite;
  Bar 1300XMK2 $1,699.95; Bar 1000MK2 $1,199; Bar 700MK2 $899;
  Bar 500MK2 $649; Bar 300MK2 $449; Cinema SB510MK2 / SB550MK2
  (PH launch, US availability unconfirmed); JBL Cove M1/P1/X1
  (PH launch, US availability unconfirmed); Quantum 120 / 520
  (PH launch, US availability unconfirmed); EON700 Series (pro
  PA, out of Phase 1 consumer scope).
- Membership check (against the 105-model set, by name, MPN and
  UPC): the set had no JBL entry at all — no name, MPN or UPC
  overlap for any of the 5 picked models. Flip 7
  (JBLFLIP7BLKAM / 050036407342): no match — the set's only
  portable speakers are none (first in the set). Tour One M3
  Smart Tx (JBLTOM3AVIBLKAM): no match — distinct from the set's
  Sony WH-1000XM5/XM6 and Bose QuietComfort Ultra (different
  brand, model and MPN). Tour Pro 3 (JBLTOURPRO3BLKAM): no match
  — distinct from the set's Sony WF-1000XM5/XM6, AirPods Pro 3
  and Galaxy Buds4 Pro. Bar 1300XMK2 (JBLBAR1300XM2BLKAM): no
  match — the set had no soundbar. PartyBox Stage 320
  (JBLPBSTAGE320AM): no match — the set had no party speaker.
  The non-Tx Tour One M3 (JBLTOURONEM3BLKAM) and the non-US Bar
  1300MK2 (dual 8-inch sub) were checked as separate models and
  deliberately not added (see DECISIONS 039).
- Per-model record (all 5 added; identifiers, quotes, pending):
- JBL Flip 7, Black (JBLFLIP7BLKAM) — VERIFIED: UPC 050036407342
  + MPN JBLFLIP7BLKAM (JBL/Harman Salsify syndication catalog +
  eBay listing 187108565342 agree; manuals.plus/B&H data dump
  agrees; Amazon listings agree but Amazon is not used for
  corroboration). Not copied: UPC 050036407250 (eBay, MPN
  JBLFLIP7BLK without AM — a different variant). Quotes (2): JBL
  direct $129.95 (sale, JSON-LD InStock, page-verified; feed
  Black row $129.95 vs $149.95 list); Target Black $129.99
  (JSON-LD InStock, page-verified). Excluded: Target feed row
  $114.99 (Red — a different colorway); Crutchfield $109.95
  (stale crawl, 360 days); Dell colorway rows at list price; a
  Samsung-sold $114.99 feed row; crestline $851.76 (bulk).
- JBL Tour One M3 Smart Tx, Black (JBLTOM3AVIBLKAM) —
  identifiers PENDING: MPN confirmed (Abt + Best Buy US Model +
  PC Richard MPN + Crutchfield MFR# agree), but UPC 050036414029
  is stated on snapklik + tanotis aggregators only — no US
  retailer spec page states it. Not copied: Blue UPC 050036414098
  and Latte UPC 050036414067 (Abt, different colorways); global
  EAN 1200130025112 (regional code). Quotes (3): JBL direct
  $449.95 (feed Black row); Abt $449.95 (JSON-LD InStock,
  page-verified); Best Buy $449.95 (Model JBLTOM3AVIBLKAM, SKU
  6623867, page-verified). The $199.95 sale (audiowords Nov 1 +
  Slickdeals/Best Buy ~8 days ago) has ended — Best Buy page now
  $449.95. Excluded: Best Buy Mocha/Blue $472.45 feed rows (with
  case bundle); Newegg Mocha $199.95 feed row (different
  colorway, suspected).
- JBL Tour Pro 3, Black (JBLTOURPRO3BLKAM) — identifiers
  PENDING: MPN confirmed (Crutchfield MFR# + Abt + B&H Latte
  sibling agree), but UPC 050036402392 is stated on Amazon
  listings only. Not copied: Latte UPC 050036402415 (B&H,
  different colorway). Quotes (3): JBL direct $329.95 (category
  pages; feed Latte row $329.95 brand_direct); Crutchfield Black
  $329.95 (JSON-LD InStock, page-verified); Abt Black $329.95
  (JSON-LD InStock, page-verified). Excluded: the feed's Abt
  $229.95 Black row (stale — live Abt page is $329.95);
  Crutchfield $229.95 sale (ended 9/13); Best Buy $346.45 bundle
  rows; Charge 6 + Tour Pro 3 kit $476.91; Greentoe
  marketplace-style rows; icuracao $209.99 (non-US).
- JBL Bar 1300XMK2, Black (JBLBAR1300XM2BLKAM) — identifiers
  PENDING: MPN confirmed (global.jbl.com Item# + Best Buy US
  Model + Abt + shopabunda agree), but UPC 050036414869 is
  stated on Amazon + an eBay refurbished listing + Target Plus
  partner data only. Not copied: global EAN 1200130026843
  (regional code). Quotes (4): JBL direct $1,699.95 (feed Black
  row; Harman press release lists $1,699.95); Best Buy $1,699.95
  (Model JBLBAR1300XM2BLKAM, SKU 6643311, sold by Best Buy,
  page-verified); Abt $1,699.95 (page-verified); Macy's $1,199.95
  (feed row — suspected, not page-verified). Excluded: Best Buy
  $1,742.45 and Newegg $1,499.90/$1,514.99 and jbl.com $1,690.94
  (bundles with cable/protection plan); Belk $2,040 (outlier);
  Dolby.com $1,019.99 (the old Bar 1300X, 650W — a different
  model).
- JBL PartyBox Stage 320, Black (JBLPBSTAGE320AM) — identifiers
  PENDING: MPN confirmed as the US Black code (JBL US page
  Item# + Sharaf DG lists PARTYBOXSTAGE320AM as Black; White is
  JBLPBSTAGE320SWAM), but no UPC surfaced anywhere. Quotes (4):
  JBL direct $569.95 (product-page JSON-LD InStock,
  page-verified; feed White row also $569.95); Best Buy Black
  $629.95 (feed row — suspected); Target Black $629.99 (JSON-LD
  InStock, page-verified); RC Willey Black $499.95 (feed row —
  suspected low outlier, not page-verified). Excluded: 'The
  Works' bundle $739.90 (OutOfStock); Woot refurbished $399.95;
  B&H mic/PartyLight kits $729.90/$799.90 (bundles,
  discontinued).
- PartyBox 330 — NOT ADDED (batch split, Pro Display XDR /
  INZONE H7 precedent): the new 2026 successor to the Stage 320
  (280W, 18 hours, launched Sept 2026 in PH) has a conflicting
  US price — $499.95 on the JBL US page per one source vs $630
  per another — so no price can be pinned cleanly. Revisit next
  sweep once the US price settles.
- Not added from the sweep (held for later batches, all current
  US models, no defect): Charge 5 $139.95; Charge 6; Clip 5; Go
  4; Xtreme 4 / Boombox 4; Flip Essential 2 $59.99; PartyBox
  Club 120; PartyBox Encore 2; PartyBox 130; Live 780NC $139.95;
  Tune 730BT; Live Beam 3; Tune Beam 2; Wave Buds 2; Sense Lite;
  Bar 1000MK2 $1,199; Bar 700MK2 $899; Bar 500MK2 $649; Bar
  300MK2 $449. Not added (US availability unconfirmed): Cinema
  SB510MK2 / SB550MK2; JBL Cove M1/P1/X1; Quantum 120 / 520.
  Not added (out of scope): EON700 Series (pro PA).
- Eval on the new snapshot: 110 models, 69 verified identifiers,
  5 with quotes, 16 total quotes, 0 identifier-matched, 16
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 105 → 110 / verified 68 → 69 for the
  continuous expansion; the pending set gains the 4 new pending
  keys — the Flip 7 is verified).

## 056 — 2026-11-06: Expansion batch 18 — 110 → 115 models (DECISIONS 040)

- Razer US store sweep (razer.com, read-only, 2026-11-06
  ~19:10–19:30 UTC / 11:10–11:30 PT): the US product pages resolve
  for every pick (page titles confirm the right products), but the
  text fetch returns only the "MORE GAMER GEAR YOU'LL DIG"
  carousel, not the product's own price or stock — so direct prices
  are taken from the Meta feed brand_direct rows carrying the exact
  US MPN in the URL, corroborated by Razer's own launch releases
  and retailer pages (the JBL batch 17 precedent). Feed shelf
  observed across the 5 runs (100 rows): Viper V4 Pro $159.99;
  DeathAdder V4 Pro Black $169.99 / White $169.99 / Esports Green
  $152.99 sale / NiKo $189.99; Basilisk V4 Pro Black/White
  $169.99; Naga V3 Pro $179.99; BlackWidow V4 Pro Green/Yellow
  $229.99 (Orange row is the R3M1 code); BlackWidow V4 Pro 75%
  $299.99; BlackWidow V4 Low-Profile HyperSpeed $199.99;
  BlackShark V3 Pro $249.99 (PC/Xbox/PlayStation, Black/White);
  BlackShark V3 $149.99; BlackShark V3 X HyperSpeed $99.99;
  Wolverine V3 Pro Black/White $199.99; Wolverine V3 Pro 8K PC
  $199.99; Wolverine V3 Tournament Edition $99.99; Wolverine V4
  Tournament Edition $99.99; Raiju V3 Pro $219.99; Kraken V4 Pro
  $399.99; Kraken V4 $179.99; Kraken V4 X $79.99; Seiren V3 Pro
  $249.99; Huntsman V3 Pro Mini 8KHz $179.99; Hammerhead V3
  HyperSpeed $129.99; Gigantus V2 Pro mats $49.99. Full candidate
  list (list-only): DeathAdder V4 Pro Black $169.99; DeathAdder V4
  Pro White $169.99; Basilisk V4 Pro Black $169.99; Basilisk V4
  Pro White $169.99; Naga V3 Pro $179.99; Viper V3 Pro SE $99.99;
  Cobra HyperSpeed $99.99; Orochi V2 $39.99; BlackWidow V4 Pro
  75% $299.99; BlackWidow V4 Low-Profile HyperSpeed $199.99;
  BlackWidow V4 $169.99; BlackWidow V4 75% $189.99; Huntsman V3
  Pro Mini 8KHz $179.99; Huntsman V3 HE Magnetic TKL 8KHz
  $139.99; BlackShark V3 $149.99; BlackShark V3 X HyperSpeed
  $99.99; Kraken V4 $179.99; Kraken V4 X $79.99; Barracuda X
  Chroma $129.99; Wolverine V3 Pro 8K PC $199.99; Wolverine V3
  Tournament Edition $99.99; Wolverine V4 Tournament Edition
  $99.99; Raiju V3 Pro $219.99; Seiren V3 Pro $249.99; Hammerhead
  V3 HyperSpeed $129.99; Blade 14 from $2,299 / Blade 16 from
  $2,399 / Blade 18 from $3,499 (configurable — no single
  retailer-pinned base config found, DECISIONS 015, not added).
- Membership check (against the 110-model set, by name, MPN and
  UPC): the set had no Razer entry at all — no name, MPN or UPC
  overlap for any of the 5 picked models. Viper V4 Pro
  (RZ01-05630100-R3U1): no match — the set's only flagship mice
  are Logitech (Superlight 2 / DEX / G502 X PLUS), a different
  brand and model. BlackWidow V4 Pro Green (RZ03-04680200-R3U1):
  no match — distinct from the set's Logitech and Keychron boards.
  BlackShark V3 Pro (RZ04-05400100-R3U1): no match — distinct
  from the set's Sony, Bose and JBL headphones. Wolverine V3 Pro
  (RZ06-05200100-R3U1): no match — distinct from the set's Xbox,
  DualSense and Switch controllers. Kraken V4 Pro
  (RZ04-05160100-R3U1): no match — distinct from the BlackShark
  V3 Pro added in this same batch (different line, different MPN).
- Per-model record (all 5 added; identifiers, quotes, pending):
- Razer Viper V4 Pro, Black (RZ01-05630100-R3U1) — identifiers
  PENDING: MPN confirmed (Best Buy US Model + Canada Computers
  MPN + ShopAbunda + Big Apple Buddy sourced from Best Buy
  agree), but no US UPC surfaced anywhere. Not copied: EU EAN
  8887910085134 (Scan UK + Singular CY + startech24 datasheet —
  the R3G1 variant); White MPN RZ01-05630200-R3U1 (different
  colorway). Quotes (3): Razer direct $159.99 (March 24, 2026
  launch release US$159.99 MSRP + Windows Central 'directly from
  Razer's website'; US product URL resolves — price-only, stock
  not confirmed in the page text); Best Buy Black $159.99 (Model
  RZ01-05630100-R3U1, SKU 6669259, sold by Best Buy, Add to cart,
  JSON-LD InStock, page-verified); NFM Black $156.99 (feed row —
  suspected). Excluded: Ayoub $191 R3G1 (non-US variant); Lethal
  Aero Base Mod $14.99 (accessory); DeathAdder/Basilisk rows
  (different models).
- Razer BlackWidow V4 Pro, Green switches, Black
  (RZ03-04680200-R3U1) — identifiers PENDING: MPN confirmed
  (B&H + Newegg + NeweggBusiness agree), but UPC 840272903315 is
  stated on the B&H page only — no second non-Amazon US source.
  Not copied: Yellow-switch UPC 840272903339 (Amazon listing for
  RZ03-04681900-R3U1 — different switch variant); Orange MPN
  RZ03-04683500-R3M1 (non-US code); EU Yellow code
  RZ03-04682200-R3F1. Quotes (3): Razer direct $229.99 (feed
  brand_direct row, URL carries the MPN; February 2023 launch
  MSRP); B&H $199.99 (Holiday Savings $50 off $249.99, In Stock,
  JSON-LD InStock, page-verified; UPC on the page); Staples
  $267.93 (feed row for the exact MPN — suspected; above list).
  Excluded: Best Buy White $199.99 (different colorway);
  gadgetlb $279 (non-US); BlackWidow V4 Pro 75% $299.99
  (different model).
- Razer BlackShark V3 Pro, PC version, Black
  (RZ04-05400100-R3U1) — identifiers PENDING: MPN confirmed
  (Best Buy US Model + manuals.plus agree), but UPC 840272919484
  is stated on Amazon listings only. Not copied: White
  RZ04-05400200-R3U1; PlayStation Black RZ04-05400500-R3G1;
  Xbox Black RZ04-05400300-R3U1; CS2 Edition RZ04-05400800-R3M1
  (GTIN 8887910061657). Quotes (3): Razer direct $249.99 (feed
  brand_direct row; US store price read 2026-10-15 at $249.99
  with Add to cart); Best Buy Black $249.99 (Model
  RZ04-05400100-R3U1, SKU 6632881, sold by Best Buy, search-index
  page read); Electronic Express Black $249.99 (feed row —
  suspected). Excluded: Abt Xbox-variant row (different platform
  variant); Sentinels team-store row (not a general retailer);
  Esports Green / NiKo / CS2 edition rows.
- Razer Wolverine V3 Pro, Black (RZ06-05200100-R3U1) —
  identifiers PENDING: MPN confirmed (Best Buy US Model +
  ShopAbunda + Eneba spec table agree), but no UPC surfaced on
  any US manufacturer or retailer spec page. Not copied: White
  MPN RZ06-05200200-R3U1 (Best Buy $191.99); EU code
  RZ06-05200100-R3M1 (Overclockers UK). Quotes (3): Razer direct
  $199.99 (feed brand_direct row; August 2024 launch MSRP); Best
  Buy Black $169.99 (Model RZ06-05200100-R3U1, SKU 6594728, save
  $30 off comp. value $199.99, page-verified); NFM Black $166.99
  sale vs $199.99 list (feed row — suspected). Excluded:
  FlexShopper $247.99 / $10 (lease-to-own); Staples White $213.60
  (different colorway); Macy's Wolverine V3 Pro 8K PC row
  (different, PC-only model); Woot $109.99 White (different
  colorway); sigmatiendas $279.42 (non-US).
- Razer Kraken V4 Pro, Black (RZ04-05160100-R3U1) — identifiers
  PENDING: MPN confirmed (Best Buy US Model + manuals.plus
  agree), but no US UPC surfaced — PBTech lists UPC 840272909980
  against the R3M1 variant and the EU EAN is 8887910060094, so
  neither was carried across regions. Not copied: Kraken V4
  (non-Pro) UPC 840272910054 (different model, RZ04-05170100-
  R3U1). Quotes (3): Razer direct $399.99 (feed brand_direct row;
  September 2024 launch MSRP); Best Buy Black $299.99 (Model
  RZ04-05160100-R3U1, SKU 6589878, comp. value $399.99,
  search-index page read); Beach Camera $299.00 (feed row —
  suspected; the same row appears twice in the feed). Excluded:
  Kraken V4 Pro + Base Station V2 Chroma bundle $469.98; Kraken
  V4 $179.99 / CDW $205.99 (non-Pro model); Newegg Evangelion
  combo $1,149.99 (bundle).
- Not added from the sweep (held for later batches, all current
  US models, no defect): DeathAdder V4 Pro Black $169.99 / White
  $169.99; Basilisk V4 Pro Black $169.99 / White $169.99; Naga V3
  Pro $179.99; Viper V3 Pro SE $99.99; Cobra HyperSpeed $99.99;
  Orochi V2 $39.99; BlackWidow V4 Pro 75% $299.99; BlackWidow V4
  Low-Profile HyperSpeed $199.99; BlackWidow V4 $169.99;
  BlackWidow V4 75% $189.99; Huntsman V3 Pro Mini 8KHz $179.99;
  Huntsman V3 HE Magnetic TKL 8KHz $139.99; BlackShark V3
  $149.99; BlackShark V3 X HyperSpeed $99.99; Kraken V4 $179.99;
  Kraken V4 X $79.99; Barracuda X Chroma $129.99; Wolverine V3
  Pro 8K PC $199.99; Wolverine V3 Tournament Edition $99.99;
  Wolverine V4 Tournament Edition $99.99; Raiju V3 Pro $219.99;
  Seiren V3 Pro $249.99; Hammerhead V3 HyperSpeed $129.99.
  Not added (no clean pin): Blade 14/16/18 (configurable laptops
  — no single retailer-pinned base config, DECISIONS 015).
- Eval on the new snapshot: 115 models, 69 verified identifiers,
  5 with quotes, 15 total quotes, 0 identifier-matched, 15
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 110 → 115 for the continuous expansion;
  verified stays 69; the pending set gains the 5 new Razer keys).

## 057 — 2026-11-06: Expansion batch 19 — 115 → 120 models (DECISIONS 041)

- Corsair US store sweep (corsair.com, read-only, 2026-11-06
  ~19:26–19:30 UTC / 11:26–11:30 PT): unlike the Razer sweep, the
  US product pages return full product offers (price + InStock) in
  the page text for every pick, so direct prices are page-verified
  rather than feed-derived. Feed shelf observed across the 5 Meta
  Catalog runs (100 rows): M65 RGB Ultra $59.99 wired / $129.99
  wireless; M65 RGB Elite $79.99 / Pro RGB $59.99–$69.99 (older
  models); K65 Plus Wireless $159.99 base / $129.99 Tactile /
  $119.99 Atomic Purple / $169.99 licensed editions (CoD: Black
  Ops 7, Witcher 3, Cyberpunk Edgerunners 2, Cyberpunk 2077
  Arasaka White) / $179.99 Frost White + Glacier Blue Mac-and-PC
  editions / $67.99 Revival; K70 MAX $249.99 Discontinued; K70
  CORE SE $89.99–$109.99; K100 RGB OPX standard page not current
  (Revival only, $129.99); Virtuoso Max $249.99 Carbon/Silver/Xbox
  (list $299.99); Virtuoso RGB Wireless XT $199.99; HS80 Max
  Wireless $119.99; HS80 v2 Max $199.99; FRAME 4000D RS ARGB
  $119.99 Black / $124.99 White; FRAME 4000D $104.99; FRAME 4000D
  LCD RS ARGB $399.99; Titan II 360 RX RGB $179.99 / Titan II 360
  RX LCD $239.99; Titan (gen 1) 360 RX RGB $199.99 OutOfStock;
  iCUE H150i RGB Pro XT $159.99 Discontinued / Elite $204.90
  Discontinued; RM850x $149.99 Discontinued / RM850x SHIFT 2nd gen
  (US price unverified); Vengeance RGB DDR5 32GB 6000 CL30
  $599.99–$657.99 with conflicting stock; XENEON 27QHD240 OLED
  $999.99 OutOfStock direct; WARTHOG $179.99 / WARTHOG RS $199.99
  pre-order only. Full candidate list (list-only): M65 RGB Ultra
  Wireless $129.99; Sabre RGB Pro Wireless (price unverified);
  K65 Plus Wireless Tactile $129.99; K70 CORE SE $89.99–$109.99;
  K100 RGB OPX (Revival $129.99 only); HS80 Max Wireless $119.99;
  HS80 v2 Max $199.99; Virtuoso RGB Wireless XT $199.99; Vengeance
  RGB DDR5 32GB 6000 CL30 $599.99–$657.99; RM850x SHIFT 2nd gen
  (US price unverified); XENEON 27QHD240 OLED $999.99 (direct
  OutOfStock); WARTHOG $179.99 / WARTHOG RS $199.99 (pre-order).
  Not added (no clean pin): K70 MAX and RM850x (2024) — both
  Discontinued on corsair.com; the older iCUE 4000D RGB Airflow —
  Discontinued; XENEON 27QHD240 OLED — direct OutOfStock; WARTHOG
  — pre-order only, not shipping; Vengeance RGB DDR5 — prices
  volatile across $599.99–$657.99 with conflicting stock crawls.
  No controller pick: Corsair sells no first-party controller on
  corsair.com US (SCUF is a separate store).
- Membership check (against the 115-model set, by name, MPN and
  UPC): grep finds zero 'corsair' in price_agent/catalog.py — the
  set had no Corsair entry at all, so no name, MPN or UPC overlap
  for any of the 5 picked models. M65 RGB Ultra (CH-9309411-NA2):
  no match — the set's mice are Logitech and Razer, different
  brands and models. K65 Plus Wireless (CH-91D401L-NA): no match —
  distinct from the set's Logitech, Keychron and Razer boards.
  Virtuoso Max (CA-9011372-WW): no match — distinct from the set's
  Sony, Bose, JBL and Razer headsets. FRAME 4000D RS ARGB
  (CC-9011296-WW): no match — the set had no PC case at all.
  Titan II 360 RX RGB (CW-9061037-WW): no match — the set had no
  CPU cooler at all.
- Per-model record (all 5 added; identifiers, quotes, pending):
- Corsair M65 RGB Ultra, Black, wired (CH-9309411-NA2) —
  identifiers PENDING: MPN confirmed (Corsair US SKU + Micro
  Center feed row + ShopAbunda spec table agree; ShopAbunda also
  ties the SKU to Black), but UPC 840006657613 is stated on the
  Micro Center feed row only — no second non-Amazon US source.
  Not copied: the original CH-9309411-NA SKU (US page $69.99
  Discontinued — a superseded revision); the Wireless MPN
  CH-9319511 (EU White CH-9319511-EU2 at 129.99 EUR); the M65 RGB
  Elite / Pro RGB (different, older models). Quotes (3): Corsair
  direct $59.99 (US page $59.99 InStock, page-verified; feed
  brand_direct rows agree); Micro Center $59.99 (feed row, Mfr
  Part # + UPC in the row; page-verified $59.99 InStock, JSON-LD);
  CDW $84.99 (feed row — suspected; above list, not
  page-verified). Excluded: FlexShopper $3/$6/$7 rows
  (lease-to-own marketplace); the $469.97 mouse + headset +
  keyboard bundle; wireless rows (different connectivity).
- Corsair K65 Plus Wireless, Midnight Grey, MLX Red linear
  (CH-91D401L-NA) — identifiers PENDING: MPN confirmed (Corsair
  US SKU + Best Buy US Model agree), but no UPC surfaced on any US
  manufacturer or retailer spec page. Not copied: the Tactile MPN
  CH-91D441F-NA ($129.99, different switches); the licensed-edition
  SKUs (CoD: Black Ops 7 CH-91B4BCD-NA, Witcher 3 CH-91B4BBD-NA,
  Cyberpunk Edgerunners 2 CH-91D401N-NA, Cyberpunk 2077 Arasaka
  White CH-91D401M-NA); the Frost White / Glacier Blue Mac-and-PC
  editions (different colorways); the K65 Plus wired ($179.99).
  Quotes (2): Corsair direct $159.99 (US page $159.99 InStock,
  page-verified; feed brand_direct row agrees); Best Buy $159.99
  (Model CH-91D401L-NA, SKU 6572502, Black/Gray, search-index page
  read). A 4-day-old crawl showed $129.99 InStock and another
  $159.99 OutOfStock — the live page read today says $159.99
  InStock and Best Buy agrees, so $159.99 is recorded and $129.99
  is treated as a lapsed sale. Excluded: Revival/refurbished rows
  ($67.99/$79.99); the Tactile and licensed-edition rows
  (different variants).
- Corsair Virtuoso Max Wireless, Carbon (CA-9011372-WW) —
  identifiers PENDING: MPN confirmed (Corsair US SKU + Best Buy
  US Model + manuals.plus agree), but UPC 840440484615 is stated
  only by manuals.plus (reproducing the manual's spec table), an
  eBay listing and Amazon — no retailer or manufacturer listing
  states it and the Best Buy page text does not carry it. Not
  copied: the Silver EAN 0840440484622 (CA-9011373-WW, different
  colorway); the Xbox EAN 0840440484639 (CA-9011374-WW, different
  platform variant). Quotes (3): Corsair direct $249.99 (US page
  $249.99 InStock, page-verified; feed brand_direct rows agree —
  a holiday sale price vs the $299.99 list, re-check after the
  sale ends, Early Black Friday ends Nov 8); Best Buy $249.99
  (Model CA-9011372-WW, SKU 6594136, Holiday Deal, comp. value
  $299.99, page-verified); Corsair $299.99 (feed brand_direct row
  on checkout.corsair.com — suspected; a stale list-price row).
  Excluded: Virtuoso RGB Wireless XT $199.99 / Virtuoso RGB
  Wireless $199.99 (previous-generation lines); Revival $147.99
  (refurbished); ShopAbunda $229.99 (Amazon-fulfilled).
- Corsair FRAME 4000D RS ARGB, Black (CC-9011296-WW) —
  identifiers PENDING: MPN confirmed (Corsair US SKU +
  custompcgaming, mixed-news and Toppreise spec tables agree it is
  the Black RS ARGB case), but UPC 840440487715 is stated on
  Amazon.in only. Not copied: the White MPN CC-9011297-WW
  ($124.99, confirmed by Newegg + Scan UK — a different colorway;
  its Amazon-only UPC 840440487722 was not recorded either); the
  fanless FRAME 4000D ($104.99) and FRAME 4000D RS non-ARGB
  (CC-9011312-WW, $114.99 — different fan configuration); the
  FRAME 4000D LCD RS ARGB ($399.99, different model). Quotes (2):
  Corsair direct $119.99 (US page $119.99 InStock, page-verified;
  feed brand_direct rows agree); Newegg $114.99 (feed row —
  suspected; the feed title reads 'Non-LED' while the model is RS
  ARGB and the Newegg page text shows no price or MPN, so the row
  may belong to the non-ARGB RS case). Excluded: the older iCUE
  4000D RGB Airflow (Discontinued); the RS ARGB All-in-One bundles
  ($399.96/$484.96).
- Corsair iCUE LINK Titan II 360 RX RGB, Black (CW-9061037-WW) —
  identifiers PENDING: MPN confirmed (Corsair US SKU + Best Buy
  US Model + Newegg + Scan UK agree), but GTIN 840440419464 is
  stated on the Scan UK page only — no second, US source. Not
  copied: the White GTIN 840440419471 (CW-9061038-WW, different
  colorway, OutOfStock on corsair.com); the Titan II 360 RX LCD
  ($239.99, different model); the previous-generation Titan 360 RX
  RGB (CW-9061018-WW, $199.99, OutOfStock). Quotes (3): Corsair
  direct $179.99 (US page $179.99 InStock, page-verified); Best Buy
  $179.99 (Model CW-9061037-WW, SKU 6683807, Black, sold by Best
  Buy, Add to cart, JSON-LD InStock, page-verified — the page's
  'About this product' block wrongly describes the Titan II Ultra
  360 LX LCD, a Best Buy copy error); Newegg $179.99 (feed row —
  suspected; no identifier in the feed row, not page-verified).
  Excluded: FlexShopper $11 (lease-to-own marketplace); the Titan
  360 RX LCD + fan bundles ($309.97–$414.97); the iCUE H150i RGB
  Pro XT / Elite (Discontinued).
- Not added from the sweep (held for later batches, all current
  US models, no defect): M65 RGB Ultra Wireless $129.99; K65 Plus
  Wireless Tactile $129.99; K70 CORE SE $89.99–$109.99; HS80 Max
  Wireless $119.99; HS80 v2 Max $199.99; Virtuoso RGB Wireless XT
  $199.99; Vengeance RGB DDR5 32GB 6000 CL30 $599.99–$657.99
  (volatile, conflicting stock); WARTHOG $179.99 / WARTHOG RS
  $199.99 (pre-order only). Not added (no clean pin): K70 MAX /
  RM850x (2024) / iCUE 4000D RGB Airflow (Discontinued); XENEON
  27QHD240 OLED (direct OutOfStock); K100 RGB OPX (standard US
  page not current — Revival only).
- Eval on the new snapshot: 120 models, 69 verified identifiers,
  5 with quotes, 13 total quotes, 0 identifier-matched, 13
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 115 → 120 for the continuous expansion;
  verified stays 69; the pending set gains the 5 new Corsair keys).

## 058 — 2026-11-06: Expansion batch 20 — 120 → 125 models (DECISIONS 042)

- Dell US store sweep (dell.com, read-only, 2026-11-06
  ~19:33–19:35 UTC / 11:33–11:35 PT): Dell US product pages confirm
  model identity and MPNs in page text, but prices render via JS,
  so Dell direct prices are search-index / category-page reads —
  the Dark Side of the Moon category page returns full offers with
  Add to Cart for the Pro Mouse and Pro Keyboard, and the monitor
  pages return full Tech Specs (S3225QS MPN F06FR, Ash White;
  AW2726DM MPN JW05F, Black). Dell laptops and desktops are
  configurable: XPS 14 (2026) DA14260 from ~$1,599 and XPS 14 9440
  $1,700 sale have no fixed base configuration; Alienware 16 Aurora
  AC16250 featured config $1,349.99 is Sold Out; XPS Desktop 8960
  $1,060 sale and Alienware Aurora R16 RTX 5080 from $1,849.99 are
  configurable — no laptop or desktop was added (DECISIONS 015).
  Feed shelf observed across the 5 Meta Catalog runs (99 rows):
  S3225QS Dell $369.99 list / Best Buy $379.99 / Micro Center
  $399.99; AW2726DM Dell $349.99 list (plus AW3226DM 32-inch
  $299.99, AW2726DL 280 Hz $229.99, AW3426DWM 34-inch $399.99,
  AW2725QF 4K $499.99, AW3926QW 39-inch 5K $1,099.99, AW2525HM
  25-inch 320 Hz $249.99, AW2725DM $269.99, AW3425DWM $349.99);
  Pro Mouse Best Buy Lunar Light $149.99 / Newegg $160.99 /
  AW720M $79.99 / AW620M $99.99; Pro Keyboard Best Buy Lunar Light
  $199.99 / Newegg $294.99 / AW920K $159.99 / AW510K $129.99 /
  AW420K $99.99; Pro Headset Dell $229.99 + $199.99 (Dark Side
  slug) / Best Buy Dark Side $229.99 + Lunar Light $199.99 /
  Newegg $301.99 / AW725H $149.99 / AW920H $109.99 / AW520H $79.99;
  S3225QC 32-inch 4K QD-OLED $620.41 (Walmart). Full candidate list
  (list-only): S2725QS 27-inch 4K ~$279.99; S2725DSM 27-inch QHD
  $189.99; S2725HSM 27-inch FHD $159.99; S2425HSM 24-inch FHD
  $129.99; SE2426H 24-inch $89.99; S3225QC 32-inch 4K QD-OLED
  $620.41; UltraSharp U3225QE 32-inch 4K $1,099.99; AW3226DM 32-inch
  240 Hz $299.99; AW2726DL 27-inch 280 Hz $229.99; AW3225DM 32-inch
  $249.99; AW2525HM 25-inch 320 Hz $249.99; AW2725DM 27-inch
  $269.99; AW2725QF 27-inch 4K dual-resolution $499.99; AW3426DWM
  34-inch 240 Hz $399.99; AW3425DWM 34-inch $349.99; AW3926QW
  39-inch 5K OLED $1,099.99; AW2725Q 27-inch 4K $799.99; AW720M
  Tri-Mode Mouse $79.99; AW620M Wireless Mouse $86.99 sale; AW920K
  Tri-Mode Keyboard $159.99; AW510K Low Profile Keyboard $129.99;
  AW420K Tenkeyless Keyboard $99.99; AW725H Tri-Mode Headset
  $149.99; AW920H Tri-Mode Headset $109.99; AW520H Wired Headset
  $79.99; AW320M Wired Mouse $69.99; Dell Pro 7 Webcam WB726; Dell
  Pro Thunderbolt 5 Smart Dock SD25TB5; Dell Premier Wireless ANC
  Headset WL7022 $299.99; Dell Pro Plus Wireless Speakerphone
  SL525. Not added (no clean pin): XPS 14 (2026), XPS 14 9440,
  Alienware 16 Aurora, XPS Desktop 8960, Alienware Aurora R16 —
  all configurable with no retailer-pinned base configuration
  (DECISIONS 015); Alienware 16 Aurora featured config also Sold
  Out.
- Membership check (against the 120-model set, by name, MPN and
  UPC): grep finds zero 'dell' or 'alienware' brand entries in
  price_agent/catalog.py — 'Dell' appears only as a merchant in
  other entries' notes, so no name, MPN or UPC overlap for any of
  the 5 picked models. S3225QS (F06FR / UPC 884116485131): no
  match — the set had no Dell monitor at all, and no entry carries
  that UPC. AW2726DM (JW05F): no match — distinct from the set's
  monitors (none) and from the AW2724DM (different, older 180 Hz
  model, not in the set). Pro Mouse (PRO-MS-G-DEAM / UPC
  884116464914): no match — the set's mice are Logitech, Razer and
  Corsair, different brands and models. Pro Keyboard (WR47C): no
  match — distinct from the set's Logitech, Keychron, Razer and
  Corsair boards. Pro Headset: no match — distinct from the set's
  Sony, Bose, JBL, Razer and Corsair headsets.
- Per-model record (all 5 added; identifiers, quotes, pending):
- Dell 32 Plus 4K Monitor S3225QS, Ash White (F06FR) —
  identifiers VERIFIED: UPC 884116485131, agreed by the Icecat
  datasheet for DELL-S3225QS (EAN 5397184962374 / GTIN
  0884116485131) and the eBay US product catalog (GTIN
  0884116485131, ePID 21080788835); Amazon US also states it but
  was not used as corroboration. MPN F06FR confirmed (Dell US
  page). Not copied: the Ireland MPN MX17X (regional). Quotes
  (3): Dell direct $329.99 (sale vs $369.99 estimated value,
  search-index reads 2026-10-23/26, topsave + Windows Central;
  the feed brand_direct row still shows the $369.99 list); Best
  Buy $379.99 (Model S3225QS, SKU 6619489, feed row — suspected,
  not page-verified); Micro Center $399.99 (feed row — suspected,
  not page-verified). Excluded: non-US retailer rows (ermitazas,
  k-rauta, nexoltic, cybermoa); the S3225QC QD-OLED rows
  ($620.41, a different model); the P3225QE/P3225DE Pro rows
  (different models); the shop.app $249.95 marketplace row.
- Alienware 27 240Hz QD-OLED Gaming Monitor AW2726DM, Black
  (JW05F) — identifiers PENDING: MPN confirmed (Dell US + CA +
  AU pages agree; the UK MPN N0XJ0 is regional and was not used),
  but no US UPC surfaced — the only code found is EAN
  5397321030553 on a single Icecat datasheet (EU). Not copied:
  the AW2724DM (different, older 180 Hz model); the AW2726DL
  280 Hz IPS ($229.99, different panel); the AW3226DM 32-inch
  ($299.99, different size). Quotes (3): Dell direct $319.99
  (sale vs $349.99 Estimated Value, mixed-news 2026-10-30, 'the
  US listing was accepting orders when checked'; Windows Central
  2026-10-26 agrees); Best Buy $349.99 (Model AW2726DM, SKU
  6670439, search-index JSON-LD read); Dell $349.99 (feed
  brand_direct row — the list price). Excluded: the sigmatiendas
  $660 row (non-US); the Newegg $426.49 row (title truncated,
  model unconfirmed); the AW2724DM $314.99 / AW2725DM $269.99
  Best Buy rows (different models).
- Alienware Pro Wireless Gaming Mouse, Dark Side of the Moon
  (PRO-MS-G-DEAM) — identifiers VERIFIED: UPC 884116464914,
  agreed by the Icecat datasheet for PRO-MS-G-DEAM (EAN
  5397184877548 / GTIN 0884116464914, product color Black,
  multiple locale PDFs of the same datasheet) and the axitech.be
  Black listing (545-BBFP PRO-MS-G-DEAM, EANs 5397184877548
  0884116464914). Dell MPN 2021Y / Dell part 570-BBGJ is the
  Dell-side code for the Dark Side mouse (Ubuy ties 2021Y to Dark
  Side of the Moon; Dell's own accessory listing ties 2021Y to
  the Pro Mouse). Not copied: the Lunar Light UPC 884116464945
  (PRO-MS-W-DEAM, 545-BBFN, a different colorway); the AW720M
  Tri-Mode ($79.99) and AW620M ($86.99 sale) — different, cheaper
  Alienware mice. Quotes (2): Dell direct $129.99 (sale vs
  $149.99 list, Dell US Dark Side of the Moon category page,
  Offer ID 584RN, Add to Cart, page-verified 2026-11-06; 4.5
  stars, 501 reviews); Newegg $160.99 (feed row — suspected;
  above list, color unstated, not page-verified). Excluded: the
  FlexShopper $136.99 row (lease-to-own marketplace); the AW720M
  $149.99 Dell row (a different model mislabeled in the feed);
  the Corsair Sabre v2 Pro rows (different brand).
- Alienware Pro Wireless Gaming Keyboard, Dark Side of the Moon
  (WR47C) — identifiers PENDING: MPN confirmed (Dell US page,
  Dell part 580-BBMZ), and the color mapping is by elimination —
  the other variant X3V4D is Lunar Light (Ubuy + ShopAbunda +
  Icecat PRO-KB-W-WW), so WR47C is Dark Side of the Moon — but
  no Dark Side UPC surfaced: the only UPC found, 884116464853,
  belongs to the White/Lunar Light board (Icecat datasheet
  PRO-KB-W-WW + Ubuy X3V4D agree) and was not carried across
  colorways. Not copied: the AW920K Tri-Mode ($159.99), AW510K
  Low Profile ($129.99) and AW420K TKL ($99.99) — different
  Alienware keyboards. Quotes (2): Dell direct $174.99 (sale vs
  $199.99 list, Dell US Dark Side of the Moon category page,
  Offer ID K6YT7, Add to Cart, page-verified 2026-11-06; 4.6
  stars, 448 reviews; the Dell US product page 580-BBMZ agrees
  at $174.99 InStock; the feed brand_direct row still shows the
  $199.99 list); Newegg $294.99 (feed row — suspected; above
  list, color unstated, not page-verified). Excluded: the Best
  Buy Lunar Light $199.99 row (SKU 6571728, a different
  colorway); the AULA / CHERRY / YUNZII rows (different brands).
- Alienware Pro Wireless Gaming Headset, Dark Side of the Moon —
  identifiers PENDING: no MPN pinned (the 83XJY code in a
  distributor pricelist covers both colorways, so it is a family
  code, not a Dark Side code; Best Buy's BBY-AWProH-D is a
  Best Buy-specific model code). The only UPC candidate,
  884116469728, is stated on manuals.plus alone (reproducing the
  manual's spec table for ASIN B0DHWH425M, color unattributed),
  while Amazon's Lunar Light listing states 884116469759 — two
  colorways, two codes, neither corroborated by a second
  non-Amazon source, so identifiers stay empty per the DualSense
  precedent. Not copied: the Lunar Light UPC 884116469759; the
  AW725H Tri-Mode ($149.99) and AW920H ($109.99) — different
  Alienware headsets. Quotes (2): Dell direct $174.99 (sale vs
  $199.99 list, Dell US search-index read, Offer ID 9K2M1;
  techaeris Black Friday hub 2026-11-05 agrees at $174.99); Best
  Buy $199.99 (Dark Side of the Moon, Model BBY-AWProH-D, SKU
  6605023, save $30 off comp. value $229.99, search-index page
  read). The Meta feed today shows $229.99 list rows for both
  merchants and a $199.99 Dell row (N6YJD, Dark Side slug) — the
  feed lags the sale, so the page reads win per the Quill
  precedent; re-check after the Early Black Friday event ends
  Nov 8. Excluded: the mydex.shop $319.49 row (unknown merchant,
  seller_type 'other'); the Newegg $301.99 row (above list,
  color unstated); the Walmart $228.99 AW720H row (different
  model); the SteelSeries / Logitech / Turtle Beach rows sold on
  dell.com (different brands).
- Not added from the sweep (held for later batches, all current
  US models, no defect): S2725QS 27-inch 4K ~$279.99; S2725DSM
  27-inch QHD $189.99; S2725HSM 27-inch FHD $159.99; S2425HSM
  24-inch FHD $129.99; SE2426H 24-inch $89.99; S3225QC 32-inch 4K
  QD-OLED $620.41; UltraSharp U3225QE 32-inch 4K $1,099.99;
  AW3226DM 32-inch 240 Hz $299.99; AW2726DL 27-inch 280 Hz
  $229.99; AW3225DM 32-inch $249.99; AW2525HM 25-inch 320 Hz
  $249.99; AW2725DM 27-inch $269.99; AW2725QF 27-inch 4K
  dual-resolution $499.99; AW3426DWM 34-inch 240 Hz $399.99;
  AW3425DWM 34-inch $349.99; AW3926QW 39-inch 5K OLED $1,099.99;
  AW2725Q 27-inch 4K $799.99; AW720M $79.99; AW620M $86.99 sale;
  AW920K $159.99; AW510K $129.99; AW420K $99.99; AW725H $149.99;
  AW920H $109.99; AW520H $79.99; AW320M $69.99; Dell Pro 7 Webcam
  WB726; Dell Pro Thunderbolt 5 Smart Dock SD25TB5; Dell Premier
  Wireless ANC Headset WL7022 $299.99; Dell Pro Plus Wireless
  Speakerphone SL525. Not added (no clean pin): XPS 14 (2026),
  XPS 14 9440, Alienware 16 Aurora, XPS Desktop 8960, Alienware
  Aurora R16 — all configurable with no retailer-pinned base
  configuration (DECISIONS 015).
- Eval on the new snapshot: 125 models, 71 verified identifiers,
  5 with quotes, 12 total quotes, 0 identifier-matched, 12
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 120 → 125 / 69 → 71 for the continuous
  expansion; the pending set gains the 3 new pending keys:
  alienware-27-qd-oled-aw2726dm,
  alienware-pro-wireless-gaming-keyboard-dark-side-of-the-moon,
  alienware-pro-wireless-gaming-headset-dark-side-of-the-moon).

## 059 — 2026-11-06: Brand sweep — HP, Lenovo, ASUS + remaining Dell (candidates LIST-ONLY, DECISIONS 013/015/021)

- Read-only sweep, 2026-11-06 ~19:40–20:10 UTC / 11:40–12:10 PT (no
  cart, no sign-in, no purchase; no Meta Catalog CLI run, no Amazon
  anywhere). Sources: hp.com/us-en product and category pages
  (search-index reads, prices in JSON-LD), asus.com/us + rog.asus.com
  US store/category pages (search-index + one direct page read),
  lenovo.com/us (see the Lenovo caveat below — the US store would
  not surface in search; Lenovo prices below are corroborated from
  US press/retailer reads and are flagged where they are not
  lenovo.com-direct), and the Dell held-candidate list from BUILD_LOG
  058 (recorded earlier today, carried forward, not re-priced).
  Membership check: grep of price_agent/catalog.py finds zero HP,
  Lenovo or ASUS brand entries in the 125-model set (the only
  'HP'/'Lenovo'/'ASUS' strings are merchant mentions in other
  entries' notes), and no Dell model below duplicates the 5 Dell
  entries added in batch 20 (S3225QS, AW2726DM, Pro Mouse, Pro
  Keyboard, Pro Headset). No candidate below matches an existing
  model on name, MPN or UPC. Nothing was added to catalog.py.
- HP (hp.com/us-en — readable, prices in page JSON-LD):
  - OMEN 27s 27" FHD 240Hz gaming monitor, $389.99, InStock, MPN
    780G5AA#ABA.
  - OMEN 27k 27" UHD 144Hz gaming monitor, $370.32, InStock, MPN
    780G8AA#ABA.
  - HyperX OMEN OLED 27q 27" QHD 240Hz gaming monitor, $399.99,
    InStock, MPN CH0R2AA#ABA.
  - OMEN 27q G2 27" QHD 180Hz gaming monitor, $203.99, InStock,
    MPN AV4H6AA#ABA.
  - HP Series 3 Pro 27" FHD Monitor 327pf, $194.00, In Stock, MPN
    B0CG3UT#ABA.
  - HP E24mv G4 FHD Conferencing Monitor, $210.40, InStock, MPN
    169L0AA#ABA.
  - HP E27k G5 4K USB-C Monitor, $504.00, In Stock, MPN
    6N4C4AA#ABA.
  - HyperX Cloud III Gaming Headset, Black-Red, $99.99, MPN
    4P5M0AA (bundle listing + OMEN desktop accessory upsell agree).
  - HyperX Cloud III S Wireless, Black-Red, $179.99 (hp.com US
    headsets category page).
  - HyperX CloudX Flight 2 Wireless Gaming Headset, Black (Xbox),
    $139.99 (hp.com US headsets category page).
  - HyperX CloudX Gaming Headset, Black-Silver (Xbox), $59.99
    (hp.com US headsets category page).
  - HyperX Alloy Rise 75 Gaming Keyboard, $84.99 sale (was
    $169.99), MPN 7G7A4AA#ABA.
  - HyperX Pulsefire Haste 2 Pro Wireless Gaming Mouse, $119.99
    (hp.com US accessory upsell on OMEN laptop pages).
  - HyperX Pulsefire Haste 2 Wireless Gaming Mouse, Black, $89.99,
    MPN 6N0B0AA.
  - HyperX QuadCast 2 S USB Microphone, Black, $149.99 sale (was
    $199.99), MPN 9A273AA.
  - HP 920 Ergonomic Vertical Mouse, $68.99, InStock, MPN
    6H1A4AA#ABA.
  - HP 710 Rechargeable Silent Mouse, $79.99 (US list price from
    2023 reviews; US MPN not confirmed on hp.com/us — 6E6F1AA is
    the AU SKU, 6E6F2AA appears on an India listing — identifier
    stays open).
  - HP 960 4K Streaming Webcam, $219.99 list (2022 reviews; no
    current hp.com/us price read this sweep — stale, needs a
    fresh page read before any batch).
  - HP Series 3 27" FHD 327se (2025), ~$178.49, and HP E27u G4
    QHD, $343.98–$499.00 — observed only in third-party roundups,
    not on hp.com/us; prices NOT pinned, needs an hp.com read.
  - Excluded (HP): all OMEN / Victus / HP laptops and OMEN 35L
    desktops — configurable, no single pinnable base configuration
    (DECISIONS 015; e.g. OMEN 15t-ga000 from $1,249.99, OMEN
    35L GT16-0100t from $2,699.99); all HyperX bundles (Cloud II +
    Haste 2 + Alloy Core kit $129.00; Alloy Rise + Cloud III S +
    Saga Pro kit $286.00; Alloy Core + Pulsefire Fuse kit $78.99;
    Cloud II + Haste 2 kits $100.00; HP 920 + HP 960 bundle
    $144.73) — bundles, not standalone lines; HP 725 keyboard/
    mouse combo — bundle; HP printers (OfficeJet/LaserJet) — not
    swept in depth: no printer category exists in the 125-model
    set, so adding one needs a category decision first, not a
    silent batch addition; refurbished/clearance lines — none
    listed as candidates.
- Lenovo (lenovo.com/us — NOT readable this sweep, stated plainly):
  every search for the US store returned the India store
  (store.lenovo.com/in, INR prices) or non-US regional pages; no
  lenovo.com/us/en product page surfaced with a USD price, so no
  Lenovo price below is a lenovo.com-direct read. Candidates rest
  on US press/retailer corroboration and need a lenovo.com/us
  page read (live-browser takeover or a later indexed read) before
  any batch:
  - Lenovo Legion Tab Gen 5, 8.8", 12GB/256GB, Eclipse Black
    (ZAH20126US) — Lenovo direct $699.99 sale (was $899.99 list;
    launch $849, May 2026); B&H $799.99 (was $899.99), UPC
    199275342448. Single US configuration, so pinnable.
  - Lenovo Yoga Tab Plus Gen 2, 13", 12GB/256GB, Snapdragon 8
    Elite — Lenovo direct $799.99 sale (was $999.99 list); ships
    with Tab Pen Pro 2 + folio keyboard in the box (bundled
    accessories, not a multi-product bundle — flag at batch time).
  - Lenovo Yoga Tab Gen 2, 11.1" — Lenovo direct $599.99 sale
    (was $729.99 list).
  - Lenovo Tab Plus Gen 2, 12.1", 8GB/128GB (only NA config) —
    $399.99 at North-America launch, now $469.99 per PhoneArena
    2026-10-26 (price moved; re-check before any batch).
  - Lenovo Legion Go 2, 1TB — Lenovo US $1,999.99, but listed
    "available soon" / out of stock at Lenovo (Best Buy has
    stock); price has climbed twice from a $1,349.99 launch, so
    treat as volatile. The 32GB/2TB config at $3,081.99 is
    excluded (out of stock at Lenovo + 2x launch price).
  - Lenovo Legion R34w-30 34" Curved WQHD 180Hz monitor —
    Staples $453.29 (JSON-LD, LimitedAvailability); US MPN not
    confirmed.
  - Lenovo Legion Y25-25 24.5" FHD 240Hz monitor — $249.99 US
    (price-history trackers, Amazon-derived; list $369.99/$339.99
    conflicting) — needs a US retailer page read.
  - Lenovo Legion R27fc-30 27" FHD 280Hz curved monitor — $179
    US (Kotaku, Amazon-derived, was $239); US MPN 67B6GAC1US
    appears on AU/IN listings only (67B6GAC1AU / 67B6GAC1IN) —
    US code unconfirmed.
  - Lenovo Legion K500 RGB Mechanical Gaming Keyboard, US English
    (GY40T26478) — $63.99–$87.34 US (Amazon-derived $63.99;
    Compsource $87.34 InStock); 2019 line, still sold in the US.
  - Lenovo Legion M600 RGB Wireless Gaming Mouse (GY51C96033) —
    $123.49 US (Amazon-derived only) — needs a US retailer read.
  - ThinkVision P34WD-4v $699 / P27UL-40 $1,299 / T32UD-4v $899 —
    IFA 2026 launch prices, global rollout; US availability not
    confirmed — observed only, not pinned.
  - Legion 24-1r / 27-1r 280Hz monitors from $99 (July 2026
    launch) — US availability not confirmed — observed only.
  - Excluded (Lenovo): all ThinkPad / Yoga / Legion / IdeaPad
    laptops and Legion / ThinkCentre desktops — configurable, no
    single pinnable base configuration (DECISIONS 015); Legion
    MK2 keyboard — China-only, no US release (DECISIONS 021);
    Legion H500 Pro headset ($99.99, 2019 launch) — legacy line,
    no current US price found; Legion 27Q-20 monitor — China-only
    launch (¥1,149), global release unconfirmed.
- ASUS (asus.com/us + rog.asus.com — readable; ASUS Store prices
  shown on category pages, eShop operated by a reseller/distributor
  per ASUS's own note):
  - ROG Swift OLED PG27UCWM 27" 4K 240Hz, $1,199.00 (flagged
    Temporarily out of stock on one ROG listing).
  - ROG Swift OLED PG32UCWM 32" 4K 240Hz, $1,399.00 (also flagged
    Temporarily out of stock on one ROG listing).
  - ROG Swift OLED PG27AQDPR 27" QHD 500Hz, $899.00 (sale, save
    $170).
  - ROG Swift OLED PG32UCDM Gen3 (PG32UCDM3) 32" 4K 240Hz,
    $1,299.00.
  - ROG Swift OLED PG27UCDM 27" 4K 240Hz, $1,099.00.
  - ROG Strix OLED XG32UQDS 32" 4K 180Hz, $749.00.
  - ROG Swift OLED PG34WCDN 34" ultrawide, $1,299.00.
  - ROG Swift OLED PG32UCDMR 32", $1,299.00 — Out of Stock on the
    ASUS eShop page (Part No. 90LM0C00-B019B2); candidate with a
    stock caveat, not a clean pin.
  - ROG Delta II Gaming Headset, $185.99 (rog.asus.com JSON-LD,
    InStock).
  - ROG Delta Gaming Headset (USB-C), $149.99.
  - ROG Pelta Core Gaming Headset, $119.99.
  - ROG Pelta Gaming Headset, from $84.99 ($129.99 full price
    shown on the same listing — two prices, needs a page read to
    pin which tier is the base).
  - ROG Cetra Open Wireless Gaming Earbuds, $229.99.
  - ROG Kithara Gaming Headset, $259.99 sale (was $299.99).
  - ROG Gladius IV Ace Gaming Mouse, $169.99.
  - ROG Spatha X 65K Gaming Mouse, $179.99.
  - ROG Harpe II Ace Gaming Mouse, price not shown on the
    category-page read (name/specs only) — needs a page read.
  - ROG Harpe Mini Core Gaming Mouse, $69.99.
  - ROG Keris II Origin-KJP Gaming Mouse, price not shown on the
    category-page read — needs a page read.
  - ROG Azoth 96 HE Lite analog keyboard, $359.99.
  - ROG Azoth 96 HE analog keyboard, $308.99.
  - ROG Strix Morph 96 Wireless keyboard, $115.99 sale (was
    $139.99).
  - ROG Strix Scope II 96 RX Wireless keyboard, $132.99 sale (was
    $179.99).
  - ROG Falchion Ace 75 HE keyboard, from $177.99 (was $219.99).
  - Excluded (ASUS): all Zenbook / Vivobook / ROG / TUF laptops
    and desktops — configurable, no single pinnable base
    configuration (DECISIONS 015); ROG Azoth Extreme Edition 20
    keyboard ($599.99) and ROG Harpe II Extreme Edition 20 mouse
    ($259.99) — limited 20th-anniversary editions, not mainstream
    lines; ROG Gjallar Gaming Soundbar $599.99 — soundbar, no
    soundbar category in the set (same category-decision caveat as
    HP printers); mouse pads (Scabbard/Sheath/Hone, $35.99–
    $89.99) — accessories, not a set category; phones (Zenfone)
    — out of scope per the iPhone precedent (DECISIONS 006/013);
    ASUS routers — not swept (no router category in the set).
  - Identifier note (ASUS): no MPN/UPC surfaced on the ASUS
    category pages read; the one part number seen is PG32UCDMR
    90LM0C00-B019B2. ASUS identifiers will need per-model page
    reads at batch time — 0 of ~24 ASUS candidates carry an
    identifier from this sweep.
- Dell, remaining (carried forward from BUILD_LOG 058, recorded
  2026-11-06, not re-priced): S2725QS 27" 4K ~$279.99; S2725DSM
  27" QHD $189.99; S2725HSM 27" FHD $159.99; S2425HSM 24" FHD
  $129.99; SE2426H 24" $89.99; S3225QC 32" 4K QD-OLED $620.41;
  UltraSharp U3225QE 32" 4K $1,099.99; AW3226DM 32" 240Hz
  $299.99; AW2726DL 27" 280Hz $229.99; AW3225DM 32" $249.99;
  AW2525HM 25" 320Hz $249.99; AW2725DM 27" $269.99; AW2725QF 27"
  4K dual-resolution $499.99; AW3426DWM 34" 240Hz $399.99;
  AW3425DWM 34" $349.99; AW3926QW 39" 5K OLED $1,099.99;
  AW2725Q 27" 4K $799.99; AW720M Tri-Mode Mouse $79.99; AW620M
  Wireless Mouse $86.99 sale; AW920K Tri-Mode Keyboard $159.99;
  AW510K Low Profile Keyboard $129.99; AW420K Tenkeyless Keyboard
  $99.99; AW725H Tri-Mode Headset $149.99; AW920H Tri-Mode
  Headset $109.99; AW520H Wired Headset $79.99; AW320M Wired
  Mouse $69.99; Dell Pro 7 Webcam WB726; Dell Pro Thunderbolt 5
  Smart Dock SD25TB5; Dell Premier Wireless ANC Headset WL7022
  $299.99; Dell Pro Plus Wireless Speakerphone SL525. Excluded
  (Dell, unchanged from 058): XPS 14 (2026), XPS 14 9440,
  Alienware 16 Aurora, XPS Desktop 8960, Alienware Aurora R16 —
  configurable, no retailer-pinned base configuration
  (DECISIONS 015); Alienware 16 Aurora featured config also Sold
  Out.
- Pool assessment: yes — comfortably big enough for 25 more models
  (batches 21–25). Cleanest, best-evidenced pool is HP (~17
  candidates with hp.com/us prices + MPNs) + ASUS (~24 candidates,
  prices confirmed but identifiers open) + Dell held list (~30
  candidates from 058). Lenovo is the thin leg: ~10 candidates,
  none with a lenovo.com/us-direct price this sweep, and two of
  the strongest (Legion Tab Gen 5, Yoga Tab Plus Gen 2) need a
  lenovo.com/us page read before a batch. Recommended batch order:
  HP monitors/accessories first, then ASUS monitors/headsets,
  then Dell held monitors/accessories, with Lenovo tablets held
  until the US store can be read. No catalog, DECISIONS,
  CHANGELOG, test or snapshot file was touched.

## 060 — 2026-11-06: Expansion batch 21 — 125 → 130 models (DECISIONS 043)

- HP official US store verification (hp.com/us-en + hyperx.com US,
  read-only, 2026-11-06 ~19:43–19:50 UTC / 11:43–11:50 PT): all
  five HP US product pages return full JSON-LD offers, InStock, at
  the sweep prices — OMEN 27s $389.99 (780G5AA#ABA), Cloud III
  Black-Red $99.99 (Product # 727A9AA), HP 920 $68.99
  (6H1A4AA#ABA), OMEN 27q G2 $203.99 (AV4H6AA#ABA), Alloy Rise 75
  $84.99 (hyperx.com, single variant Black / US Layout / HyperX
  Red - Linear, wired, Available). HP laptops and desktops are
  configurable: no laptop or desktop was added (DECISIONS 015).
  Feed shelf observed across the 5 Meta Catalog runs (100 rows):
  27s HP $389.99 brand_direct (hp.com + hyperx.com rows) /
  Distritech $217.49 / Newegg $309; Cloud III HP $99.99
  brand_direct for every colorway (Black-Red, Black, White,
  White/Pink, Black/Blue) / Best Buy Black-Blue $99.99 / Staples
  Black/Red 727A9AA $104.59 / thinkedu Black 727A8AA $99.99 /
  Newegg $159.69 (color unstated); HP 920 HP $114.99 list / $68.99
  sale brand_direct / Best Buy $68.99 sale (SKU 12714516) / HP 925
  $114 list / $68 sale (different, business model) / tecisoft
  $298.65 / tech-ment $167.99; 27q G2 HP $339.99 list / $203.99
  sale brand_direct / Newegg $218.99 (AV4H6AA) / Micro Center
  $169.99 marketplace / Newegg $553.98; Alloy Rise 75 HyperX
  $84.99 brand_direct / Target $84.99 sale / Best Buy $84.99 sale
  (SKU 11006248) / Newegg $169.99 list / Newegg $281.98 (second,
  unconfirmed listing).
- Membership check (against the 125-model set, by name, MPN and
  UPC): grep finds zero 'HP', 'HyperX' or 'OMEN' brand entries in
  price_agent/catalog.py — the only 'HP' strings are merchant
  mentions in other entries' notes, and the '920' hits are
  Logitech part numbers (920-011559, 920-010475), so no name, MPN
  or UPC overlap for any of the 5 picked models. OMEN 27s
  (780G5AA#ABA): no match — the set had no HP monitor at all.
  Cloud III (727A9AA): no match — distinct from the set's Sony,
  Bose, JBL, Razer and Corsair headsets. HP 920 (6H1A4AA#ABA / UPC
  197029640277): no match — the set's mice are Logitech, Razer,
  Corsair and Alienware. OMEN 27q G2 (AV4H6AA#ABA): no match —
  distinct from the 27s (different resolution/refresh) and from
  the OMEN 27q (780H4AA, older 165 Hz model, not in the set).
  Alloy Rise 75 (7G7A4AA#ABA): no match — distinct from the set's
  Logitech, Keychron, Razer, Corsair and Alienware boards.
- Per-model record (all 5 added; identifiers, quotes, pending):
- HP OMEN 27s FHD 240Hz Gaming Monitor, Black (780G5AA#ABA) —
  identifiers PENDING: MPN confirmed (HP US page), but the US UPC
  is single-source only — the HP datasheet (1WorldSync syndication
  + the same document mirrored on Etilize) lists UPC/EAN (ABA)
  197029615442 for P/N 780G5AA#ABA, and no second independent
  non-Amazon source states it (B&H lists the 780G5AA#ABA page with
  no UPC and marks it Discontinued at $349.99; Amazon also states
  197029615442 but Amazon never corroborates), so identifiers stay
  empty per the strict two-source rule. Not copied: 197029615466
  (the ABB regional code); the OMEN 27 (165 Hz, Z4D33AA) and OMEN
  27q/27qs lines (different models). Quotes (2): HP direct $389.99
  (InStock, page JSON-LD read); Newegg $309 (feed
  authorized_retailer row — suspected; color unstated, not
  page-verified). Excluded: the Distritech $217.49 row (44% below
  the HP list, not page-verified, unconfirmed outlier); the OMEN
  27q G2 $553.98 row in the same feed run (different model).
- HyperX Cloud III Gaming Headset, Black-Red (727A9AA) —
  identifiers PENDING: MPN confirmed (HP US page + Staples feed
  row agree), but the only UPC found, 197029008237, is stated on
  Amazon listings only (Amazon.com/.ca/.in, ASIN B0C3BV19Q3) — and
  those same listings also carry a second, conflicting code
  740617255522 — so identifiers stay empty per the DualSense
  precedent. Correction vs sweep 059: the Black-Red MPN is 727A9AA
  on the HP US product page, not 4P5M0AA (bundle/upsell code);
  4P5M0AA was not recorded. Not copied: 727A8AA (Black), BS7C1AA
  (White), DF7F0AA (Black/Lavender) — different colorways at the
  same $99.99; the Cloud III Wireless / Cloud III S Wireless
  (different, wireless models). Quotes (3): HP direct $99.99
  (InStock, page JSON-LD read); Staples $104.59 (Black/Red 727A9AA,
  feed row — suspected; not page-verified); Newegg $159.69 (feed
  row — suspected; color unstated, above list, not
  page-verified). Excluded: the Best Buy Black-Blue $99.99 row (a
  different colorway); the Cloud III bundle rows ($179.99/$199.99,
  bundles, not standalone).
- HP 920 Ergonomic Vertical Mouse, Black (6H1A4AA#ABA) —
  identifiers VERIFIED: UPC 197029640277, agreed by the HP
  datasheet for the 920 Ergonomic Wireless Mouse (Product number
  6H1A4AA; UPC number (ABA) 197029640277) and the eBay US product
  catalog (item 156358903729, MPN 6H1A4AA#ABA, UPC 197029640277);
  Amazon was not used as corroboration (S3225QS precedent:
  datasheet + eBay). Not copied: 196548939633 (the ABB/EMEA code);
  the HP 925 Ergonomic Vertical Mouse (different, business model)
  and the HP 710 Rechargeable Silent Mouse ($79.99) — different
  mice. Quotes (2): HP direct $68.99 (sale vs $114.99 list,
  InStock, page JSON-LD read; wireless 2.4 GHz + Bluetooth 5.3,
  detachable wrist rest, 6 buttons, up to 4000 dpi); Best Buy
  $68.99 (sale vs $114.99 list, SKU 12714516, feed row —
  suspected; the feed title says 'Wired' but the HP US page specs
  the mouse as wireless, so the title is a feed mislabel, not a
  second variant; not page-verified). Excluded: the tecisoft
  $298.65 and tech-ment $167.99 rows (unconfirmed resellers, above
  list); the HP 925 rows (different model).
- HP OMEN 27q G2 QHD 180Hz Gaming Monitor, Black (AV4H6AA#ABA) —
  identifiers PENDING: MPN confirmed (HP US page + Harvey Norman
  UK + DirectDial agree), but no US UPC surfaced — the HP
  datasheet lists UPC codes for #A2N (198701661184), #ABB
  (198701661221), #ABT, #ABU, #ABV, #ACQ, #UUG and #UUZ, and the
  (ABA) slot is absent, so identifiers stay empty per the
  DualSense precedent. Not copied: 198701661221 (the ABB regional
  code); the OMEN 27qs G2 280 Hz (AW3V0AA#ABA, different, faster
  panel) and the OMEN 27q (780H4AA, older 165 Hz model) —
  different monitors. Quotes (2): HP direct $203.99 (sale vs
  $339.99 list, InStock, page JSON-LD read); Newegg $218.99
  (AV4H6AA in the title, feed row — suspected; not
  page-verified). Excluded: the Micro Center $169.99 shop.app row
  (new_item_marketplace, DECISIONS 021); the Newegg $553.98 row
  (same model name at 2.7x the direct price, unconfirmed listing).
- HyperX Alloy Rise 75 Mechanical Gaming Keyboard, Black, US
  Layout, HyperX Red - Linear, wired (7G7A4AA#ABA) — identifiers
  PENDING: MPN confirmed (HP US page + HyperX feed spec row
  agree), but the US UPC is single-source only — the HP leaflet
  (mirrored on expert.de) lists HP GTIN (ABA) 197192334096, and no
  second independent non-Amazon source states it, so identifiers
  stay empty per the strict two-source rule. Not copied: the Alloy
  Rise 75 Wireless (different, wireless model, up to 1500-hour
  battery) and the Alloy Rise Top Plates (accessory, $49.99) —
  different products. Quotes (4): HyperX direct $84.99 (InStock,
  hyperx.com US store page read — the only variant listed); Best
  Buy $84.99 (sale vs $169.99 list, SKU 11006248, feed row —
  suspected; not page-verified); Target $84.99 (sale vs $169.99
  list, feed row — suspected; not page-verified); Newegg $169.99
  (feed row — the list price; not page-verified). Excluded: the
  Newegg $281.98 row (second, unconfirmed listing).
- Not added from the sweep (held for later batches, all current
  US models, no defect): OMEN 27k $370.32; OMEN OLED 27q $399.99;
  Series 3 Pro 327pf $194.00; E24mv G4 $210.40; E27k G5 $504.00;
  Cloud III S Wireless $179.99; CloudX Flight 2 $139.99; CloudX
  $59.99; Pulsefire Haste 2 Pro $119.99; Pulsefire Haste 2 Wireless
  $89.99; QuadCast 2 S $149.99. Not added (no clean pin): all OMEN
  / Victus / HP laptops and OMEN 35L desktops — configurable with
  no retailer-pinned base configuration (DECISIONS 015); all
  HyperX bundles — bundles, not standalone lines.
- Eval on the new snapshot: 130 models, 72 verified identifiers,
  5 with quotes, 13 total quotes, 0 identifier-matched, 13
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 125 → 130 / 71 → 72 for the continuous
  expansion; the pending set gains the 4 new pending keys:
  hp-omen-27s-black, hyperx-cloud-iii-black-red,
  hp-omen-27q-g2-black, hyperx-alloy-rise-75-black).

## 061 — 2026-11-06: Expansion batch 22 — 130 → 135 models (DECISIONS 044)

- HP official US store verification (hp.com/us-en + hyperx.com US,
  read-only, 2026-11-06 ~19:49–19:51 UTC / 11:49–11:51 PT): all
  five HP US product pages return full JSON-LD offers, InStock, at
  the sweep prices — OMEN 27k $370.32 (780G8AA#ABA), OMEN OLED 27q
  $399.99 (CH0R2AA#ABA), Cloud III S Wireless Black-Red $179.99
  (Product # A59Z0AA), Pulsefire Haste 2 Pro $119.99 (Product #
  A1KY5AA, Slate grey), QuadCast 2 S $149.99 (Product # 9A273AA,
  Black). The QuadCast 2 S $149.99 was confirmed on the fresh page
  read: a 5-day-old search-index read showing $159.99 was stale
  and was not used. HP laptops and desktops are configurable: no
  laptop or desktop was added (DECISIONS 015). Feed shelf observed
  across the 5 Meta Catalog runs (100 rows): 27k HP brand_direct
  absent / Newegg $609.99; OLED 27q HyperX $399.99 brand_direct
  (hyperx.com) / HP $399.99 sale brand_direct (hp.com) / Best Buy
  $379.99 (SKU 6669985) / mydex.shop $822.69 (other); Cloud III S
  Wireless HP $179.99 brand_direct for every colorway (Black-Red,
  Black, White, Lavender, Black/Blue, White/Pink) / Target $129.99
  (color unstated) / Best Buy $179.99 Black/Sci-Fi Blue Special
  Edition (SKU 6687475, different colorway) / Newegg $170.99
  Black-Red / Ayoub $145 Black/Red A59Z0AA / buyitsolutions
  $165.23 Black/Red / Newegg $197.99 / $250.69 / $216; Haste 2 Pro
  HyperX $119.99 brand_direct (hyperx.com, Slate Gray) / HP
  $119.99 brand_direct (hp.com) / Best Buy $99.99 (SKU 6626287) /
  Newegg $201.98; QuadCast 2 S HyperX $149.99 brand_direct
  (hyperx.com) / Newegg $223.99 (Barrow) / $329.98 / Mister Spex
  $180 drop_shipper.
- Membership check (against the 130-model set, by name, MPN and
  UPC): grep of price_agent/catalog.py finds zero matches for
  omen-27k, omen-oled-27q, cloud-iii-s, pulsefire-haste-2-pro,
  quadcast-2-s, 780G8AA, CH0R2AA or 9A273AA. OMEN 27k
  (780G8AA#ABA): no match — distinct from the OMEN 27s (FHD 240
  Hz), the OMEN 27q G2 (QHD 180 Hz) and the OMEN 27q (older 165
  Hz, not in the set). OMEN OLED 27q (CH0R2AA#ABA): no match —
  the set had no OLED monitor at all. Cloud III S Wireless
  (A59Z0AA / UPC 198415435569): no match — distinct from the
  Cloud III wired (727A9AA, already in the set) and from the
  Cloud III Wireless (older model, not in the set). Pulsefire
  Haste 2 Pro (A1KY5AA): no match — the set had no HyperX mouse
  at all. QuadCast 2 S (9A273AA): no match — the set had no
  microphone at all (new category, decided in DECISIONS 044).
- Per-model record (all 5 added; identifiers, quotes, pending):
- HP OMEN 27k UHD 144Hz Gaming Monitor, Black (780G8AA#ABA) —
  identifiers PENDING: MPN confirmed (HP US page), but the HP
  datasheet (1WorldSync) lists UPC codes only for #ABB
  (197029615961) and #ABU (197029615992) — the (ABA) slot is
  absent, so no US UPC surfaced; identifiers stay empty per the
  DualSense precedent. Not copied: 197029615961 (ABB) and
  197029615992 (ABU); the OMEN 27qs G2 280 Hz (AW3V0AA#ABA,
  different, faster panel) and the OMEN 27q G2 (already in the
  set). Quotes (1): HP direct $370.32 (InStock, page JSON-LD
  read; 4K UHD 3840x2160 IPS 144 Hz 1ms GtG, G-SYNC compatible,
  DisplayHDR 400, KVM switch). Excluded: the Newegg $609.99 row
  (65% above the HP direct price, unconfirmed outlier,
  Distritech precedent).
- HyperX OMEN OLED 27q QHD 240Hz Gaming Monitor, Black
  (CH0R2AA#ABA) — identifiers PENDING: MPN confirmed (HP US page
  + Best Buy agree), but the UPC is conflicted — the HP datasheet
  (1WorldSync) states P/N CH0R2AA, UPC 199642944442, while Amazon
  states UPC 199642944428 for CH0R2AA#ABA, and no second
  non-Amazon source states either code, so identifiers stay empty
  per the DualSense precedent; neither code was recorded. Not
  copied: 199642944442 / 199642944428; the OMEN OLED 34
  (different, 34-inch) and the OMEN 27q G3 (different, IPS 240
  Hz). Quotes (3): HP direct $399.99 (sale vs $499.99 list,
  InStock, page JSON-LD read; QD-OLED 240 Hz 0.03ms GtG, G-SYNC,
  HyperX OLED Core Protect); HyperX direct $399.99 (feed
  brand_direct row — suspected; not page-verified); Best Buy
  $379.99 (Model CH0R2AA, SKU 6669985, feed authorized_retailer
  row — suspected; not page-verified). Excluded: the mydex.shop
  $822.69 row (seller_type other, DECISIONS 021).
- HyperX Cloud III S Wireless Gaming Headset, Black-Red (A59Z0AA)
  — identifiers VERIFIED: UPC 198415435569, agreed by the PBTech
  retailer listing (Manufacturer Part No A59Z0AA, UPC
  198415435569, Black-Red) and the trippodo spec database (EAN13
  0198415435569, the same code in GTIN-13 form, for A59Z0AA
  Black-Red); the HP datasheet for this model states the MPN
  A59Z0AA but no UPC, so it was not counted as a second source.
  Amazon was not used as corroboration. Not copied: A59YZAA
  (Black), AX6G1AA (White), DF7E9AA (Black/Blue), White/Pink —
  different colorways at the same $179.99; the Cloud III Wireless
  (different, older model, $99.99 sale) and the Cloud III wired
  (already in the set). Quotes (4): HP direct $179.99 (InStock,
  page JSON-LD read; wireless 2.4 GHz + Bluetooth 5.3 + Instant
  Pair, 53 mm angled drivers, up to 120-hour battery, DTS
  Headphone:X); Best Buy $129.99 (Model A59Z0AA, SKU 6618287,
  Red/Black, Best Buy page text read via search index 2026-11-06
  — sale price); Target $129.99 (feed row — suspected; color
  unstated, not page-verified); Newegg $170.99 Black-Red (feed
  row — suspected; not page-verified). Excluded: the Ayoub $145
  row (overseas seller, DECISIONS 021), the buyitsolutions
  $165.23 row (unconfirmed reseller), the Newegg $197.99 /
  $250.69 / $216 rows (above list, unconfirmed), the Best Buy
  $179.99 Black/Sci-Fi Blue Special Edition row (different
  colorway) and all HyperX bundle rows.
- HyperX Pulsefire Haste 2 Pro 4K Wireless Gaming Mouse, Slate
  Grey (A1KY5AA) — identifiers PENDING: MPN confirmed (HP US page
  + HyperX feed agree), but the UPC is single-source only —
  Currys Business UK lists EAN 198122802432 for A1KY5AA, and no
  second independent source states it (no UPC surfaced in the HP
  datasheet copies read), so identifiers stay empty per the strict
  two-source rule. Not copied: 198122802432 (single-source); the
  Pulsefire Haste 2 S Navy/Silver (different, S model), the
  Pulsefire Haste 2 Wireless Black (6N0B0AA, different, $89.99)
  and the Pulsefire Saga Pro (different mouse). Quotes (3): HP
  direct $119.99 (InStock, page JSON-LD read; true 4 kHz wireless
  polling, 61 g, HyperX 26K sensor, up to 90-hour battery,
  Instant Pair); HyperX direct $119.99 (feed brand_direct row —
  suspected; not page-verified); Best Buy $99.99 (Slate Grey, SKU
  6626287, feed row — suspected; not page-verified). Excluded: the
  Newegg $201.98 row (above list, unconfirmed) and all HyperX
  bundle rows.
- HyperX QuadCast 2 S USB Microphone, Black (9A273AA) —
  identifiers PENDING: MPN confirmed (HP US page), but the UPC is
  single-non-Amazon-source only — the HP user manual (via
  manuals.plus) states UPC 197961186741 for 9A273AA, and every
  other source stating it is Amazon (.com/.ca/.in/.ie), which
  never corroborates, so identifiers stay empty per the strict
  two-source rule. Not copied: 197961186741 (manual-only); the
  QuadCast 2 Black (872V1AA, different, $149.99, red-only
  lighting, 24-bit/96 kHz) and QuadCast 2 Frost ($129.99) —
  different mics; the QuadCast S (4P5P7AA, older model). Quotes
  (2): HP direct $149.99 (sale vs $199.99 list, InStock, page
  JSON-LD read; 32-bit/192 kHz, 100+ aRGB LEDs, tap-to-mute,
  multifunction knob); HyperX direct $149.99 (feed brand_direct
  row — suspected; not page-verified). Excluded: the Newegg
  $223.99 / $329.98 rows (above list, unconfirmed; the $223.99
  row carries third-party brand Barrow) and the Mister Spex $180
  drop_shipper row (DECISIONS 021), plus all HyperX bundle rows.
- Not added from the sweep (held for later batches, all current
  US models, no defect): Series 3 Pro 327pf $194.00; E24mv G4
  $210.40; E27k G5 $504.00; CloudX Flight 2 $139.99; CloudX
  $59.99; Pulsefire Haste 2 Wireless $89.99. Not added (no clean
  pin): all OMEN / Victus / HP laptops and OMEN 35L desktops —
  configurable with no retailer-pinned base configuration
  (DECISIONS 015); all HyperX bundles — bundles, not standalone
  lines.
- Eval on the new snapshot: 135 models, 73 verified identifiers,
  5 with quotes, 13 total quotes, 0 identifier-matched, 13
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 130 → 135 / 72 → 73 for the continuous
  expansion; the pending set gains the 4 new pending keys:
  hp-omen-27k-black, hyperx-omen-oled-27q-black,
  hyperx-pulsefire-haste-2-pro-slate-grey,
  hyperx-quadcast-2-s-black).

## 062 — 2026-11-06: Expansion batch 23 — 135 → 140 models (DECISIONS 045)

- ASUS official US store verification (asus.com/us + rog.asus.com
  US store, eshop.asus.com/us, read-only, 2026-11-06 ~19:54–20:00
  UTC / 11:54–12:00 PT): PG27UCWM $1,199.00 (ROG US monitors
  category page, Temporarily out of stock); Delta II Black $185.99
  InStock (ASUS eShop USA page read fresh, Product Name A701 ROG
  DELTA II/BLK, Part Number 90YH03W0-BHAA03, Color Black);
  Gladius IV Ace $169.99 (ROG US product page JSON-LD, OutOfStock
  at direct; Best Buy page read fresh, InStock, Model P729 ROG
  GLADIUS IV ACE/BLK, SKU 6690126, Sold by Best Buy); Azoth 96 HE
  $359.99 InStock (ASUS eShop USA Open Graph read, Product Name
  M901 ROG AZOTH 96 HE/BLK/HFXV2/CA/PBT, Part Number
  90MP040H-BKAA20); Cetra Open Wireless $229.99 (ASUS eShop USA
  page read via search index, Product Name O701 ROG CETRA OPEN
  WIRELESS/BLK, Part Number 90YH0450-BTAA00). ASUS laptops and
  desktops are configurable: no laptop or desktop was added
  (DECISIONS 015). Feed shelf observed across the 5 Meta Catalog
  runs (100 rows): PG27UCWM ROG $1,699 brand_direct (ca-en, CAD,
  non-US) / Newegg $1,199.99 authorized_retailer; Delta II ASUS
  $229.99 brand_direct (shop.asus.com/us, BHAA10 White) / ASUS
  $229.99 seller_type unstated (shop.asus.com/us, BHAA03 list) /
  ROG $177.99 brand_direct (eshop.asus.com/us, BHAA03 — stale) /
  Delta II KJP $269.99 brand_direct / Target $199.99 sale
  authorized_retailer / andromedainsights.com $219.99 brand_direct
  (unconfirmed reseller); Gladius IV Ace Best Buy $169.99
  authorized_retailer / AliExpress $271.08 (overseas marketplace);
  Azoth 96 HE ROG $359.99 brand_direct (rog.asus.com spec page) /
  ROG $359.99 brand_direct (eshop.asus.com/us) / ASUS $359.99
  brand_direct (shop.asus.com/us) / Target $339.99 sale ($399.99
  reg) authorized_retailer / Newegg $359.99 authorized_retailer /
  ROG $305.99 sale brand_direct (rog.asus.com helpdesk page —
  stale/unclear) / Azoth 96 HE Lite $359.99 brand_direct
  (different model); Cetra Open Wireless ASUS $229.99 brand_direct
  (shop.asus.com/us) / Best Buy $229.99 authorized_retailer /
  Walmart $229.99 authorized_retailer (sold-by unconfirmed) /
  Newegg WUQ $390.99 authorized_retailer / 961souq $325 sale ($399
  list) authorized_retailer (overseas) / ROG $339.99 brand_direct
  (ca-en, CAD, non-US).
- Membership check (against the 135-model set, by name, MPN and
  UPC): grep of price_agent/catalog.py finds zero matches for
  asus, rog-swift-oled-pg27ucwm, rog-delta-ii, rog-gladius-iv-ace,
  rog-azoth-96-he, rog-cetra-open-wireless, 90YH03W0, 90MP040H,
  90YH0450, 199291335226, 199291008571, 199291232747 or
  199291232754 — the set had no ASUS brand entry at all (the only
  prior 'ASUS' strings are none; the sweep 059 check at 125 models
  found the same). PG27UCWM: no match — distinct from the
  PG27UCDM (QD-OLED, $1,099) and PG32UCWM (32-inch, $1,399).
  Delta II (90YH03W0-BHAA03): no match — the set had no ASUS
  headset at all. Gladius IV Ace (P729 ROG GLADIUS IV ACE/BLK):
  no match — the set had no ASUS mouse at all. Azoth 96 HE
  (90MP040H-BKAA20): no match — the set had no ASUS keyboard at
  all. Cetra Open Wireless (90YH0450-BTAA00): no match — the set
  had no ASUS earbuds at all.
- Per-model record (all 5 added; identifiers, quotes, pending):
- ASUS ROG Swift OLED PG27UCWM 27-inch 4K 240Hz Gaming Monitor,
  Black (single colorway) — identifiers PENDING: UPC 199291335226
  is B&H-only (page read fresh 2026-11-06 states it); Scan UK
  lists GTIN 4711636505857 for the EU listing, a different
  regional code, not a corroboration; no ASUS part number (90LM…)
  surfaced for the US listing, so identifiers stay empty per the
  strict two-source rule. Not copied: 199291335226
  (single-source); 4711636505857 (EU GTIN); the PG32UCWM 32-inch
  ($1,399) and PG27UCDM ($1,099, QD-OLED) — different monitors.
  Quotes (3): ASUS $1,199.00 (ROG US category page read,
  Temporarily out of stock — price verified; 26.5-inch Tandem RGB
  OLED, dual mode 4K@240Hz / FHD@480Hz, TrueBlack Glossy, DP
  2.1a, USB-C 90W); B&H $1,199.00 (page read fresh, "New Item -
  Coming Soon", OutOfStock); Newegg $1,199.99 (feed
  authorized_retailer row — suspected; stock not confirmed on the
  page read). Excluded: the rog.asus.com/ca-en $1,699 row (CAD,
  non-US, DECISIONS 021). Stock caveat: temporarily out of stock
  at ROG US and coming soon at B&H — added per the PS5 Pro
  precedent (batch 3); re-check stock next refresh.
- ASUS ROG Delta II Wireless Gaming Headset, Black
  (90YH03W0-BHAA03) — identifiers PENDING: MPN confirmed (ASUS
  eShop USA page), but no US UPC surfaced — the EAN 4711387604847
  stated by Overclockers UK and itworkup.co.za is for
  90YH03W0-BHUA00 (the UK Black part number), not the US BHAA03,
  so it was not carried across regions per the strict two-source
  rule. Not copied: 4711387604847 (UK part); 90YH03W0-BHAA10
  (Moonlight White, CA $339.99 CAD — different colorway);
  90YH04C0-BHAA10 (Delta II KJP limited edition, $269.99 —
  different headset). Quotes (3): ASUS eShop $185.99 (InStock,
  page read fresh; tri-mode BT/2.4GHz/3.5mm, 50 mm
  titanium-plated drivers, up to 110-hour battery, 318 g); Target
  $199.99 Black (feed authorized_retailer row — suspected; not
  page-verified); ASUS shop $229.99 list (feed row for the same
  part, seller_type unstated — suspected; list price). Excluded:
  the eShop feed row at $177.99 (stale — the fresh page read shows
  $185.99) and the pricehistory.app $177.99 figure
  (Amazon-derived; Amazon never corroborates), plus the
  andromedainsights.com $219.99 row (unconfirmed reseller).
- ASUS ROG Gladius IV Ace Wireless Gaming Mouse, Black (P729 ROG
  GLADIUS IV ACE/BLK) — identifiers PENDING: no MPN in 90MP…
  form and no UPC surfaced for this model in any source read
  (launched 2026-10-30; B&H carries no listing yet), so
  identifiers stay empty per the strict two-source rule. Not
  copied: nothing — no candidate code surfaced. Not the Gladius
  III (different mouse) or the Harpe II Ace ($150.99, different
  mouse). Quotes (2): Best Buy $169.99 (InStock, page read fresh,
  Model P729 ROG GLADIUS IV ACE/BLK, SKU 6690126, Sold by Best
  Buy; 56 g, AimPoint Pro 65K sensor, SpeedNova 8K Gen II,
  customizable weight); ASUS $169.99 (ROG US product page JSON-LD
  read — price verified, Availability OutOfStock at direct).
  Excluded: the AliExpress $271.08 row (overseas marketplace,
  DECISIONS 021).
- ASUS ROG Azoth 96 HE Wireless Gaming Keyboard, Black
  (90MP040H-BKAA20) — identifiers PENDING: MPN confirmed (ASUS
  eShop USA page), but the only UPC surfaced, 199291008571, is
  stated on Amazon only (for M901 ROG AZOTH 96 HE/BLK/HFXV2/
  CA/ABS — note ABS keycaps vs the eShop's PBT), and Amazon never
  corroborates, so identifiers stay empty per the strict
  two-source rule. Not copied: 199291008571 (Amazon-only);
  4711636009126 (EAN for 90MP040H-BKDA20, the QWERTZ EU part) and
  4711636009201 (barcode for 90MP040H-BKUA20, the UK part) —
  different regional parts. Not the Azoth 96 HE Lite
  (90MP048H-BKAA00, different keyboard, also $359.99) or the
  Azoth Extreme ($499.99). Quotes (3): ASUS eShop $359.99
  (InStock, Open Graph read; HFX V2 magnetic switches, SpeedNova
  8K, OLED touchscreen); Newegg $359.99 (feed authorized_retailer
  row — suspected; not page-verified); Target $339.99 sale (feed
  authorized_retailer row — suspected; Target's $399.99 reg
  conflicts with the ASUS $359.99 list). Excluded: the $305.99
  sale row on a rog.asus.com helpdesk page (stale/unclear). The
  sweep's $308.99 is superseded — the fresh eShop read, the feed
  and Newegg all agree on $359.99.
- ASUS ROG Cetra Open Wireless Gaming Earbuds, Black
  (90YH0450-BTAA00) — identifiers PENDING: the UPC is a genuine
  conflict, not a verification — PBTech (NZ retailer) and the
  LittleBit datasheet agree on UPC 199291232747 for
  90YH0450-BTUA00 (the non-US part), while Amazon states UPC
  199291232754 for the same US model name (O701 ROG CETRA OPEN
  WIRELESS/BLK); neither code was recorded, per the DualSense
  precedent and the strict two-source rule (no US source ties a
  UPC to the US part BTAA00). Not copied: 199291232747 (non-US
  part) or 199291232754 (Amazon-only, conflicting);
  90YH0450-BTUA00 (non-US part). Not the Cetra True Wireless
  SpeedNova (different earbuds, $199.99). Quotes (2): ASUS eShop
  $229.99 (page read via search index; dual-mode BT + SpeedNova
  2.4 GHz, 14.2 mm DLC drivers, open-ear, 16-hour battery +
  48-hour case); Best Buy $229.99 (feed authorized_retailer row +
  page text read via search index, Model O701 ROG CETRA OPEN
  WRLS/BLK, SKU 6668329, Sold by Best Buy — suspected; not freshly
  page-verified). Excluded: the Walmart $229.99 feed row (sold-by
  unconfirmed — marketplace risk, DECISIONS 021), the Newegg WUQ
  $390.99 row (third-party brand, above list), the 961souq
  $325/$399 rows (overseas), the rog.asus.com/ca-en $339.99 CAD
  row (non-US).
- Not added from the sweep (held for later batches, all current
  US models, no defect): PG32UCWM $1,399; PG27AQDPR $899 sale;
  PG32UCDM Gen3 $1,299; PG27UCDM $1,099; XG32UQDS $749; PG34WCDN
  $1,299; Delta $149.99; Pelta Core $119.99; Kithara $259.99 sale;
  Spatha X 65K $179.99; Harpe Mini Core $69.99; Azoth 96 HE Lite
  $359.99; Strix Morph 96 $115.99 sale; Strix Scope II 96 RX
  $132.99 sale; Falchion Ace 75 HE from $177.99. Not added (no
  clean pin): all ASUS laptops and desktops — configurable with no
  retailer-pinned base configuration (DECISIONS 015); Azoth
  Extreme Edition 20 keyboard ($599.99) and Harpe II Extreme
  Edition 20 mouse ($259.99) — limited 20th-anniversary editions,
  not mainstream lines; Gjallar soundbar, mouse pads, Zenfone
  phones, routers — no set category / out of scope (BUILD_LOG
  059).
- Eval on the new snapshot: 140 models, 73 verified identifiers,
  5 with quotes, 13 total quotes, 0 identifier-matched, 13
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 135 → 140, verified stays 73, for the continuous
  expansion; the pending set gains the 5 new pending keys:
  asus-rog-swift-oled-pg27ucwm-black, asus-rog-delta-ii-black,
  asus-rog-gladius-iv-ace-black, asus-rog-azoth-96-he-black,
  asus-rog-cetra-open-wireless-black).

## 063 — 2026-11-06: Expansion batch 24 — 140 → 145 models (DECISIONS 046)

- Membership check (against the 140-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): S2725QS — NO MATCH (the set has
  dell-32-plus-4k-monitor-s3225qs, a different 32-inch monitor);
  U3225QE — NO MATCH (the set has no UltraSharp); AW3225DM — NO
  MATCH (the set has alienware-27-qd-oled-aw2726dm, a different
  27-inch QD-OLED monitor, and no 32-inch AW3225DM); AW920K — NO
  MATCH (the set has alienware-pro-wireless-gaming-keyboard-dark-
  side-of-the-moon, a different keyboard; AW920K is named there
  only as a not-copied different model); WB726 — NO MATCH (the set
  has no webcam). None of the 5 duplicates an existing model on
  name, MPN or UPC. Dell/Alienware keys already in the set:
  dell-32-plus-4k-monitor-s3225qs, alienware-27-qd-oled-aw2726dm,
  alienware-pro-wireless-gaming-mouse-dark-side-of-the-moon,
  alienware-pro-wireless-gaming-keyboard-dark-side-of-the-moon,
  alienware-pro-wireless-gaming-headset-dark-side-of-the-moon.
- Dell 27 Plus 4K Monitor S2725QS, Ash White (T4CNF) —
  identifiers PENDING: MPN confirmed (Dell US + CA pages agree;
  AU 8PRJ8 / IE-UK V424D / SG-MY 2M7P9 are regional and were not
  used), but the only UPC surfaced, 884116485117, is stated on
  Amazon only (with a second code, 738060953201, on the same
  listing), and the Icecat EAN 5397184962350 is a single-source EU
  datasheet, so identifiers stay empty per the strict two-source
  rule. Not copied: 884116485117 / 738060953201 (Amazon-only);
  5397184962350 (Icecat-only EAN); 8PRJ8 / V424D / 2M7P9
  (regional MPNs). Quotes (3): Dell $299.99 (feed brand_direct row
  — suspected; Dell US page text carries no price); Newegg $299.99
  (feed authorized_retailer row — suspected; page read fresh
  2026-11-06 confirms the exact model, no price in text);
  ThinkEdu $284.99 (feed authorized_retailer row — suspected).
  Excluded: the Nexoltic $385.18 row (unconfirmed reseller), the
  K-Rauta rows (Estonia, non-US), and every $279.99 figure traced
  this round (Amazon prices — BetterBuyBase, Gadget Review — the
  sweep's ~$279.99 is superseded for Dell direct). Dell US page
  read fresh 2026-11-06 20:00 UTC: MPN T4CNF, Ash White, 27-inch
  4K IPS 120 Hz, FreeSync Premium, 99% sRGB, dual 5 W speakers,
  4.7 stars (616 reviews).
- Dell UltraSharp 32 4K Thunderbolt Hub Monitor U3225QE, Silver
  (3PVPJ) — identifiers VERIFIED: UPC 884116484561 (B&H Photo
  spec page, MFR # U3225QE + CompTechDirect Icecat-derived listing,
  EAN/UPC code 5397184923399 0884116484561, MFG # DELL-U3225QE
  agree); MPN 3PVPJ (Dell US page, read fresh 2026-11-06 20:01
  UTC). Not copied: the UK MPN FPG3K (regional). Quotes (5): Dell
  $1,029.99 (feed brand_direct row — suspected; Dell US page text
  carries no price); Target $799.99 (InStock, search-index JSON-LD
  read 2026-11-06, listing A-1004931139); Adorama $799.00
  (InStock, search-index JSON-LD read 2026-11-06); CDW $949.99
  (feed authorized_retailer row — suspected); Newegg $1,099.99
  (feed authorized_retailer row — suspected; the list price).
  Excluded: the Target 2-pack bundle $1,699 (different product),
  the second Target feed row $1,028.97 (listing A-1006296976,
  conflicts with the $799.99 Target listing), the BuyItSolutions
  $1,034.83 row (unconfirmed reseller), the K-Rauta rows (non-US).
  The sweep's $1,099.99 is the list price, not the current Dell
  price. Dell US page: 31.5-inch 4K IPS Black 120 Hz, Thunderbolt
  4 hub, 140 W PD, 2.5GbE, KVM, Delta E <1.5.
- Alienware 32 Curved Gaming Monitor AW3225DM, Dark Blue (VX89X)
  — identifiers PENDING: MPN confirmed (Dell US + CA pages agree),
  but no US UPC surfaced — the only code found is EAN
  5397184962725 on a single Icecat datasheet (mirrored by
  startech24, e-misija and manua.ls, all the same source family),
  so identifiers stay empty per the strict two-source rule. Not
  copied: 5397184962725 (Icecat-only EAN). Quotes (3): Dell
  $249.99 (sale vs $299.99 list; Windows Central 2026-10-26 +
  topsave.org 2026-10-23 + BUILD_LOG 058 Dell US sweep
  2026-11-06); Best Buy $319.99 (InStock, page read fresh
  2026-11-06, Model AW3225DM, SKU 6619487, Sold by Best Buy, 4.8
  stars, 954 reviews); Newegg $370.30 (feed authorized_retailer
  row — suspected; above list). Excluded: the Sigmatiendas $507.99
  sale row (overseas). Dell US page read fresh 2026-11-06 20:01
  UTC: MPN VX89X, Dark Blue (Best Buy calls the same colorway
  Interstellar Indigo), 31.5-inch QHD VA 180 Hz 1500R curved,
  FreeSync Premium, DisplayHDR 400, 4.4/5 (139 ratings).
- Alienware Tri-Mode Wireless Gaming Keyboard AW920K, Dark Side of
  the Moon (6R87M) — identifiers PENDING: no Dark Side UPC
  surfaced — the only UPC found, 884116448686, is stated on a
  single Icecat datasheet for AW920K-W-WW (the Lunar Light / White
  colorway) and was not carried across colorways, so identifiers
  stay empty per the strict two-source rule. Not copied:
  884116448686 (Lunar Light only, Icecat-only); EAN 5397184790397
  (same Icecat datasheet, Lunar Light). Quotes (1): Dell $159.99
  (feed brand_direct row for the 6R87M Dark Side slug — suspected;
  Dell US page text carries no price). Excluded: the Fnac $218.02
  row (overseas marketplace) and the second Dell feed row $149.99
  sale vs $159.99 list on the generic 520-bbcg accessories path
  (colorway unstated — not attributed to the pinned variant).
  Dell US page (6R87M slug) read fresh 2026-11-06 20:01 UTC:
  Dark Side of the Moon confirmed by the slug and /dsotm/ image
  paths, CHERRY MX Red, tri-mode, magnetic snap-on charging,
  4.3/5 (326 ratings, 230 reviews).
- Dell Pro 7 Webcam 4K WB726, Black (G4MYM) — identifiers
  PENDING: MPN confirmed (Dell US page), but no US UPC surfaced —
  the only code found is EAN 5397321028925 on Icecat datasheets
  for WB726-EMEA (the EMEA part, mirrored by several EU resellers,
  one source family), so identifiers stay empty per the strict
  two-source rule. Not copied: 5397321028925 (Icecat-only EAN,
  EMEA part). Quotes (1): Dell $199.99 (Dell US webcams category
  pages, Offer ID V813W, Add to Cart, crawled 2026-11-06; product
  page search-index read agrees at $199.99, Manufacturer part
  V813W). Excluded: the silarius $209.99 sale row (mislabeled
  brand_direct in the feed — unconfirmed reseller, not Dell) and
  the shop.app $174 marketplace row (DECISIONS 021). The $189.99
  figure in Lifewire's September 10 report is stale. Single
  colorway (Black). New category "webcams" (precedent:
  "microphones", DECISIONS 044).
- Eval on the new snapshot: 145 models, 74 verified identifiers,
  5 with quotes, 13 total quotes, 0 identifier-matched, 13
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 140 → 145, verified 73 → 74, for the continuous
  expansion; the pending set gains the 4 new pending keys:
  dell-27-plus-4k-monitor-s2725qs,
  alienware-32-curved-gaming-monitor-aw3225dm,
  alienware-tri-mode-wireless-gaming-keyboard-aw920k-dark-side-of-the-moon,
  dell-pro-7-webcam-4k-wb726).

## 063 — 2026-11-06: Daily price refresh (PM) — 100 models, supersedes the morning 28-model snapshot

- Trigger: scheduled daily refresh (`price-compare-daily-refresh`,
  10:52 PT). Second run of the day. Scope frozen at 100 models: 92
  swept at run start + 8 more swept after the expansion update to
  100 (Sony MDR-7506, Pulse headset white, LinkBuds Clip black,
  N64 controller, Studio Display XDR standard tilt/height, MDR-M1,
  MDR-MV1, Keychron B39 Deep Black). Expansion batches 16+ (Anker,
  JBL, Razer, Corsair, Dell, HP, Lenovo, ASUS — live EVAL_SET now
  140, batch 24 landing) have their own batch snapshots and join the
  consolidated daily snapshot tomorrow; this run lists candidates
  only and adds no model. All 100 models re-queried through the Meta
  Catalog CLI (`catalog-search --intent targeted --currency USD
  --retries 2`), 1,987 raw listings, raw files
  `data/meta_catalog_raw_*_2026-11-06.json` (gitignored). One new
  dated snapshot, `data/eval_snapshots_2026-11-06.json`, OVERWRITES
  the morning 28-model file (same date, larger scope — stated in
  the snapshot meta); no old dated snapshot overwritten, no catalog
  or DECISIONS change, no new models, no Amazon touch, no Kindle
  pin change.
- Result: 192 quotes across 82 of 100 models. Eval (live set is
  140, so the 40 batch-16+ models show 0 quotes — expected):
  82 with snapshot quotes, 192 total quotes, 0 identifier-matched,
  192 suspected — the catalog source gives no UPC, so every quote
  stays in the suspected table; that is the rule working, not a bug.
  Tests: 19 passed (`pytest tests/ -q`). Note: pytest briefly
  failed mid-run on a transient syntax error in the coordinator's
  uncommitted batch-24 edit to `catalog.py` (a mis-escaped note
  string); the coordinator fixed it before this commit and the
  suite passes on the committed tree. This refresh did not touch
  `catalog.py` or `tests/`.
- Price moves (same-merchant, >$5) and their verification:
  - CONFIRMED: Keychron Q1 Keychron $89.99 -> $69.99 — keychron.com
    product page shows "Sale $69.99 $169.99", JSON-LD $69.99.
  - UNVERIFIED: WH-CH720N BJ's $179.99 -> $99.99 — the BJ's page
    shows "Member Only Price — Sign in to see price" (no sign-in
    attempted); the item is in stock at BJ's. The $99.99 feed row
    stays in the snapshot, flagged unverified; Sony direct $89.99
    is the model's cheapest quote either way.
  - REJECTED (feed row contradicted by the merchant's own page,
    added to KNOWN_BAD): Kindle Best Buy $229.99 (bestbuy.com
    JSON-LD $199.99 InStock; $229.99 is the top of the
    marketplace-seller range on that page — carried forward as
    $199.99, browser-verified); PS5 Digital Best Buy $729 (page:
    "Sold & shipped by RYTEK", marketplace; Best Buy own listing
    out of stock); Quest 3S Best Buy $422.82 (page: "Sold &
    shipped by EZ Tech", marketplace); Xbox controller Best Buy
    $89.25 (live-browser check: "Sold & shipped by IPC-STORE",
    marketplace; price itself matches the feed); MX Vertical Dell
    $89.99 (dell.com shows $119.99 — carried) and Logitech $84.99
    (logitech.com shows $99.99, sale from $119.99 — the feed also
    returned a correct $99.99 Logitech row, so no duplicate was
    carried). Samsung Buds4 $135 (shop.samsung.com/latin/pa/ —
    Panama shop; excluded by a new URL-path non-US check; US price
    $179.99 at Best Buy/NFM/Samsung US).
  - Trivial (<$5, not rechecked): Switch 2 ShopMyExchange $499.99
    -> $499.00; DualSense Edge Abt $199.99 -> $199.00; WH-1000XM4C
    Best Buy $299.99 -> $298.00.
- Carried quotes (CARRIED_QUOTES, browser-verified, used only where
  the feed has no surviving row for that merchant): M6 Pro Apple
  $1,999 / Best Buy $1,999 (launch-day check, AM); Kindle Best Buy
  $199.99 (PM); MX Vertical Dell $119.99 (PM). Logitech MX Vertical
  $99.99 was NOT carried — the feed returned a correct $99.99 row.
- GONE characterization: 164 rows GONE vs the prior baseline
  (morning + batch 1–15 snapshots). Most are feed churn — the feed
  returns a different sample each round (e.g. all prior MDR-7506,
  MDR-MV1/M1, Buds3 FE quotes absent). A minority are rule-driven:
  host-blocked (Newegg, bkstr campus subdomains), variant-filtered
  (keyboard switch/layout rows, Anker 200W/bundle, Joy-Con single),
  or price-band drops (scalpers, games, accessories). No model was
  removed from the catalog.
- Zero-quote models (18) — feed gaps, not delistings (each checked
  against its raw rows): Anker Prime 100W (only a 200W row, a
  charger+cable bundle, and a Panama seller); iMac M6 (only a
  12-core NFM row; pinned is 10-core); iPad A16 / Air 11 / Air 13
  / mini / Pro 11 / Pro 13 (Apple rows are other configs — MPN
  check); MacBook Air 13/15 M5 (Apple rows are other part numbers);
  MacBook Neo (no Apple feed rows; listed on apple.com at $699
  after the 2026-06-25 increase); Mac Studio (Apple $5,499 row is
  a higher config; Abt $2,799 is 1TB vs pinned 512GB); Bose QC
  Earbuds (Bose direct rows carry no color); Keychron K8 HE / K8
  hot-swappable (Keychron rows carry no color/switch); N64
  controller (Nintendo row carries no color); Switch Pro Controller
  (Dell row carries no color); Pulse headset white (only Pulse
  Elite rows returned); PS5 Digital (Best Buy own listing out of
  stock; only RYTEK marketplace $729, excluded).
- Builder fixes applied in this refresh (in the refresh builder,
  not in the repo): "joy con" removed from the global exclusion
  list (the Switch console's own title names Joy-Con — restores
  Nintendo Switch Neon $339.99); "core" added as a config unit with
  a per-unit any-match rule (a title stating one of two required
  core counts is not a conflict — restores MacBook Pro 14 ProLED
  XDR NFM $2,899); MPN-in-URL check skipped for watches (the Watch
  MPN encodes only the band — restores Watch SE 3 Apple $249);
  "w" (watts) added as a config unit (rejects the Anker 200W row);
  charger+cable "and" titles rejected as bundles; Joy-Con pairs
  must name both sides in the title (rejects the single (L) $54.99
  row); keyboard switch/layout exclusions (MX Mechanical
  Mini/Clicky/Linear, G915 X Clicky/GL Blue/TKL/Core, PRO X TKL
  Rapid/Linear/Core/INT'L); duplicate magic-mouse MODEL_MATCH entry
  removed; "combo" added to traps; ankerpanama.com, fattalonline.com,
  bkstr.com (incl. campus subdomains) blocked; URL-path non-US check
  (/latin/ and non-/us/ Samsung shops); merchant canonicalization
  completed (Logitech G, Lenovo US, JustPressPlay, RC Willey,
  Electronic Express, Impulse Cameras, CDW, PlayStation Direct,
  MacExperience, MelroseMac, Walt's, HSN, Silarius, Boolchand,
  Golf+ VR, Virtuix, Quill, Antonline; also fixed the
  "electronicsexpress.com" map-key typo).
- Rotation items: (1) MX Master 4 Graphite retailer hunt — Walmart:
  BLOCKED. `browser.search` found no Walmart listing; `browser.open`
  on walmart.com/search returned a "Robot or human?" bot-check page.
  Stopped, marked unverified, no workaround. Still only Logitech
  direct $119.99. Next retailer: Target, then Costco. (Best Buy,
  B&H, Adorama already ruled out; Newegg rows are Pale Gray only.)
  (2) Brand patrol — Apple, first in rotation: 9 of 11 zero-quote
  Apple models have apple.com rows for other configs in the feed;
  iPad A16 and MacBook Neo have no Apple feed rows but are listed
  on apple.com (iPad A16 US $449; MacBook Neo Blush 256GB listed,
  US $699). No Apple model is delisted. M6 Pro $1,999 in stock
  (launch-day check) and Watch SE 3 Apple $249 confirmed.
  M6 Pro UPC check (one-off, 2026-11-07 10:00 PT) not duplicated.
- New merchants to watch (first appearance as a model's only or
  cheapest quote, not page-verified this run): Silarius (Buds3 FE
  $169.99, only quote — MPN in title matches exactly); Quill (G Pro
  X Superlight 2 DEX $214.99, only quote vs prior $159.99);
  MelroseMac (Studio Display XDR $2,899 vs $3,299 list); Golf+ VR
  (Quest 3 512GB $599.99); Smith's Food and Drug (Pulse Elite
  $149.99). Also flagged, unverified: Switch OLED White Best Buy
  $411.38 (above the $399.99 list); BuyDig CH720N $129.99 and
  Datavision XM6 $298 rows carry protection-plan suffixes (price is
  the product's own, kept).
- Kindle: pin UNCHANGED (B0CFPL6CFY). Best Buy's own page lists
  Model B0CFPJYX7P — further evidence for the pending user decision,
  no change made. Target $199.99 new; NFM $196.99 still the low.
- Switch 2: Nintendo $499.99 keeps — the earlier GONE was a dedupe
  bug (a $3.99 game row shadowed the merchant; fixed by per-row
  band filtering). Dell $449.99 stays KNOWN_BAD.

## 064 — 2026-11-06: Expansion batch 25 — 145 → 150 models (DECISIONS 047)

- Membership check (against the 145-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): PG32UCWM — NO MATCH (the set has
  asus-rog-swift-oled-pg27ucwm-black, the 27-inch sibling — a
  different monitor; PG32UCWM appears only as a mention in that
  entry's notes); PG27AQDPR — NO MATCH (the set has no 500Hz
  monitor; PG27AQDP is a different 480Hz model and is not in the
  set either); Delta USB-C — NO MATCH (the set has
  asus-rog-delta-ii-black, the Delta II — a different headset);
  Harpe Mini Core — NO MATCH (the set has no Harpe mouse;
  asus-rog-gladius-iv-ace-black is a different mouse); Pelta —
  NO MATCH (the set has no Pelta; asus-rog-cetra-open-wireless-black
  is different earbuds). No candidate matches an existing model on
  name, MPN or UPC. The five are the ASUS held candidates from
  BUILD_LOG 059, re-priced fresh this batch.
- ROG Swift OLED PG32UCWM, Black (90LM0DN0-B019B1) —
  identifiers PENDING: UPC 199291571570 is B&H-only — no second
  independent source states it (Scan UK lists GTIN 4711636571531
  for the EU listing, a different regional code, not a
  corroboration), and MPN 90LM0DN0-B019B1 is ASUS eShop USA only,
  so identifiers stay empty per the strict two-source rule. Not
  copied: 199291571570 (single-source); 4711636571531 (EU GTIN);
  90LM0DN0-B019B2 (PG32UCDMR part). Quotes (3): ASUS $1,399.00
  (ROG US product page JSON-LD read fresh 2026-11-06 20:06 UTC,
  InStock); B&H $1,399.00 (page read fresh 2026-11-06, InStock,
  UPC 199291571570); Newegg $1,399.99 (feed authorized_retailer
  row — suspected). Excluded: the silarius $1,427.99 row
  (mislabeled brand_direct in the feed — unconfirmed reseller,
  not ASUS; same pattern as batch 24's WB726). ROG US page read
  fresh 2026-11-06 20:06 UTC: 31.5-inch 4K Tandem RGB OLED, dual
  mode 4K@240Hz / FHD@480Hz, TrueBlack Glossy, DP 2.1a, USB-C
  90W, 3-year warranty.
- ROG Swift OLED PG27AQDPR, Black — identifiers PENDING: no UPC
  and no ASUS part number (90LM...) surfaced for this model in
  any source read, so identifiers stay empty per the strict
  two-source rule. Not copied: nothing — no candidate code
  surfaced. Quotes (2): ASUS $729.00 sale vs $899.00 list (ROG
  US monitors category page, search-index read crawled
  2026-11-03, Temporarily out of stock at direct); Best Buy
  $999.99 (page read fresh 2026-11-06, InStock, Model PG27AQDPR,
  SKU 6685336, Sold by Best Buy, 27-inch QHD QD-OLED 500Hz).
  Correction vs sweep 059: the sweep's $899.00 "sale, save $170"
  misreads the category page — $899.00 is the LIST and $729.00
  is the sale (save $170.00); the feed's $599.00 ROG row is a
  category-page misassociation (that price belongs to another
  monitor on the same page — the ROG US product page carries no
  offer block on the fresh read) and was not used. Stock caveat:
  temporarily out of stock at ROG US — added per the PS5 Pro
  precedent (batch 3); Best Buy has stock. ROG US page read
  fresh 2026-11-06 20:06 UTC: 27-inch 500Hz QHD QD-OLED,
  OLED Anti-Flicker 2.0, OLED Care Pro, DisplayHDR 500 True
  Black, Neo Proximity Sensor.
- ROG Delta USB-C Gaming Headset, Black (90YH01D1-B2UA00) —
  identifiers PENDING: MPN 90YH01D1-B2UA00 confirmed (ASUS
  eShop USA page, Product Name ROG DELTA/SR/UBW/ACI, Color
  Black), but no US UPC surfaced in any source read, so
  identifiers stay empty per the strict two-source rule. Not
  copied: 90YH00Z1-B2UA00 (UK part, different regional part);
  90YH02K0-B2UA00 (Delta S, different headset). Quotes (2):
  ASUS $149.99 (ROG US product page JSON-LD + ASUS eShop USA
  page read fresh 2026-11-06, OutOfStock at direct; ESS 9218
  Quad-DAC, USB-C + USB 2.0 adapter, Aura Sync RGB, 387 g);
  Newegg $102.78 (feed authorized_retailer row — suspected;
  "ASUS ROG DELTA USB Connector Circumaural Headset", not
  page-verified). Excluded: the 961souq $203/$250 rows
  (overseas). Stock caveat: out of stock at ASUS direct — added
  per the PS5 Pro precedent (batch 3); re-check stock next
  refresh. Not the Delta II ($185.99) or Delta White Edition.
- ROG Harpe Mini Core Gaming Mouse, Black (90MP04D0-BMAA02) —
  identifiers PENDING: UPC 199291014046 is B&H-only — no second
  independent source states it — and MPN 90MP04D0-BMAA02 is ASUS
  eShop USA only (the JP part is 90MP04D0-BMUA00, also listed by
  PB Tech NZ), so identifiers stay empty per the strict
  two-source rule. Not copied: 199291014046 (single-source);
  90MP04D0-BMUA00 (JP/non-US part). Quotes (3): ASUS $44.99
  (ROG US product page JSON-LD + ASUS eShop USA read fresh
  2026-11-06, InStock; 52 g wired, 12,000 DPI, ROG Micro Switch
  II, Push-Fit sockets, Paracord, P524 ROG HARPE MINI CORE);
  B&H $29.99 (page read fresh 2026-11-06, InStock, UPC
  199291014046); Newegg $32.00 sale vs $44.99 (feed
  authorized_retailer row — suspected). Correction vs sweep 059:
  the sweep's $69.99 is the list — the current ASUS price is
  $44.99 sale (was $59.99). Excluded: the MercadoLibre $55
  marketplace row (DECISIONS 021) and the JP 8,980 yen row
  (non-US). Not the Harpe Ace Mini (wireless, $81.99-$129.99).
- ROG Pelta Gaming Headset, Black (90YH0410-BHAA00) —
  identifiers PENDING: MPN 90YH0410-BHAA00 confirmed (ASUS
  eShop USA, Product Name A501 ROG PELTA/BLK, Color Black), but
  no US UPC surfaced — the only UPC found, 199291069725, is
  stated on a single ASUS datasheet for 90YH0410-BHUA10 (the
  White non-US part, EAN 4711636069724), so identifiers stay
  empty per the strict two-source rule. Not copied: 199291069725
  (non-US White part, single datasheet); 90YH0410-BHAA10 (White,
  $104.99 — different colorway); 90YH0410-BHUA00 (non-US Black
  part). Quotes (1): ASUS $104.99 sale vs $129.99 list (ASUS
  eShop USA BHAA00 page read fresh 2026-11-06, InStock; ROG US
  product page JSON-LD agrees at $104.99; tri-mode BT/2.4GHz/
  USB-C, 50 mm titanium drivers, 309 g, up to 70-hour battery).
  The base tier is pinned Black (BHAA00); White (BHAA10, also
  $104.99) is the other colorway. Correction vs sweep 059: the
  sweep's "from $84.99" is not corroborated — no $84.99 price
  appears on any fresh read; the $114.99 feed row for BHAA00 is
  stale (fresh eShop read $104.99) and was not used. Excluded:
  the Walmart $104.99 feed row (sold-by unconfirmed —
  marketplace risk, DECISIONS 021, same as batch 23's Cetra).
  Not the Pelta Core (wired, $119.99, different headset).
- Eval on the new snapshot: 150 models, 74 verified identifiers,
  5 with quotes, 11 total quotes, 0 identifier-matched, 11
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 145 → 150, verified stays 74, for the
  continuous expansion; the pending set gains the 5 new pending
  keys: asus-rog-swift-oled-pg32ucwm-black,
  asus-rog-swift-oled-pg27aqdpr-black,
  asus-rog-delta-usb-c-black, asus-rog-harpe-mini-core-black,
  asus-rog-pelta-black).

## 065 — 2026-11-06: Expansion batch 26 — 150 → 155 models (DECISIONS 048)

- Membership check (against the 150-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): Legion Tab Gen 3 — NO MATCH
  (the set has no Lenovo entry of any kind and no 8.8-inch gaming
  tablet; the six tablets in the set are all Apple iPads);
  Tab Plus Gen 2 — NO MATCH (the set has no Tab Plus; the
  original Tab Plus is a different, 2024 tablet and is not in the
  set either); Idea Tab Pro Gen 2 — NO MATCH (the set has no Idea
  Tab; the Idea Tab Pro Gen 1 is a different tablet and is not in
  the set); Tab One — NO MATCH (the set has no Tab One); Yoga Tab
  Plus Gen 2 — NO MATCH (the set has no Yoga Tab; the Yoga Tab
  Plus Gen 1 is a different tablet and is not in the set). No
  candidate matches an existing model on name, MPN or UPC. The
  five are the Lenovo US store sweep candidates, one per tablet
  family; the Lenovo US store was unreadable in the previous
  round and is readable this round (guide page, category page,
  and all five product pages return JSON-LD on fresh reads).
- Lenovo Legion Tab Gen 3, Eclipse Black (ZAEF0068US) —
  identifiers PENDING: no UPC surfaced for ZAEF0068US in any
  source read, so identifiers stay empty per the strict
  two-source rule. Not copied: nothing — no candidate code
  surfaced. Quotes (1): Lenovo $549.99 (US product page JSON-LD
  read fresh 2026-11-06 21:08 UTC, InStock; 8.8-inch 2.5K 165Hz,
  Snapdragon 8 Gen 3, 12GB LPDDR5X / 256GB UFS 4.0, Eclipse
  Black single colorway). Excluded: the feed's dbrand skin
  ($26.95) and m2skins ($24) rows (accessories, not the tablet);
  the Meta Catalog feed for this query carried no direct tablet
  row at all. Not the FIFA World Cup 26 Edition (ZAEF0096US,
  White, $569.99) or the Legion Tab Gen 5 ($899.99 list / $699.99
  sale). Lenovo-only in the US per Notebookcheck — no second
  retailer quote exists.
- Lenovo Tab Plus Gen 2, Celestial White (ZAHT0078US) —
  identifiers PENDING: no UPC surfaced for ZAHT0078US in any
  source read, so identifiers stay empty per the strict
  two-source rule. Not copied: nothing — no candidate code
  surfaced. Quotes (2): Lenovo $469.99 (US product page JSON-LD
  read fresh 2026-11-06 21:08 UTC, InStock; feed brand_direct
  row agrees at $469.99; 12.1-inch 2.5K 120Hz, Dimensity 7400,
  8GB LPDDR5 / 128GB UFS 3.1, JBL 9-unit Pro speakers, Celestial
  White); Newegg $299.99 (feed authorized_retailer row —
  suspected; not page-verified; 8GB/128GB, part ZAHT0078US).
  Correction vs earlier sale reports: the $269.99 sale
  (Slickdeals, Sep 29) and $289.99/$299.99 October sale prices
  are stale — the current Lenovo direct price is $469.99 on two
  agreeing reads. Excluded: the Best Buy ZAHT0043US row (8GB/
  256GB, $449.99 sale $379 — different storage config). Not the
  original Tab Plus (11.5-inch, 2024).
- Lenovo Idea Tab Pro Gen 2, Cloud Grey (ZAHD0826US) —
  identifiers PENDING: no UPC surfaced for ZAHD0826US in any
  source read, so identifiers stay empty per the strict
  two-source rule. Not copied: nothing — no candidate code
  surfaced. Quotes (2): Lenovo $399.99 sale vs $549.99 list (US
  product page JSON-LD read fresh 2026-11-06 21:08 UTC, InStock;
  feed brand_direct row agrees at price $549.99 / sale $399.99;
  13-inch 3.5K 144Hz, Snapdragon 8s Gen 4, 8GB / 128GB, Cloud
  Grey); Newegg $527.99 sale vs $549.99 (feed
  authorized_retailer row — suspected; not page-verified;
  TB390FU, 8GB/128GB, part number not stated in the feed row).
  Excluded: the Best Buy ZAHD0863US row ($529.99, with Tab Pen
  Plus — different part/bundle) and the CDW ZAHC 256GB row
  ($606.99 — different storage config). Bundle conflict
  recorded: the feed description for ZAHD0826US says "Folio
  case and Pen included" while droidgadgets (Oct 23) says this
  part ships without pen or keyboard. Not the Idea Tab Pro Gen 1
  (12.7-inch 3K, Dimensity 8300).
- Lenovo Tab One, Luna Grey (ZAF00008US) — identifiers PENDING:
  no UPC surfaced for ZAF00008US in any source read, so
  identifiers stay empty per the strict two-source rule. Not
  copied: nothing — no candidate code surfaced. Quotes (1):
  Lenovo $149.99 sale vs $199.99 est. value (US product page
  JSON-LD read fresh 2026-11-06 21:08 UTC, InStock; feed
  brand_direct row agrees at price $199.99 / sale $149.99;
  8.7-inch HD, Helio G85, 4GB / 64GB eMMC, Luna Grey). Excluded:
  the Best Buy ZAF00067US row (SKU 6621480, $99.99 Holiday Deal
  — a Best Buy-specific part number for the same 4GB/64GB Luna
  Grey specs, confirmed on a fresh Best Buy page read
  2026-11-06 21:09 UTC; the $99.99 price was NOT used) and the
  Staples ZAF00043US row ($209.99 — different part) and the
  Newegg folio-case bundle row ($149.99 — a bundle, not the bare
  tablet). Not the Tab One LTE 128GB (different
  storage/connectivity).
- Lenovo Yoga Tab Plus Gen 2, Cosmic Blue (ZAHX0159US) —
  identifiers PENDING: no UPC surfaced for ZAHX0159US in any
  source read, so identifiers stay empty per the strict
  two-source rule. Not copied: nothing — no candidate code
  surfaced. Quotes (1): Lenovo $799.99 sale vs $999.99 list (US
  product page JSON-LD read fresh 2026-11-06 21:08 UTC, InStock;
  feed brand_direct row agrees at price $999.99 / sale $799.99;
  Notebookcheck confirms the first discount, $999.99 to
  $799.99; 13-inch 4K PureSight Pro 144Hz, Snapdragon 8 Elite,
  12GB LPDDR5X / 256GB UFS 4.0, Cosmic Blue, clamshell keyboard
  + Tab Pen Pro 2 included, Android 17 with 7 OS upgrades).
  Excluded: the "Yoga Tab Plus (Gen 2) + Earbud" feed row
  ($1,069.98 — a bundle). Not the Yoga Tab Plus Gen 1
  (12.7-inch, Snapdragon 8 Gen 3, 16GB/256GB) or the Yoga Tab
  Gen 2 (11.1-inch, $729.99).
- Eval on the new snapshot: 155 models, 74 verified identifiers,
  5 with quotes, 7 total quotes, 0 identifier-matched, 7
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 150 → 155, verified stays 74, for the
  continuous expansion; the pending set gains the 5 new pending
  keys: lenovo-legion-tab-gen-3-eclipse-black,
  lenovo-tab-plus-gen-2-celestial-white,
  lenovo-idea-tab-pro-gen-2-cloud-grey, lenovo-tab-one-luna-grey,
  lenovo-yoga-tab-plus-gen-2-cosmic-blue).

## 066 — 2026-11-06: Expansion batch 27 — 155 → 160 models (DECISIONS 049)

- Membership check (against the 155-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): Xbox Series X — NO MATCH (the
  set has no Xbox console of any kind; the four Microsoft entries
  are all controllers — Wireless 1914, Elite Series 2 FST-00001,
  Elite Core 4IK-00001, Adaptive Controller; the consoles in the
  set are PS5 and Switch lines); Xbox Series S — NO MATCH (no
  Series S of any kind; the 1TB Robot White/Carbon Black are
  different configs of the same console family and are not in
  the set either); Xbox Wireless Headset (2024 refresh) — NO
  MATCH (the set has no Xbox headset; the PULSE Elite/Explore
  are Sony headsets); Xbox Stereo Headset — NO MATCH (no Xbox
  wired headset; the 20th Anniversary Special Edition is a
  different headset and is not in the set); Surface Laptop,
  13.8-inch (8th Edition) — NO MATCH (the set has no Surface
  device of any kind; the laptops in the set are MacBook lines
  plus Lenovo/Dell/HP/ASUS entries). No candidate matches an
  existing model on name, MPN or UPC. The five are the Microsoft
  US store sweep candidates, one per hardware family; all five
  Microsoft US store pages return JSON-LD Product.offers on
  fresh reads 2026-11-06 ~21:13–21:14 UTC.
- Xbox Series X 1TB Disc Edition, Black (RRT-00001) —
  identifiers VERIFIED: UPC 889842640724 + MPN RRT-00001
  (Micro Center US spec, SKU 191429, HDR Blu-ray drive, + marknet
  auction listing agree on the exact pair; Amazon's RRT-00001
  listing corroborates the code as GTIN 00889842640724).
  Quotes (2): Microsoft $799.99 (US store page JSON-LD read
  fresh 2026-11-06 21:13 UTC, $749.99 to $799.99 — $799.99 is
  the Disc Black pinned here, $749.99 is the Digital White;
  stock not stated in the page text); ShopCGX $799.99 (Model
  RRT-00001, OutOfStock — agrees on price). Stock caveat: Micro
  Center and ShopCGX both show RRT-00001 OutOfStock, and gamegpu
  (Nov 1) reports US shortages after the Digital Edition was
  discounted to $599.99 at Amazon/Target — re-check stock next
  refresh. Not the 1TB Digital Edition in White ($749.99), the
  2TB Galaxy Black Special Edition (sunset Aug 2026) or the Xbox
  Series X25 Limited Edition ($899.99, launches Nov 13). The
  $799.99 is the Aug 1, 2026 list price (was $649.99), not a
  sale.
- Xbox Series S 512GB All-Digital, Robot White — identifiers
  PENDING: no code has two agreeing US sources — Micro Center
  lists the current 512GB console as Mfr Part # EP2-10050, UPC
  196388421343 (single source); eBay lists the original part
  RRS-00001, UPC 0889842651317 (single source); Amazon's Series
  X listing lumps 889842640731 among five unattributed UPCs;
  PBTech NZ lists EP2-10071, UPC 196388421541 (regional).
  Nothing was copied; re-check next refresh. Quotes (2):
  Microsoft $499.99 (US store page JSON-LD read fresh
  2026-11-06, $499.99 to $599.99 — $499.99 is the 512GB Robot
  White pinned here; stock not stated); feed rows at $499.99 for
  the 512GB Digital console agree (suspected; not
  page-verified). The $499.99 is the Aug 1, 2026 list price (was
  $399.99). Not the 1TB Robot White ($599.99) or the 1TB Carbon
  Black.
- Xbox Wireless Headset, 2024 refresh, Black — identifiers
  PENDING: no MPN or UPC surfaced for the 2024 refresh in any
  source read; the 2021 model's TLL-00001 code was not copied
  across. Not copied: nothing — no candidate code surfaced.
  Quotes (2): Microsoft $110.99 (US store page JSON-LD, two
  fresh crawls agree 2026-11-06; stock not stated; feed
  Microsoft row agrees at $110.99). Correction vs the stale
  price: the feed's Microsoft $99.99 row is the 2021-model
  price; the 2024 refresh launched at $109.99 (Xbox Wire Oct 22,
  2024 — Dolby Atmos, Bluetooth 5.3, 20-hour battery, upgraded
  mic, green accents removed) and now lists at $110.99, $1
  above launch. Not the Starfield Limited Edition ($250.79 feed
  row) or the Forza Horizon 6 Limited Edition ($134.99 feed
  row).
- Xbox Stereo Headset, Black (8LI-00001) — identifiers VERIFIED:
  UPC 889842748031 + MPN 8LI-00001 (Ubuy listing, Model
  8LI-00001, UPC 889842748031, + eBay US product identifiers,
  MPN 8LI00001, UPC 0889842748031, agree; MPN corroborated by
  Verizon + Best Buy US Model 8LI-00001 SKU 6474763 +
  manuals.plus). A second eBay listing's 499007320363 conflicts
  and was excluded. Quotes (2): Microsoft $59.99 (US store page
  JSON-LD read fresh 2026-11-06; stock not stated); Verizon
  $59.99 (Model 8LI-00001/Black) agrees. The feed's Microsoft
  $79.99 and $74.99 rows are third-party inflated and were not
  used. Launched Sep 2021 at $59.99 — price unchanged five years
  on. Not the 20th Anniversary Special Edition (feed rows
  $99.99–$119.99).
- Surface Laptop, 13.8-inch (8th Edition), Platinum
  (EP2-59028) — identifiers PENDING: MPN EP2-59028 is stated
  only by TheGoodGuys AU for this exact config (single non-US
  source) and no UPC surfaced, so identifiers stay empty per the
  strict two-source rule; the MPN lives in the variant string
  only, as in batches 23–26. Not copied: nothing — no candidate
  code surfaced. Quotes (2): Microsoft $1,299.99 sale vs
  $1,599.99 list (US store configure page, two fresh crawls
  2026-11-06 agree — X2 Plus (10 Core) 'From $1,299.99' with
  'Save $300.00' on the Platinum 16GB/512GB config; the
  $1,599.99 list is the per-config price on the 5-day-old crawl
  and pcdepo's 'starts at around $1,600'); Best Buy $1,199.99
  sale (reg $1,600), reported by 9to5Toys Nov 2 (early Black
  Friday) — reported, not page-verified. Base config pinned
  cleanly: 8th Edition introduced Jun 16, 2026 (Snapdragon X2,
  120 Hz HDR PixelSense Flow, haptic touchpad, up to 20-hour
  battery); US base is X2 Plus 10-core / 16GB / 512GB / Platinum
  (pcdepo confirms the entry config; 512GB is the storage
  minimum). Not the X2 Elite 12-core, 32GB/64GB or 1TB configs,
  the 15-inch 8th Edition, the 7th Edition (feed row $1,799.99)
  or the 256GB EP2-77788 (smaller 13-inch Surface Laptop, a
  different model). Re-check the $1,299.99 sale price after
  Black Friday (Nov 27).
- Skipped this batch, list-only: Surface Slim Pen 2 ($129.99 at
  Microsoft direct; MPN 8WV-00001 vs 8WX-00001 conflict
  unresolved — feed rows cite both codes); Xbox Rechargeable
  Battery + USB-C Cable SXW-00001 ($24.99; UPC 889842590364
  appears as a feed brand field, single source); Surface Pro
  11th Edition (base config price not pinned cleanly — LCD
  256GB vs 512GB rows conflict across feed and Microsoft
  crawls); Xbox Series X 2TB Galaxy Black Special Edition
  (sunset Aug 2026); Xbox Series X25 Limited Edition ($899.99,
  launches Nov 13).
- Eval on the new snapshot: 160 models, 76 verified identifiers,
  5 with quotes, 10 total quotes, 0 identifier-matched, 10
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 155 → 160, verified 74 → 76, for the
  continuous expansion; the pending set gains the 3 new pending
  keys: xbox-series-s-512gb-robot-white,
  xbox-wireless-headset-2024-black,
  microsoft-surface-laptop-13-8-8th-edition-platinum).

## 067 — 2026-11-06: Expansion batch 28 — 160 → 165 models (DECISIONS 050)

- Membership check (against the 160-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): vívoactive 6 — NO MATCH (the
  set has no Garmin entry of any kind; the wearables in the set
  are 3 Apple Watch lines); Venu 4 — NO MATCH (no Venu of any
  kind; the 41mm is a different size and is not in the set
  either); Forerunner 570 — NO MATCH (no Forerunner of any
  kind; the 47mm is a different size and is not in the set
  either); Edge 1050 — NO MATCH (the set has no cycling
  computer of any kind and no "cycling-computers" category);
  fēnix 9 — NO MATCH (no fēnix of any kind; the fēnix 8 is a
  different model and is not in the set either). No candidate
  matches an existing model on name, MPN or UPC. The five are
  the Garmin US store sweep candidates, one per hardware
  family; all five Garmin US store pages return JSON-LD
  Product.offers on fresh reads 2026-11-06 ~21:21 UTC.
- Garmin vívoactive 6, Slate with Black silicone band
  (010-02985-00) — identifiers VERIFIED: UPC 753759342807 +
  MPN 010-02985-00 (Petra US, Vendor SKU 010-02985-00, UPC
  753759342807, + HeartRateMonitorsUSA MPN/UPC table,
  Slate/Black 010-02985-00 / 753759342807, agree; MPN
  corroborated by Dell US Mfr Part # 010-02985-00 + Best Buy
  US Model 010-02985-00, SKU 6628683). Quotes (2): Garmin
  $299.99 (US store page JSON-LD read fresh 2026-11-06 —
  the page shows the Lunar Gold variant but the price is
  uniform $299.99 across all four colors); Dell $299.99
  (Mfr Part # 010-02985-00, Temporarily Out of Stock —
  stock caveat recorded). 42.2 mm AMOLED, up to 11 days
  battery, launched 2025. Not the Lunar Gold/Bone
  010-02985-01 (UPC 753759342814), Metallic Jasper Green
  010-02985-02 (UPC 753759342821) or Pink Dawn 010-02985-03
  (UPC 753759342838) colorways, and not the vívoactive 5.
- Garmin Venu 4, 45mm, Silver stainless steel bezel with
  Silver Gray silicone band (010-03014-01) — identifiers
  VERIFIED: UPC 753759342883 + MPN 010-03014-01 (Petra US,
  Vendor SKU 010-03014-01, UPC 753759342883, GTIN
  00753759342883, + HeartRateMonitorsUSA MPN/UPC table,
  45mm Silver / Silver Gray 010-03014-01 / 753759342883,
  agree; MPN corroborated by Abt US Model 010-03014-01 +
  the Garmin US store URL pn/010-03014-01). Quotes (2):
  Garmin $549.99 (US store page JSON-LD read fresh
  2026-11-06 — the page description is the pinned variant
  exactly); Dell $499.99 sale vs $549.99 list (Meta Catalog
  feed authorized_retailer row for this exact variant —
  early Black Friday pricing, suspected, not
  page-verified). Launched Sep 22, 2025 at $549.99 (Garmin
  press release); 45 mm AMOLED, stainless steel bezel, ECG
  app, LED flashlight, up to 12 days battery. Not the 41 mm
  (different size, same $549.99), the Slate/Black silicone
  010-03014-00 (UPC 753759342876), the Silver/Citron
  010-03014-02, or the Slate/Black + Brown leather
  010-03014-03 ($599.99).
- Garmin Forerunner 570, 42mm, Raspberry Aluminum with
  Translucent Bone/Mango band (010-02970-02) — identifiers
  VERIFIED: UPC 753759349820 + MPN 010-02970-02 (Target US,
  TCIN 94760143, UPC 753759349820, $549.99, In Stock, +
  Selenal.lv, part code 010-02970-02, Barcode 753759349820,
  agree; CycleSuperStore.ie barcode list confirms the
  -00/-01/-02 mapping, 753759349806 / 753759349813 /
  753759349820; MPN corroborated by the Garmin US store URL
  pn/010-02970-02 + the Meta Catalog feed row for this exact
  variant). Amazon item details were read only as a third
  corroboration and are not needed for the verification.
  Quotes (2): Garmin $549.99 (Meta Catalog feed Garmin row
  for this exact variant pn/010-02970-02; Garmin US store
  page JSON-LD read fresh 2026-11-06 confirms $549.99 for
  the 42mm line — the page shows the Slate Gray variant but
  the price is uniform across sizes and colors); Target
  $549.99 In Stock (TCIN 94760143 — agrees with Garmin
  direct). Launched May 21, 2025 at $549.99 alongside the
  Forerunner 970; 42 mm AMOLED, multi-band GPS, speaker and
  mic, up to 10 days battery — no offline maps and no ECG,
  which stay exclusive to the 970. Not the 47 mm 570
  (different size, same $549.99), the Slate Gray
  010-02970-00 or Cloud Blue 010-02970-01 colorways, or the
  Forerunner 970 ($749.99).
- Garmin Edge 1050, device only, Black (010-02890-00) —
  identifiers VERIFIED: UPC 753759336288 + MPN 010-02890-00
  (HeartRateMonitorsUSA 010-02890-00 / 753759336288 +
  6ave UPC 753759336288, MPN 010-02890-00 + The Pro's
  Closet mpn 010-02890-00, upc 753759336288 + SunnySports
  MFR 010-02890-00, UPC 753759336288 agree; the Meta
  Catalog feed row for this device carries GTIN
  753759336288. The 010-02890-01 bundle's EAN
  0753759336295 is a different code and was excluded.)
  Quotes (2): Garmin $699.99 (US store page JSON-LD read
  fresh 2026-11-06); BikeTiresDirect $699.99 (Mfg PartNum
  010-02890-00 — agrees with Garmin direct). Best Buy feed
  row $699.99 sale (list $704.95) also agrees. Launched Jun
  2024 at $699.99; 3.5-inch 480x800 touchscreen, 64 GB,
  speaker and bike bell, Garmin Pay, up to 20 hours
  demanding use / 60 hours battery saver. The Edge 1060
  launched Oct 20, 2026 at $799.99 and replaces the 1050 as
  Garmin's premium computer, but the 1050 is still listed
  and sold at $699.99 at Garmin direct and multiple US bike
  shops on 2026-11-06 — not discontinued. Not the
  010-02890-01 sensor bundle (different MPN/EAN) or the
  Edge 1040 Solar (previous generation).
- Garmin fēnix 9, 47mm, Titanium with Pebble Gray silicone
  band (010-04762-00) — identifiers PENDING: MPN
  010-04762-00 is confirmed by Garmin US + Abt + RA Cycles,
  but no UPC surfaced in any source read — the fēnix 9 is
  ten weeks old and retailer UPC fields are still blank;
  the MPN lives in the variant string only, per the Surface
  Laptop (batch 27) precedent; re-check next refresh.
  Quotes (2): Garmin $999.99 (US store page JSON-LD read
  fresh 2026-11-06 — the page description is the pinned
  variant exactly); Abt $999.99 (Model 010-04762-00,
  InStock — agrees with Garmin direct). NFM $999.99 also
  agrees, and the Meta Catalog feed carries five $999.99
  rows naming MPN 010-04762-00. Announced Aug 25, 2026,
  orderable Aug 28; 47 mm AMOLED (twice as bright as
  fēnix 8), titanium bezel, sapphire lens, leakproof metal
  buttons, LED flashlight, 64 GB, up to 16 days battery.
  Not the 43 mm or 51 mm fēnix 9 ($999.99 / $1,099.99),
  the Carbon Gray DLC Titanium 010-04762-10 ($1,049.99),
  or any fēnix 9 Pro line ($1,099.99+, full titanium case
  and/or inReach/solar).
- Skipped this batch, list-only: Forerunner 970 47mm Carbon
  Gray DLC Titanium 010-02969-00 ($749.99 at Garmin direct,
  Abt and Best Buy — UPC conflicted: Amazon item details +
  Snapklik say 753759349929, a single eBay listing says
  753759349899, and the -01 variant is likewise conflicted,
  Abt 753759349905 vs Snapklik 753759349936 — nothing
  copied; needs a dedicated tiebreak, e.g. Best Buy specs
  or a box barcode, before any code is recorded); Edge 1060
  ($799.99, launched Oct 20, 2026 — too new for UPC
  verification; re-check once retailer UPC fields
  populate); Fenix 8 47mm AMOLED (superseded by the
  fēnix 9, now discounted last-gen); Instinct 3, Forerunner
  165, Edge 850, Garmin dash cams (not yet swept).
- Eval on the new snapshot: 165 models, 80 verified identifiers,
  5 with quotes, 10 total quotes, 0 identifier-matched, 10
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 160 → 165, verified 76 → 80, for the
  continuous expansion; the pending set gains the 1 new pending
  key: garmin-fenix-9-47mm-titanium-pebble-gray).

## 068 — 2026-11-06: Expansion batch 29 — 165 → 170 models (DECISIONS 051)

- Membership check (against the 165-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): Legion Tab Gen 5 — NO MATCH
  (the set has the Legion Tab Gen 3 only, a different tablet);
  Yoga Tab Gen 2 — NO MATCH (the set has the Yoga Tab Plus Gen
  2 only); Idea Tab — NO MATCH (the set has the Idea Tab Pro
  Gen 2 only); Idea Tab Plus — NO MATCH (no Idea Tab Plus in
  the set); ROG Swift OLED PG27UCDM — NO MATCH (the set has
  the PG27UCWM, PG32UCWM and PG27AQDPR, all different
  monitors). UPC cross-check: 199275342448 (Legion Tab Gen 5)
  matches nothing in the set; 197105815193 (PG27UCDM
  candidate) is not recorded. One near-miss caught by the
  check: the ROG Harpe Mini Core was the first fill choice
  after the Tab P12 dropped out, but it is already in the set
  as asus-rog-harpe-mini-core-black (batch 25) — not re-added.
  The five are four Lenovo tablets from the batch 26 list-only
  set plus the PG27UCDM from the ASUS held list (DECISIONS
  047); the Lenovo US store pages and the ASUS eShop USA page
  all return price data on fresh reads.
- Lenovo Legion Tab Gen 5, Eclipse Black (ZAH20126US) —
  identifiers VERIFIED: UPC 199275342448 + MPN ZAH20126US
  (B&H Photo US, Model ZAH20126US, UPC 199275342448, page read
  fresh 2026-11-06 21:27 UTC, + TempDeals/edealinfo, tags
  ZAH20126US | 199275342448, deal URL
  edealinfo.com/d/00199275342448, agree; MPN corroborated by
  Lenovo US page title + Slickdeals ZAH20126US + the Meta
  Catalog feed brand_direct row URL /zah20126us). Quotes (2):
  Lenovo $699.99 sale vs $899.99 list (US product page JSON-LD
  read fresh 2026-11-06 21:26 UTC, InStock; feed brand_direct
  row agrees; 8.8-inch 3K 165Hz, Snapdragon 8 Elite Gen 5,
  12GB LPDDR5T / 256GB UFS 4.1, folio case + 68W charger
  included, Android 16); B&H $799.99 sale vs $899.99 list
  (page read fresh 2026-11-06 21:27 UTC, InStock). Excluded:
  the $598.49 Slickdeals price (coupon stack, not a clean sale
  price) and the stale $679.99/$680 September prices (the list
  rose $849.99 to $899.99 in October). Not the FIFA World Cup
  26 Edition (ZAEF0096US, White, $569.99) or the Glacier White
  / Surge green colorways (not sold in the US) or the Legion
  Tab Gen 3 (previous generation, already in the set).
- Lenovo Yoga Tab Gen 2, Cosmic Blue (ZAJ00250US) —
  identifiers PENDING: no UPC surfaced for ZAJ00250US in any
  source read, so identifiers stay empty per the strict
  two-source rule. Not copied: nothing — no candidate code
  surfaced. Quotes (1): Lenovo $599.99 sale vs $729.99 list
  (US product page JSON-LD read fresh 2026-11-06 21:26 UTC,
  InStock; feed brand_direct row agrees; 11.1-inch 4K
  PureSight Pro 144Hz, Dimensity 9500s, 8GB / 256GB, Tab Pen
  Pro 2 + 2-in-1 Keyboard Pack included, Android 17, model
  TB711FU per GSMArena/PSREF). Excluded: the 'Yoga Tab (Gen
  2) + Earbud' bundle ($639.98 feed row) and the stale ~$582
  Notebookcheck price (Oct 24). Not the Yoga Tab Plus Gen 2
  (already in the set) or the Yoga Tab Gen 1 (superseded, not
  added per the batch 28 Fenix 8 precedent). Lenovo-only in
  the US — no second retailer quote exists.
- Lenovo Idea Tab, Luna Grey (ZAFR0923US) — identifiers
  PENDING: no UPC surfaced for ZAFR0923US in any source read,
  so identifiers stay empty per the strict two-source rule.
  Not copied: nothing for this part — the Amazon UPCs
  199271882283 (ZAFR0920US), 199271888728 (ZAFR0928US) and
  199271882306 (ZAFR0925US) are all different parts. Quotes
  (1): Lenovo $269.99 (US product page JSON-LD read fresh
  2026-11-06 21:26 UTC, InStock; feed brand_direct row agrees;
  11-inch 2.5K 90Hz, Dimensity 6300, 4GB / 128GB, Tab Pen Plus
  sold separately). The 4GB tier is $269.99 and the 8GB tier
  $339.99 (PhoneArena Oct 26); the 8GB part is ZAFR0928US.
  Excluded: the Staples ZAFR0912US row ($269.99 — a different
  part at the same price). Not the Idea Tab Pro Gen 2 (already
  in the set) or the Tab K11 Gen 2 (the Idea Tab's
  business-channel twin, same TB336FU hardware — not added
  separately). Lenovo-only in the US for this part.
- Lenovo Idea Tab Plus, Cloud Grey (ZAG71084US) — identifiers
  PENDING: no UPC surfaced for ZAG71084US in any source read,
  so identifiers stay empty per the strict two-source rule.
  Not copied: nothing — no candidate code surfaced. Quotes
  (2): Lenovo $369.99 (US product page JSON-LD read fresh
  2026-11-06 21:26 UTC, InStock; feed brand_direct row agrees;
  12.1-inch 2.5K 90Hz, Dimensity 6400, 6GB / 128GB); Newegg
  $279.00 (feed authorized_retailer row — suspected; not
  page-verified; part ZAG71084US stated in the listing).
  Correction vs earlier reports: the $339.99 PhoneArena figure
  (Oct 13) was the 8GB config — the current Lenovo-direct part
  is the 6GB ZAG71084US at $369.99. Excluded: the 8GB parts
  ZAG70917US / ZAG70921US / ZAG70922US (different parts) and
  their Best Buy rows ($299.99 / $349.99). Not the Tab Plus
  Gen 2 or the Idea Tab Pro Gen 2 (both already in the set).
- ASUS ROG Swift OLED PG27UCDM, Black (90LM0B30-B019B2) —
  identifiers PENDING: the candidate UPC 197105815193 is not
  tied to the US part 90LM0B30-B019B2 by a second US source
  (ASUS brochure PDF lists it with EAN 4711387815236 for the
  EU part 90LM0B30-B01971; Tanotis/eBay/Ubuy list it for
  PG27UCDM generally), so identifiers stay empty per the
  strict two-source rule — same call as batch 25's PG32UCWM.
  Not copied: 197105815193 (candidate UPC, part tie
  unconfirmed); 4711387815236 (EU EAN). Quotes (2): ASUS
  $1,099.00 (eShop USA page read fresh 2026-11-06 21:29 UTC,
  InStock; feed brand_direct rows agree at $1,099 — eShop row
  + ROG US page row; 26.5-inch 4K Tandem QD-OLED, 240Hz,
  0.03ms, DP 2.1a UHBR20, USB-C 90W, 3-year warranty incl.
  burn-in); Newegg $1,099.00 sale vs $1,199.99 list (feed
  authorized_retailer row — suspected; not page-verified).
  Excluded: the $949 ROG row and the $1,199 shop.asus.com row
  (stale / other storefront), the AirVision M1 bundle ($100
  add-on), and the CDW $1,199 / Macy's $1,124.99 rows (not
  used). Not the PG27UCWM ($1,699, already in the set), the
  PG32UCWM ($1,399, already in the set), the PG27UCDMR
  ($1,299, Out of Stock) or the PG27AQDM-R (QHD, $599 sale).
- Skipped this batch, list-only: Lenovo Tab P12 (2023 tablet,
  Android 13, Dimensity 7050 — no Lenovo US product page, no
  Lenovo-direct feed row, only marketplace/old-stock rows in
  the Tab P12 feed round; no longer sold at Lenovo US,
  effectively discontinued in the US; no clean current US
  price to pin); Lenovo Yoga Tab Gen 1 ZAG60266US ($659.99 at
  Lenovo direct — superseded by the Yoga Tab Gen 2, excluded
  per the batch 28 Fenix 8 precedent); Lenovo ThinkPad
  Universal USB-C Dock 40AY0090US (no Lenovo US direct price
  surfaced; reseller prices conflict $148.99–$309; 2021
  product); Alienware AW720M ($79.99 — 2022 mouse, Dell US
  direct price unconfirmed, no UPC surfaced); ASUS ROG Delta
  original (no current ASUS row — likely discontinued at ASUS
  US); the remaining ASUS/HP/Dell held candidates listed in
  DECISIONS 051 (not yet swept).
- Eval on the new snapshot: 170 models, 81 verified identifiers,
  5 with quotes, 8 total quotes, 0 identifier-matched, 8
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 165 → 170, verified 80 → 81, for the
  continuous expansion; the pending set gains the 4 new pending
  keys: lenovo-yoga-tab-gen-2-cosmic-blue,
  lenovo-idea-tab-luna-grey, lenovo-idea-tab-plus-cloud-grey,
  asus-rog-swift-oled-pg27ucdm-black).

## 069 — 2026-11-06: Expansion batch 30 — 170 → 175 models (DECISIONS 052)

- Membership check (against the 170-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): Galaxy Watch9 — NO MATCH (the
  set has no Samsung watch at all; the only Samsung entries are
  the three Buds lines); Galaxy Watch8 Classic — NO MATCH (no
  Classic watch in the set); Galaxy Watch Ultra2 — NO MATCH (no
  Ultra watch in the set); Galaxy Tab S11 — NO MATCH (no Samsung
  tablet in the set; the set's tablets are Lenovo and Apple
  only); Galaxy Tab S10 FE — NO MATCH (no FE tablet in the set).
  UPC cross-check: 198957093562 (Watch8 Classic), 198957393730
  (Ultra2) and 887276992266 (Tab S10 FE) match nothing in the
  set; 198957310546 (Watch9 candidate) and any Tab S11 code are
  not recorded. No candidate was dropped by the membership
  check. The five are the Samsung US current-catalog lines in
  the three in-scope categories (earbuds were swept first and
  produced no addable model — see skipped list below); the
  Samsung US buy pages all return price data on fresh reads.
- Samsung Galaxy Watch9 40mm Bluetooth, Graphite
  (SM-L340NZKAXAA) — identifiers PENDING: the candidate UPC
  198957310546 appears only in Samsung's own Wearables MSRP
  Price List (July 2026: SM-L340NZKAXAA, Galaxy Watch9 40mm BT
  - Graphite, New, $379.99, UPC 198957310546) — no second
  independent source was found (the Best Buy page text states
  no UPC; web search returns nothing else for the code), so
  identifiers stay empty per the strict two-source rule — same
  call as batch 2's Watch Ultra 4. Not copied: 198957310546
  (single-source candidate). MPN confirmed by the Samsung US
  buy-page URL (galaxy-watch9-40mm-graphite-bluetooth-sku-
  sm-l340nzkaxaa) + Best Buy US (Model SM-L340NZKAXAA, SKU
  6684173) + Abt (SM-L340NZKAXAA, $379.99). Quotes (3): Samsung
  $379.99 (US buy page JSON-LD read fresh 2026-11-06 21:35 UTC,
  InStock; feed brand_direct row agrees; 40mm, Snapdragon Wear
  Elite, 390mAh, Sport Band S/M, Wear OS 7, 3,000-nit display);
  Best Buy $379.99 (page read fresh 2026-11-06 21:35 UTC,
  InStock, Sold by Best Buy); Abt $379.99 (search-index read).
  Excluded: the feed's Best Buy $409.26 row (stale vs the fresh
  $379.99 page read) and the $299.99 / $349.99 figures in older
  coverage (Watch8 prices, not Watch9 — the Watch9 launched
  Aug 7, 2026 at $379.99). Not the 44mm Graphite SM-L350NZKAXAA
  ($409.99), the 40mm LTE SM-L345UZKAXAA ($429.99) or the Cream
  SM-L340NZEAXAA (UPC 198957310430).
- Samsung Galaxy Watch8 Classic 46mm Wi-Fi/Bluetooth, Black
  (SM-L500NZKAXAA) — identifiers VERIFIED: UPC 198957093562 +
  MPN SM-L500NZKAXAA (Samsung Wearables MSRP Price Lists, Sep
  2025, Dec 2025, Mar 2026 and Jun 2026 editions all agree for
  SM-L500NZKAXAA, Galaxy Watch8 Classic BT - Black, $499.99,
  UPC 198957093562, + eBay product identifiers, GTIN
  0198957093562, the same code, agree). Quotes (2): Samsung
  $499.99 (US buy page JSON-LD read fresh 2026-11-06 21:35 UTC,
  InStock; feed brand_direct row agrees; 46mm, rotating bezel,
  Exynos W1000, 445mAh, 64GB, stainless steel); Best Buy
  $499.99 (search-index page read, new-unit page SKU 13170487,
  Model SM-L500NZKAXAA). Note: memeburn reported $419.99 at
  Samsung on Sep 24, 2026 — the fresh page read today says
  $499.99, so $419.99 looks like an ended sale; re-check next
  refresh. Not the LTE SM-L505UZKAXAA ($549.99, UPC
  198957093579) or the White SM-L500NZWAXAA (UPC 198957106224).
  There is no Watch9 Classic (Samsung confirmed no Classic in
  the 2026 lineup), so the Watch8 Classic stays the current
  Classic.
- Samsung Galaxy Watch Ultra2 47mm LTE, Titanium Silver
  (SM-L715UZSAXAA) — identifiers VERIFIED: UPC 198957393730 +
  MPN SM-L715UZSAXAA (Samsung Wearables MSRP Price List, July
  2026: SM-L715UZSAXAA, Galaxy Watch Ultra 2 - Titanium Silver,
  New, $699.99, UPC 198957393730, + the T-Mobile for Business
  product URL carries the same code as its sku,
  product_default_group...198957393730 — the same URL-sku
  pattern as the Buds4 Pro precedent, DECISIONS 009). Quotes
  (3): Samsung $699.99 (US buy page JSON-LD read fresh
  2026-11-06 21:35 UTC, InStock; feed brand_direct row agrees;
  47mm titanium, 800mAh, 5,000-nit display, Snapdragon Wear
  Elite, Marine Band, IP69K / 10 ATM); Best Buy $699.99
  (search-index page read, SKU 6684221, Model SM-L715UZSAXAA);
  Abt $699.99 (search-index read). Excluded: the feed's Best
  Buy $737.52 row (conflicts with the fresh $699.99 page read —
  stale). Not the Titanium Gray SM-L715UZKAXAA (UPC
  198957393792, $699.99) or the original Galaxy Watch Ultra
  SM-L705 (2024, $649.99 list, now $449.99 sale — previous
  generation).
- Samsung Galaxy Tab S11 11-inch 128GB Wi-Fi, Gray
  (SM-X730NZAAXAR) — identifiers PENDING: no UPC surfaced for
  SM-X730NZAAXAR in any source read, so identifiers stay empty
  per the strict two-source rule. Not copied: nothing — no
  candidate code surfaced for this part. (Samsung's April 2026
  tablet MSRP PDF lists the Enterprise 128GB SM-X730NZAAN20,
  UPC 198957257360, and the 256GB Gray SM-X730NZAEXAR, UPC
  198957230189, but not the consumer 128GB Gray; the
  810210911580 / 810210913805 UPCs belong to Best Buy bundle
  listings for the Canada part SM-X730NZAAXAC with an SD card.)
  Quotes (4): Samsung $999.99 (US buy page JSON-LD read fresh
  2026-11-06 21:35 UTC, InStock — the page read was the Silver
  variant at $999.99; Gray matches at Best Buy and NFM;
  11-inch Dynamic AMOLED 2X 120Hz, Dimensity 9400+, 12GB/128GB,
  S Pen included, IP68); Best Buy $999.99 (page read fresh
  2026-11-06 21:35 UTC, InStock, Sold by Best Buy, SKU 6641206,
  Model SM-X730NZAAXAR); NFM $999.99 (feed authorized_retailer
  row — suspected; not page-verified); Macy's $899.99 (feed
  authorized_retailer row — suspected; not page-verified).
  Correction vs earlier reports: the $799.99 launch price rose
  to $899.99 (Apr 2026) and $999.99 now; the $659 sale price is
  an Amazon-only deal (excluded, no Amazon touch). Not the
  256GB ($1,099.99) or 512GB ($1,299.99) or the Tab S11 Ultra
  ($1,199.99+).
- Samsung Galaxy Tab S10 FE 10.9-inch 128GB Wi-Fi, Gray
  (SM-X520NZAAXAR) — identifiers VERIFIED: UPC 887276992266 +
  MPN SM-X520NZAAXAR (Samsung Galaxy Tablet MSRP Price Lists,
  Mar, Jun, Sep, Dec 2025 and Mar, Apr 2026 editions all agree:
  SM-X520NZAAXAR, Galaxy Tab S10 FE 8+128GB (Wi-Fi) Gray,
  $499.99, UPC 887276992266, + manuals.plus mirror of Samsung's
  June 2025 list, same code. Note for a later session: the
  mirror traces to the same Samsung document, so the
  verification rests primarily on Samsung's own repeated
  publication across six editions over 14 months, with zero
  conflicting codes found anywhere.) Quotes (3): Samsung
  $549.99 (US buy page JSON-LD, search-index read 2026-11-06,
  InStock; 10.9-inch WUXGA+ 90Hz, Exynos 1580, 8GB/128GB, S Pen
  included, IP68); Best Buy $549.99 (page read fresh 2026-11-06
  21:36 UTC, InStock, Sold by Best Buy, SKU 6618942); BJ's
  $529.99 (feed authorized_retailer row — suspected; not
  page-verified). Note: Samsung's MSRP list still shows $499.99
  (May 2026) but the current Samsung US and Best Buy price is
  $549.99 — the list price rose; re-check next refresh.
  Excluded: Target's $449.99 / $394.99 'Global Model' row
  (non-US, DECISIONS 021). Not the 5G SM-X528UZAA ($685.99) or
  the 256GB SM-X520NZAEXAR ($589.99 MSRP) or the Tab S10 FE+
  13.1-inch (SM-X620NZAAXAR, $649.99 MSRP).
- Skipped this batch, list-only: Galaxy Buds3 Pro, Silver
  (SM-R630NZAAXAR) — no longer in the Samsung US current
  catalog (the samsung.com/us product page redirects; last-gen,
  superseded by the Buds4 Pro already in the set); still sold
  new at Best Buy ($144.95 sale vs $249.99 list) and AT&T
  ($249.99), but fails the DECISIONS 011 current-catalog test;
  Galaxy Buds Core (SM-R410) — no Samsung US listing and no US
  retailer row (LatAm shop.samsung.com SM-R410NZKA and MEA
  Ayoub SM-R410NZKAMEA only); not sold in the US; Galaxy Watch8
  40mm (superseded by the Watch9, excluded per the batch 28
  Fenix 8 precedent); Galaxy Tab S11 Ultra 256GB Gray
  (SM-X930NZAAXAR, UPC 198957230080, $1,199.99 — held for a
  later batch); Galaxy Tab A11+ 128GB Gray (SM-X230NZAIXAR, UPC
  198957270390, $249.99 MSRP — held for a later batch); Galaxy
  Tab S10 FE+ 13.1-inch Gray (SM-X620NZAAXAR, UPC 887276992563,
  $649.99 MSRP — held for a later batch). No phones and no TVs
  were considered (new categories, DECISIONS 016).
- Eval on the new snapshot: 175 models, 84 verified identifiers,
  5 with quotes, 15 total quotes, 0 identifier-matched, 15
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 170 → 175, verified 81 → 84, for the
  continuous expansion; the pending set gains the 2 new pending
  keys: samsung-galaxy-watch9-40mm-graphite,
  samsung-galaxy-tab-s11-128gb-gray).

## 070 — 2026-11-06: Expansion batch 31 — 175 → 180 models (DECISIONS 053)

- Membership check (against the 175-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): Galaxy Tab S11 Ultra — NO MATCH
  (no S11 Ultra in the set; SM-X930NZAAXAR and 198957230080 match
  nothing); Galaxy Tab A11+ — NO MATCH (no A11+ in the set;
  SM-X230NZAIXAR and 198957270390 match nothing); Galaxy Tab S10
  FE+ — NO MATCH as an entry (the only hits for SM-X620NZAAXAR /
  "S10 FE+" are the mention inside the Tab S10 FE entry's notes
  — "Not the Tab S10 FE+ 13.1-inch (SM-X620NZAAXAR, $649.99
  MSRP)" — which is a cross-reference, not a catalog entry; no
  EvalProduct key samsung-galaxy-tab-s10-fe-plus exists, and
  887276992563 matches nothing); Galaxy Buds3 Pro — NO MATCH in
  the set but fails the current-catalog test (see skipped list);
  Galaxy Buds3 base — NO MATCH in the set (the one "Galaxy
  Buds3" hit is the Buds3 FE model name; SM-R530 matches
  nothing) but fails the current-catalog test; Galaxy Tab S9 FE
  — NO MATCH (SM-X510 matches nothing) but fails the
  current-catalog test; Galaxy Tab A9+ — NO MATCH (SM-X210
  matches nothing) but fails the current-catalog test; Garmin
  Forerunner 165 — NO MATCH (no 165 in the set; the set's
  Forerunners are the 570 only); Garmin Edge 850 — NO MATCH (no
  850 in the set; the set's Edges are the 1050 only); Garmin
  Instinct 3 — NO MATCH (checked, held for a later batch). UPC
  cross-check: 198957270390 (A11+), 887276992563 (S10 FE+),
  753759326593 (Forerunner 165) and 753759356644 (Edge 850) match
  nothing in the set; 198957230080 (S11 Ultra candidate) is not
  recorded. No candidate was dropped by the membership check.
- Samsung Galaxy Tab S11 Ultra 14.6-inch 256GB Wi-Fi, Gray
  (SM-X930NZAAXAR) — identifiers PENDING: the candidate UPC
  198957230080 appears only in Samsung's own Galaxy Tablet MSRP
  Price Lists (Sep, Dec 2025 and Mar, May 2026 editions all
  agree: SM-X930NZAAXAR, Galaxy Tab S11 Ultra 12+256GB (Wi-Fi)
  Gray, $1,199.99, UPC 198957230080) — no second independent
  source was found (the Quill page states no UPC; web search
  returns nothing else for the code), so identifiers stay empty
  per the strict two-source rule — same call as batch 30's
  Watch9. Not copied: 198957230080 (single-source candidate).
  MPN confirmed by the Samsung US buy-page URL
  (galaxy-tab-s11-ultra-256gb-gray-wi-fi-sku-sm-x930nzaaxar) +
  Best Buy US (Model SM-X930NZAAXAR, SKU 6641197) + Quill
  (Model SM-X930NZAAXAR). Quotes (3): Samsung $1,299.99 (US buy
  page JSON-LD read fresh 2026-11-06 21:42 UTC, InStock;
  14.6-inch Dynamic AMOLED 2X, Dimensity 9400+, 12GB/256GB, S
  Pen included, IP68, 11,600mAh, up to 23 hours video); Best Buy
  $1,299.99 (page read fresh 2026-11-06 21:42 UTC, InStock, Sold
  by Best Buy); Quill $1,320.99 (page read fresh 2026-11-06
  21:44 UTC, Out of stock). Note: the $1,199.99 MSRP (Samsung's
  May 2026 list) is stale vs the current $1,299.99 at Samsung US
  and Best Buy — the list price rose; re-check next refresh.
  Excluded: the feed's Quill $1,281.99 row (stale vs the fresh
  $1,320.99 page read) and the Newegg $1,129.99 / $1,944.52 rows
  (unverified marketplace-style listings). Not the 512GB Gray
  (SM-X930NZAEXAR, UPC 198957230066, $1,399.99 MSRP) or the 1TB
  Silver (SM-X930NZSIXAR, $1,899.99).
- Samsung Galaxy Tab A11+ 11-inch 128GB Wi-Fi, Gray
  (SM-X230NZAIXAR) — identifiers VERIFIED: UPC 198957270390 +
  MPN SM-X230NZAIXAR (Samsung Galaxy Tablet MSRP Price Lists,
  Dec 2025 and May 2026 editions agree: SM-X230NZAIXAR, Galaxy
  Tab A11+ 6+128GB (Wi-Fi) Gray, $249.99, UPC 198957270390, +
  eBay product identifiers, MPN SM-X230NZAIXAR, UPC 198957270390,
  Gray, 128GB, agree). Quotes (3): Samsung $299.99 (US buy page
  JSON-LD read fresh 2026-11-06 21:42 UTC, InStock; 11-inch
  WUXGA 90Hz, MediaTek Dimensity 7300, 6GB/128GB, microSD to
  2TB, quad speakers, Android 16); Best Buy $299.99 (page read
  fresh 2026-11-06 21:43 UTC, InStock, Sold by Best Buy, SKU
  6665037, Model SM-X230NZAIXAR); Walmart $299.99 (feed
  authorized_retailer row — suspected; not page-verified). Note:
  the $249.99 MSRP is stale vs the current $299.99 at Samsung US
  and Best Buy — the list price rose; re-check next refresh.
  Not the 256GB Gray (SM-X230NZATXAR, UPC 198957270383, $329.99
  MSRP) or the 5G Unlocked (SM-X238UZAAXAA, $279.99 MSRP) or the
  Silver (SM-X230NZSIXAR).
- Samsung Galaxy Tab S10 FE+ 13.1-inch 128GB Wi-Fi, Gray
  (SM-X620NZAAXAR) — identifiers VERIFIED: UPC 887276992563 +
  MPN SM-X620NZAAXAR (Samsung Galaxy Tablet MSRP Price Lists,
  Mar, Jun, Sep, Dec 2025 and Mar, Apr, May 2026 editions all
  agree: SM-X620NZAAXAR, Galaxy Tab S10 FE+ 8+128GB (Wi-Fi)
  Gray, $649.99, UPC 887276992563, + manuals.plus mirror of
  Samsung's June 2025 list, same code — the same verification
  pattern as batch 30's Tab S10 FE). Quotes (3): Samsung $699.99
  (US buy page JSON-LD read fresh 2026-11-06 21:42 UTC, InStock;
  13.1-inch WQXGA 90Hz, Exynos 1580, 8GB/128GB, S Pen included,
  IP68); Best Buy $699.99 (search-index page read, InStock, Sold
  by Best Buy, SKU 6618945, Model SM-X620NZAAXAR); bkstr $699.99
  (feed authorized_retailer row — suspected; not
  page-verified). Note: the $649.99 MSRP is stale vs the current
  $699.99 at Samsung US and Best Buy — the list price rose;
  re-check next refresh. Excluded: the antonline marketplace
  rows ($549.99 / $705.41, Best Buy marketplace seller,
  DECISIONS 021) and the shopabunda $540 "International Model"
  row (non-US, DECISIONS 021). Not the 256GB Gray (SM-X620NZAEXAR,
  UPC 887276992556, $819.99) or the Blue (SM-X620NLBAXAR) or
  Silver (SM-X620NZSAXAR).
- Garmin Forerunner 165 43mm, Black with Slate Gray band,
  non-Music (010-02863-20) — identifiers VERIFIED: UPC
  753759326593 + MPN 010-02863-20 (Snapklik, Model 010-02863-20,
  UPC 753759326593, + Cycle Superstore barcodes, 753759326593, +
  Evolution Bikes, SKU 010-02863-20, EAN 753759326593, agree).
  MPN corroborated by Garmin US (product URL pn/010-02863-20) +
  Running Warehouse (Stock # 010-02863-20) + Focus Camera +
  P.C. Richard (010-02863-20 in the URL). Correction: the base
  Black MPN is 010-02863-20, not 010-02863-00 — the -00 suffix
  does not exist for this line. Quotes (3): Garmin direct
  $249.99 (US store page JSON-LD read fresh 2026-11-06 21:44
  UTC; the page read states no availability — stock unconfirmed
  at Garmin direct); Crutchfield $249.99 (search-index page
  read, InStock); Running Warehouse $249.99 (search-index page
  read, In Stock 4+). 43mm AMOLED GPS running watch, 1.2-inch
  display, up to 11 days smartwatch battery, launched Feb 2024.
  Excluded: the Best Buy bundle rows ($254.99 bundles, not the
  bare watch) and the feed's new_item_marketplace $249.99 row.
  Not the Music edition (010-02863-30, $299.99) or the Mist Gray
  (010-02863-21).
- Garmin Edge 850, Device only, Black (010-03023-00) —
  identifiers VERIFIED: UPC 753759356644 + MPN 010-03023-00
  (HeartRateMonitorsUSA MPN/UPC table, Edge 850, 010-03023-00,
  UPC 753759356644, $599.99, + The Pro's Closet, mpn
  010-03023-00, upc 753759356644, agree). MPN corroborated by
  Garmin US (product URL pn/010-03023-00) + Best Buy US (Model
  010-03023-00, SKU 6665042) + BikeTiresDirect (Mfg PartNum
  010-03023-00). Quotes (3): Garmin direct $599.99 (US store
  page JSON-LD read fresh 2026-11-06 21:44 UTC; the page read
  states no availability — stock unconfirmed at Garmin direct);
  Best Buy $599.99 (search-index page read, InStock, Sold by
  Best Buy); BikeTiresDirect $599.99 (search-index page read,
  JSON-LD InStock); Sun & Ski $599.99 (feed authorized_retailer
  row — suspected; not page-verified). Compact GPS cycling
  computer, 2.7-inch color touchscreen + buttons, Garmin Pay,
  speaker / bike bell, up to 12 hours demanding / 36 hours
  battery saver, launched Sep 9, 2025 (Garmin launch release,
  $599.99 US). Single SKU — no color or size variants.
- Skipped this batch, list-only: Galaxy Buds3 base — the
  samsung.com/us/mobile-audio/galaxy-buds3/buy/ page redirects
  to the Buds4 Pro page (out of the Samsung US current catalog,
  same as the Buds3 Pro in batch 30); Target still lists the
  Buds3 at $179.98 but Samsung direct is gone, so it fails the
  DECISIONS 011 current-catalog test; Galaxy Tab S9 FE
  (SM-X510) — the samsung.com/us/tablets/galaxy-tab-s9-fe/buy/
  page redirects to the Tab S10 FE page (out of the current
  catalog, superseded by the S10 FE); Galaxy Tab A9+
  (SM-X210) — the samsung.com/us/tablets/galaxy-tab-a9-plus/buy/
  page redirects to the Tab A11+ page (out of the current
  catalog, superseded by the A11+); Galaxy Buds3 Pro, Silver
  (SM-R630NZAAXAR) — still out of the Samsung US catalog (batch
  30); Galaxy Buds Core (SM-R410) — still not sold in the US
  (batch 30); Galaxy Watch8 40mm (superseded by the Watch9);
  Garmin Instinct 3 — held for a later batch (feed shows Garmin
  direct rows: AMOLED 45mm Black 010-02936-00 $349.99, Solar
  45mm Black 010-02934-00 $349.99 with UPC 753759339500 from a
  distributor row, AMOLED 50mm Black 010-03020-00 $399.99,
  Solar 50mm Black 010-02935-00 $399.99); Garmin dash cams — not
  yet swept. No phones and no TVs were considered (new
  categories, DECISIONS 016).
- Eval on the new snapshot: 180 models, 88 verified identifiers,
  5 with quotes, 15 total quotes, 0 identifier-matched, 15
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 175 → 180, verified 84 → 88, for the
  continuous expansion; the pending set gains the 1 new pending
  key: samsung-galaxy-tab-s11-ultra-256gb-gray).

## 071 — 2026-11-06: Expansion batch 32 — 180 → 185 models (DECISIONS 054)

- Membership check (against the 180-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): Garmin Instinct 3 — NO MATCH
  (no Instinct 3 in the set; 010-02936-00 and 753759339487 match
  nothing); Garmin Dash Cam 67W — NO MATCH (no dash cam in the
  set; 010-02505-05 and 753759269395 match nothing) but skipped
  per DECISIONS 016 (see skipped list); Bose SoundLink Flex
  (2nd Gen) — NO MATCH (no SoundLink in the set; 887612-0100 and
  017817852470 match nothing); Bose SoundLink Plus — NO MATCH
  (894040-0100 and 017817857932 match nothing); Keychron K2 HE
  — NO MATCH (no K2 HE in the set; K2H-F1, 4895248889175 and
  4895248889199 match nothing); Dell UltraSharp U2725QE — NO
  MATCH (no U2725QE in the set; 95WRG and 884116484578 match
  nothing); ASUS ProArt PA279CRV — NO MATCH but held (see
  skipped list). No candidate was dropped by the membership
  check.
- Garmin Instinct 3 AMOLED 45mm, Black with Black Band
  (010-02936-00) — identifiers VERIFIED: UPC 753759339487 + MPN
  010-02936-00 (distributor row in the Meta Catalog feed, Mfg.
  Number 010-02936-00, UPC 753759339487, + DID Electrical, EAN
  0753759339487 — the EAN-13 form of the same code, agree; an
  Amazon US listing agreeing on the same code was read but not
  cited and not used). MPN corroborated by Garmin US (product
  URL pn/010-02936-00) + Abt (Model 010-02936-00). Quotes (3):
  Garmin direct $349.99 (US store page JSON-LD read fresh
  2026-11-06 21:48 UTC; the page read states no availability —
  stock unconfirmed at Garmin direct); Abt $332.99 (page read
  fresh 2026-11-06 21:50 UTC, JSON-LD InStock, Comp. Value
  $349.99); The GPS Store $349.99 (feed authorized_retailer row
  — suspected; not page-verified). 45mm AMOLED GPS smartwatch,
  1.2-inch display, built-in LED flashlight, up to 18 days
  smartwatch battery, launched Jan 2025. Excluded: the feed's
  $199.99 brand_direct row (a UK shop, zenithwellness.co.uk —
  non-US, DECISIONS 021) and the Kohl's $349.99 Neotropic row
  (different colorway). Not the Solar 45mm Black (010-02934-00,
  $349.99) or the AMOLED 50mm Black (010-03020-00, $399.99) or
  the Solar 50mm Black (010-02935-00, $399.99).
- Bose SoundLink Flex (2nd Gen), Black (887612-0100) —
  identifiers VERIFIED: UPC 017817852470 + MPN 887612-0100
  (B&H Photo, 887612-0100, Black, UPC 017817852470, $159.00
  InStock, page read 2026-11-06 21:52 UTC, + Volza Peru import
  records, Bose 887612-0100, SPKR SOUNDLINK FLEX BLACK, ITEM
  NUMBER 017817852470, filings Dec 2024–Mar 2025, agree; an
  Amazon US listing agreeing on the same code was read but not
  cited and not used). MPN corroborated by Abt (887612-0100,
  Black) + Crutchfield (MFR # 887612-0100, Black). Quotes (3):
  Bose direct $159.00 (feed brand_direct rows — suspected; the
  bose.com page text read 2026-11-06 21:49 UTC shows no price);
  Abt $159.00 (page read fresh 2026-11-06 21:50 UTC, JSON-LD
  InStock); B&H $159.00 (page read fresh 2026-11-06 21:52 UTC,
  JSON-LD InStock). Portable Bluetooth speaker, IP67, Bluetooth
  5.3, up to 12 hours battery, PositionIQ, launched Sep 2024.
  Excluded: a $119.00 (was $159.00) authorized_retailer row shown
  in the CLI preview but absent from the saved raw file — not
  used, since it cannot be traced to a merchant or URL; and the
  Sam's Club $139.00 Blue Dusk row (different colorway). Not the
  Blue Dusk (887612-0200, UPC 017817852487) or the Sandstone
  (887612-0300, UPC 017817852616) or the Alpine Sage
  (887612-0400, UPC 017817852494).
- Bose SoundLink Plus, Black (894040-0100) — identifiers
  VERIFIED: UPC 017817857932 + MPN 894040-0100 (B&H Photo,
  894040-0100, Bose Black, UPC 017817857932, page read
  2026-11-06 21:52 UTC, + manuals.plus spec table, Model Number
  894040-0100, UPC 017817857932, agree; an Amazon US listing
  agreeing on the same code was read but not cited and not
  used). MPN corroborated by Abt (894040-0100, Black) + Newegg
  (model and part number 894040-0100, Black). Quotes (3): Bose
  direct $269.00 (feed brand_direct row — suspected; not
  page-read this round); B&H $179.00 (page read fresh
  2026-11-06 21:52 UTC, JSON-LD InStock, Holiday Savings $90 off
  $269.00); Abt $179.00 (page read fresh 2026-11-06 21:52 UTC,
  JSON-LD InStock, manufacturer rebate ends 11/08/2026, Comp.
  Value $269.00). Note: the $179.00 is a sale/rebate price ending
  Nov 8 — re-check next refresh. Portable Bluetooth speaker,
  IP67, Bluetooth 5.4, up to 20 hours battery, USB-C power-bank
  output, launched Jun 2025. Excluded: the feed's drop_shipper
  rows ($297.49 / $362.83, DECISIONS 021) and the $272.99
  Macy's/Best Buy bundle rows (bundles, not the bare speaker).
  Not the Blue Dusk or Sunset Peach — different SKUs.
- Keychron K2 HE, Special Edition, Black, Gateron Double-Rail
  Magnetic Nebula Switch Version 1 (K2H-F1) — identifiers
  PENDING: EAN conflict with no tiebreak — the Keychron
  official store public product JSON (browser-verified
  2026-11-06) gives the Special Edition / Black / Nebula Switch
  V1 variant (SKU K2H-F1, price $139.99, available: true)
  barcode 4895248889175, while B&H Photo lists the same SKU
  K2H-F1 with EAN 4895248889199. No third source surfaced for
  either code and neither code appears in the other's source, so
  identifiers stay empty per the strict two-source rule —
  re-check next refresh. Not copied: 4895248889175 or
  4895248889199 (conflicted candidates). Quotes (3): Keychron
  direct $139.99 (official store JSON, available: true; 75%
  ANSI, QMK, Hall Effect, 2.4 GHz / Bluetooth 5.2 / USB-C, 4000
  mAh, up to 110 hours); B&H $139.99 (search-index page read,
  Temporarily Out of Stock, expected 7–14 business days); Best
  Buy $129.99 (feed authorized_retailer row — suspected; the
  listing title names no edition or switch version and is most
  likely the Standard version, a different variant). Excluded:
  the Best Buy $199.99 Concrete Edition row (different variant)
  and the feed's Newegg $255.82 / $272.75 rows (third-party
  inflated prices, DECISIONS 021). Not the Standard Version
  Black (K2H-J1, $129.99, currently unavailable at Keychron) or
  the Special Edition White (K2H-Q1) or the Resin Edition
  ($199.99) or the V2-switch variants (K2H-J1G / K2H-F1G).
- Dell UltraSharp 27 4K Thunderbolt Hub Monitor U2725QE, Silver
  (MPN 95WRG) — identifiers PENDING: the candidate UPC
  884116484578 appears only at B&H Photo (U2725QE spec page,
  $649.99 InStock) — the only other hit, Tanotis, reproduces
  B&H's spec text verbatim (same data lineage, not
  independent), and no second independent source surfaced, so
  identifiers stay empty per the strict two-source rule — same
  call as batch 30's Watch9 and batch 31's Tab S11 Ultra. Not
  copied: 884116484578 (single-source candidate). MPN 95WRG
  confirmed by the Dell US page (Manufacturer Part Number
  95WRG); SHI lists Mfr Part # DELL-U2725QE. Quotes (3): Dell
  direct $849.99 (feed row — suspected; the dell.com page read
  2026-11-06 21:50 UTC confirms the model and specs but shows
  no price in text); B&H $649.99 (search-index page read,
  JSON-LD InStock, was $799.99); Adorama $649.99 (search-index
  page read, JSON-LD BackOrder). Note the wide spread: Dell
  direct $849.99 vs street $649.99 — re-check the Dell direct
  price next refresh. 27-inch 4K UHD IPS Black, 120Hz,
  Thunderbolt 4 hub with up to 140W power delivery, 99% DCI-P3,
  DisplayHDR 600, KVM, launched early 2025. Excluded: the
  feed's beachcamera bundle rows (bundles, not the bare
  monitor) and the electroeshop $1,157.65 row (unverified
  seller). Distinct from the set's UltraSharp 32 4K U3225QE —
  the U2725QE is the 27-inch sibling.
- Skipped this batch, list-only: Garmin Dash Cam 67W — verified
  on its own terms (Garmin direct $259.99, US store page
  JSON-LD read fresh 2026-11-06 21:49 UTC; UPC 753759269395 /
  MPN 010-02505-05, Garmin authorized-dealer price sheet + a
  second listing agree; Best Buy $279.99, page read fresh
  2026-11-06 21:50 UTC, JSON-LD InStock, SKU 12924707; GPS
  Nation $259.99 feed row — suspected, and its page says sold
  out) but NOT added: a dash cam is a camera and DECISIONS 016
  defers cameras to the category-expansion phase, so it stays
  list-only for that phase rather than opening a new category
  mid-Phase-1; the Dash Cam X-series (X110 $199.99, X210
  $299.99, X310 $399.99, all on garmin.com) is blocked by the
  same rule; ASUS ProArt Display PA279CRV — feed has no
  ASUS-direct row and the street rows are thin ($444.59
  authorized_retailer, $785 marketplace), held for a later
  batch; the remaining Instinct 3 variants (Solar 45mm
  010-02934-00, AMOLED 50mm 010-03020-00, Solar 50mm
  010-02935-00) are different SKUs, not pinned. No phones and no
  TVs were considered (new categories, DECISIONS 016).
- Eval on the new snapshot: 185 models, 91 verified identifiers,
  5 with quotes, 15 total quotes, 0 identifier-matched, 15
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 180 → 185, verified 88 → 91, for the
  continuous expansion; the pending set gains the 2 new pending
  keys: keychron-k2-he-special-black,
  dell-ultrasharp-27-4k-thunderbolt-hub-monitor-u2725qe).

## 072 — 2026-11-06: Expansion batch 33 — 185 → 190 models (DECISIONS 055)

- Membership check (against the 185-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): Bose SoundLink Max — NO MATCH
  (no SoundLink Max in the set; 883848-0100 and 017817848817
  match nothing); Bose QuietComfort Headphones — NO MATCH (no
  plain QuietComfort Headphones in the set — the set has the
  QuietComfort Ultra Headphones 2nd Gen, a different model;
  884367-0100 and 017817848961 match nothing; 880066-0100 is the
  QC Ultra 1st Gen, checked and not used); Keychron K2 Max — NO
  MATCH (no K2 Max in the set; K2M-C4, K2M-A1, K2M-J3 and
  4895248880271 match nothing); ASUS ProArt PA279CRV — NO MATCH
  (no PA279CRV in the set; PA279CRV and 195553951531 match
  nothing); HyperX Cloud III Black — NO MATCH (the set has the
  Cloud III Black-Red 727A9AA and the Cloud III S Wireless
  Black-Red, both different SKUs; 727A8AA and 197029008220 match
  nothing); Microsoft Bluetooth Ergonomic Mouse — NO MATCH but
  skipped (see skipped list); Dell UltraSharp U3425WE — NO MATCH
  but held (see skipped list). No candidate was dropped by the
  membership check.
- Bose SoundLink Max, Black (883848-0100) — identifiers VERIFIED:
  UPC 017817848817 + MPN 883848-0100 (Adorama spec table, MFR
  883848-0100, Black Speaker UPC 017817848817, Blue Dusk
  017817848824, + Layup, Model 883848-0100, UPC 017817848817,
  agree; Amazon US and eBay listings agreeing on the same code
  were read but not cited and not used). Quotes (3): Bose direct
  $399.00 list / $329.00 sale (feed brand_direct rows —
  suspected; the bose.com page text shows no price, same as
  batch 32's Flex); Adorama $399.00 (page read fresh 2026-11-06
  21:58 UTC, SKU BO8838480100, MFR 883848-0100, 4.7/5 from 912
  reviews); Abt $399.00 (search-index read, JSON-LD InStock,
  Model 883848-0100). Portable Bluetooth speaker, IP67, Bluetooth
  5.3, up to 20 hours battery, USB-C power-bank output, removable
  rope handle, launched May 2024. Excluded: the refurbished $319
  row; the Blue Dusk rows; the $402.99 bundle rows (speaker + aux
  cable + charger); the speaker-with-case UPCs 192223266810/803
  (different SKUs). Not the Blue Dusk (017817848824) — different
  SKU.
- Bose QuietComfort Headphones (2023), Black (884367-0100) —
  identifiers VERIFIED: UPC 017817848961 + MPN 884367-0100
  (Best Buy US specs, Model 884367-0100, UPC 017817848961, +
  Reverb bundle row, MPN 884367-0100-1K, UPC 17817848961 — the
  same code without its leading zero, + BuyAdvanced GTIN
  00017817848961 agree; VIP Outlet's SKU VIP017817848961MN
  embeds the same code; an Amazon US listing agreeing on the
  same code was read but not cited and not used). MPN
  corroborated by Crutchfield (MFR # 884367-0100) + The Good
  Guys (Model 884367-0100). Quotes (2): Bose direct $359.00 list
  / $169.00 sale (feed brand_direct rows — suspected; the
  bose.com page read fresh 2026-11-06 21:59 UTC confirms the
  model — successor to the QuietComfort 45 — but shows no price;
  DealNews 2026-11-04, verified 2026-11-05, reports $169 matched
  at Target and Bose direct); Crutchfield $359.00 (search-index
  read, In stock, Item # 018QCHPBK, MFR # 884367-0100).
  Excluded: the Best Buy $225.00 JSON-LD row (page read fresh
  2026-11-06 21:58 UTC) — sold & shipped by GD Electronics, a
  marketplace seller (DECISIONS 021). The $169.00 is a Black
  Friday sale — re-check after the sale ends Nov 8. Over-ear
  wireless noise-cancelling headphones, up to 24 hours battery,
  Quiet/Aware modes, launched Sep 2023. Correction: 880066-0100
  is the QuietComfort Ultra (1st Gen), not the plain
  QuietComfort Headphones — the plain 2023 model is 884367-0100
  (corrected before pinning). Not the QuietComfort Headphones
  (2nd Gen, launched 2025) or the QuietComfort SC (884367-0900,
  soft case, Costco/Best Buy only) or the QuietComfort Ultra
  (880066-0100) — different models. Not the manuals.plus
  732262048246 (a -cr suffixed listing, different SKU).
- Keychron K2 Max, Black / RGB Backlight Aluminum Frame /
  Keychron Super Banana (K2M-C4) — identifiers PENDING: the
  Keychron official store public product JSON (read fresh
  2026-11-06 22:00 UTC) gives variant 41767535870041 (Black /
  RGB Backlight Aluminum Frame / Keychron Super Banana, SKU
  K2M-C4, $114.99, available: true) barcode 4895248880271, but
  no second independent source states that barcode — the B&H
  search surfaced no US row for K2M-C4, and the datagate.ee row
  is K2M-J3 (a different RGB/Black variant) — so identifiers
  stay empty per the strict two-source rule, same call as batch
  32's K2 HE. Not copied: 4895248880271 (single-source
  candidate). MPN K2M-C4 is Keychron-store-only, so it is not
  recorded either (0 MPN-only entries in the set). Quotes (1):
  Keychron direct $114.99 (official store JSON, available:
  true; 75% ANSI, QMK, 2.4 GHz / Bluetooth 5.1 / USB-C, 1000 Hz
  polling, hot-swappable, 4000 mAh, up to 190 hours, double-shot
  PBT keycaps). No second US retailer row surfaced for the exact
  K2M-C4 variant — Zenox HK (929 HKD) and PCCaseGear AU are
  non-US, and the feed's $124.99 ISO Layout Collection row is a
  different layout — so this entry carries a single quote;
  re-check for a second retailer quote next refresh. Not the
  K2M-A1 (White Backlight Banana, Amazon B0DXBM2TQM) or the
  K2M-J3 (RGB/Black) or the K2 Pro or the K2 Version 3 ($109.99
  ISO) — different variants/models.
- ASUS ProArt Display PA279CRV (PA279CRV, 90LM08E0-B01KB2) —
  identifiers VERIFIED: UPC 195553951531 + MPN PA279CRV (B&H
  Photo, PA279CRV, UPC 195553951531, $429.00 InStock, page read
  fresh 2026-11-06 21:57 UTC, + EPA ENERGY STAR registry,
  PA279CRV family, UPC Codes 195553951531, + EPEAT registry,
  PA279CRV, UPCs including 195553951531, agree. EPEAT lists
  several UPCs for the family — 195553951500, ...517, ...531,
  197105747869, 199291205994 — the B&H listing ties ...531 to
  the standalone US monitor, so ...531 is the recorded code;
  the others are not copied). Quotes (3): ASUS eShop $429.00
  (feed brand_direct row, shop.asus.com/us/90lm08e0-b01kb2);
  B&H $429.00 (page read fresh 2026-11-06 21:57 UTC, JSON-LD
  InStock); ASUS US product page $429.00 (feed brand_direct row
  — suspected; not page-read this round). This is the retry of
  the batch 32 hold: the hold reason is gone — the feed now
  carries ASUS-direct rows at $429.00 and B&H confirms the same
  price in stock, so the street rows are no longer thin.
  27-inch 4K UHD IPS, 99% DCI-P3 / 99% Adobe RGB, Delta E <2
  Calman Verified, USB-C 96W PD, DisplayHDR 400, daisy-chain
  DisplayPort out, launched 2023. Excluded: the PA279CRV-P
  $469.00 B&H row (different variant); the PA279CV $399.00 rows
  (the older model); the $499/$498.99 retailer rows; the $569
  (was $652.99) row; the $687.20 non-US row; the $785
  marketplace row.
- HyperX Cloud III Gaming Headset, Black (727A8AA) —
  identifiers PENDING: MPN 727A8AA is corroborated (HP US
  product page, Product # 727A8AA + Best Buy, Model 727A8AA, SKU
  6542541 + HyperX ROW atom feed, SKU 727A8AA, Black), but the
  only UPC found, 197029008220, is stated on Amazon-lineage
  listings only (Amazon US, UPC 197029008220, GTIN
  00197029008220; BuyAdvanced repeats the same Amazon-derived
  code) — and the set's Black-Red Cloud III (727A9AA) was left
  pending on exactly the same call, so identifiers stay empty
  per the strict two-source rule; re-check next refresh. Not
  copied: 197029008220 (single-lineage candidate). MPN 727A8AA
  is not recorded either (0 MPN-only entries in the set).
  Quotes (3): HP direct $99.99 (search-index read, $99.99 USD,
  Product # 727A8AA); Best Buy $69.99 Holiday Deal (page read
  fresh 2026-11-06 21:58 UTC, JSON-LD InStock, Sold by Best Buy,
  Comp. Value $99.99); CompSource $120.22 (search-index read,
  JSON-LD InStock, authorized HP dealer). The $69.99 is a
  Holiday Deal — re-check after the Early Black Friday event
  ends Nov 8. Wired gaming headset, 53mm angled drivers, DTS
  Headphone:X, 10mm detachable mic, USB-C/USB-A/3.5mm, launched
  2023. Not the Black-Red (727A9AA, already in the set as
  hyperx-cloud-iii-black-red) or the Cloud III Wireless (77Z45AA,
  $149.99 list / $99.99 sale at HP) or the Cloud III S Wireless
  ($179.99) — different SKUs/models.
- Skipped this batch, list-only: Microsoft Bluetooth Ergonomic
  Mouse — feed is messy after Microsoft's accessories exit:
  the Microsoft brand_direct row is Peach $107.98 (an odd,
  likely stale price), the clean rows are Incase ("Designed by
  Microsoft") $77.66/$78.58, and no clean Black US Microsoft
  row surfaced, so no variant could be pinned with confidence;
  the Microsoft Bluetooth Mouse Black $34.70 row is a different
  model with a single thin row — both stay list-only for a later
  batch; Dell UltraSharp 34 Curved Thunderbolt Hub Monitor
  U3425WE — feed has only bundle rows ($1,895.99 2-pack,
  $945 with cables), no clean standalone Dell-direct row, held
  for a later batch; Keychron K3 Max — no clean feed row
  surfaced (the K3 Max search returned the K3 Ultra 8K $109.99
  White instead), stays list-only; Keychron Q1 Max — no clean
  brand_direct row in the dedicated search ($317.29
  authorized_retailer row only), stays list-only; ASUS ProArt
  PA279CRV-P — $469.00, a different variant, not pinned; Garmin
  dash cams — blocked by DECISIONS 016 until the
  category-expansion phase. No phones and no TVs were
  considered (new categories, DECISIONS 016).
- Eval on the new snapshot: 190 models, 94 verified identifiers,
  5 with quotes, 12 total quotes, 0 identifier-matched, 12
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 185 → 190, verified 91 → 94, for the
  continuous expansion; the pending set gains the 2 new pending
  keys: keychron-k2-max-black-rgb-aluminum-banana,
  hyperx-cloud-iii-black).

## 073 — 2026-11-06: Expansion batch 34 — 190 → 195 models (DECISIONS 056)

- Membership check (against the 190-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): JBL Charge 6 — NO MATCH (no
  Charge 6 in the set; JBLCHARGE6BLKAM and 050036407441 match
  nothing — the single "Charge 6" hit in the catalog is a note
  inside the Flip 7 entry mentioning a Charge 6 + case bundle);
  Razer DeathAdder V4 Pro — NO MATCH (no DeathAdder in the set;
  RZ01-05330100-R3U1 and 840272920718 match nothing — the hits are
  notes inside the Viper V4 Pro entry naming the DeathAdder V4 Pro
  at $169.99); Anker Soundcore Boom 2 — NO MATCH (no Soundcore in
  the set; A3138011/A3138012 and 194644188276 match nothing);
  Garmin Venu 3 — NO MATCH (the set has the Venu 4, a different
  model; 010-02784-01 and 753759314743 match nothing); Keychron Q1
  Max — NO MATCH (no Q1 Max in the set; Q1M-M3 and 4895248870609
  match nothing — the single "Q1 Max" hit is a note inside the Q1
  Knob entry citing the $229.99 price range). ASUS ROG Keris II
  Ace — NO MATCH but skipped (see skipped list); Samsung Galaxy
  Buds Core — NO MATCH but skipped; Keychron K3 Max — NO MATCH
  but skipped; Corsair HS80 MAX — NO MATCH but skipped. No
  candidate was dropped by the membership check.
- JBL Charge 6, Black (JBLCHARGE6BLKAM) — identifiers PENDING:
  MPN JBLCHARGE6BLKAM is corroborated (Best Buy US Model
  JBLCHARGE6BLKAM, SKU 10736029, page read fresh 2026-11-06 22:05
  UTC, + Canex CA + Amazon US agree), but the only UPC found,
  050036407441, is stated on Amazon US (Model JBLCHARGE6BLKAM,
  UPC 050036407441) + Canex CA (SKU 050036407441 for
  JBLCHARGE6BLKAM) + an eBay refurbished listing (MPN
  JBLCHARGE6BLKAM-Z, UPC 050036407441) — no second US non-Amazon
  source states it for the exact JBLCHARGE6BLKAM variant, so
  identifiers stay empty per the strict two-source rule, same call
  as batch 33's K2 Max and Cloud III. Not copied: 050036407441
  (single-lineage candidate). MPN JBLCHARGE6BLKAM is not recorded
  either (0 MPN-only entries in the set). Quotes (5): JBL direct
  $199.95 list / $149.95 sale (feed brand_direct rows — suspected;
  the jbl.com page was not page-read this round); T-Mobile $199.99
  (feed brand_direct row); Dell $199.95 (feed brand_direct row);
  Sweetwater $199.95 list / $149.95 sale (feed authorized_retailer
  row); Crutchfield $149.95 (feed authorized_retailer row). The
  $149.95 is an Early Black Friday sale — re-check after the event
  ends Nov 8. Portable Bluetooth speaker, JBL Pro Sound with AI
  Sound Boost, up to 28 hours playtime (24h + 4h Playtime Boost),
  IP68 waterproof/dustproof/drop-proof (1 m onto concrete),
  Auracast multi-speaker, built-in powerbank, USB-C lossless
  audio, launched Apr 2025. Excluded: the Best Buy $149.95 JSON-LD
  row (page read fresh 2026-11-06 22:05 UTC) — sold & shipped by
  Electronic Express, a marketplace seller (DECISIONS 021); the
  Best Buy $157.45 rows (speaker + carrying case bundles); the
  $24,998 feed rows (bad data); the Woot $119.95 deal reported by
  SamMobile 2026-10-30 (not a feed row, not counted). Not the Flip
  7 (already in the set) or the Charge 5 — different models.
- Razer DeathAdder V4 Pro, Black (RZ01-05330100-R3U1) —
  identifiers VERIFIED: UPC 840272920718 + MPN RZ01-05330100-R3U1
  (Amazon US, Model RZ01-05330100-R3U1, UPC 840272920718, + Layup,
  Model RZ01-05330100-R3U1, UPC 840272920718, agree; Best Buy US
  confirms the MPN, Model RZ01-05330100-R3U1, SKU 6621764, page
  read fresh 2026-11-06 22:05 UTC; an Amazon US listing agreeing
  on the same code was read but not cited and not used for
  corroboration). Quotes (5): Razer direct $169.99 (feed
  brand_direct row); Newegg $169.99 (feed authorized_retailer
  row); Abt $169.99 (feed authorized_retailer row); NFM $166.99
  (feed authorized_retailer row); Best Buy $169.99 (page read fresh
  2026-11-06 22:05 UTC, SKU 6621764, 4.8/5 from 252 reviews).
  Ultra-lightweight wireless esports mouse, 56 g, Focus Pro 45K
  Optical Sensor Gen-2 (45,000 DPI), HyperSpeed Wireless Gen-2,
  first optical scroll wheel, Gen-4 optical switches, 8,000 Hz
  polling, up to 150 hours battery, launched Jul 2025. Not the
  White (RZ01-05330200-R3U1, $169.99) or the Esports Green Edition
  ($152.99 sale) or the NiKo Edition (RZ01-05330300-R3U1, $189.99)
  or the DeathAdder V3 Pro ($139.99 sale) or the DeathAdder
  Essential ($29.99) — different SKUs/models. Distinct from the
  set's Viper V4 Pro — the DeathAdder V4 Pro is Razer's ergonomic
  flagship, the Viper is the symmetrical line.
- Anker Soundcore Boom 2, Phantom Black (A3138) — identifiers
  VERIFIED (UPC-only): UPC 194644188276 (B&H Photo, A3138011,
  Phantom Black, UPC 194644188276, + Romanian importer label,
  r-c.ro, Boom 2, UPC 194644188276, agree; Amazon US, AnkerDirect,
  UPC 194644188276, states the same code but is not used for
  corroboration). MPN NOT recorded: B&H states A3138011 for the US
  Phantom Black while Target US (A-95002904) and the r-c.ro label
  state A3138012 — the two US sources disagree on the suffix, so
  no MPN is pinned (the UPC is shared across both suffixes; the
  set has 4 prior UPC-only entries). Quotes (3): soundcore direct
  $129.99 (soundcore.com page read fresh 2026-11-06 22:06 UTC,
  "Buy Now for $129.99" — this supersedes the feed's stale $139.99
  anker.com / us.anker.com rows); Target $99.99 (feed
  authorized_retailer row, sale vs the $139.99 list); Newegg
  $139.99 (feed authorized_retailer row). Portable Bluetooth
  speaker, 80W max (60W + BassUp 2.0), 50W racetrack subwoofer +
  dual 15W tweeters, 24-hour playtime, IPX7 waterproof and
  floatable, beat-synced RGB light show, PartyCast 2.0, built-in
  power bank, Bluetooth 5.3, USB-C, launched 2024. B&H lists it
  Temporarily Out of Stock. Not the Boom 2 Plus (140W, A3134,
  $250 list) or the Boom 2 Pro or the Soundcore 2 ($44.99) or the
  Motion Boom — different models. The first Anker/Soundcore
  speaker in the set — Anker previously entered only with chargers,
  hubs and a power bank.
- Garmin Venu 3, Black — Slate Stainless Steel Bezel, Black
  Case/Band (010-02784-01) — identifiers VERIFIED: UPC
  753759314743 + MPN 010-02784-01 (Petra US distributor, Vendor
  SKU 010-02784-01, UPC 753759314743, + PB Tech NZ, MPN
  010-02784-01, UPC 753759314743, + HeartRateMonitorsUSA MPN/UPC
  table, 010-02784-01, 753759314743, agree). Quotes (4): Dell
  $449.99 list / $299.99 sale (feed brand_direct row — the $299.99
  is a Dell sale, re-check next refresh); Kohl's $449.99 (feed
  authorized_retailer row, Black Case & Silicone Band); Best Buy
  $449.99 (feed authorized_retailer row, Stainless Steel and
  Black); Cabela's $449.99 (feed authorized_retailer row, Black
  45mm). 45mm AMOLED smartwatch, 1.4-inch display, up to 14 days
  battery, 30+ sports apps, calls from the wrist, 5 ATM, launched
  Sep 2023. Correction: 010-02784-00 is the Whitestone (UPC
  753759314736), not the Black — the Black is 010-02784-01
  (corrected before pinning). Not the Whitestone (010-02784-00) or
  the Venu 3S (41mm) or the Venu 4 (already in the set) —
  different SKUs/models.
- Keychron Q1 Max, Carbon Black / Fully Assembled Knob / Gateron
  Jupiter Brown (Q1M-M3) — identifiers PENDING: the Keychron
  official store public product JSON (read fresh 2026-11-06 22:07
  UTC) gives variant 40707102802009 (Fully Assembled Knob / Carbon
  Black / Gateron Jupiter Brown, SKU Q1M-M3, $229.99) barcode
  4895248870609, but no second independent source states that
  barcode — PB Tech lists UPC "-" for Q1M-M3, and the barcode
  search surfaced no second source — so identifiers stay empty per
  the strict two-source rule, same call as batch 33's K2 Max and
  K2 HE. Not copied: 4895248870609 (single-source candidate). MPN
  Q1M-M3 is corroborated (Keychron JSON + Best Buy Canada Model
  Q1M-M3 + PB Tech Manufacturer Part No Q1M-M3) but is not
  recorded either (0 MPN-only entries in the set). Quotes (3):
  Keychron direct $229.99 (feed brand_direct row); Best Buy
  $229.99 (page read fresh 2026-11-06 22:06 UTC, SKU 12683717,
  JSON-LD InStock, sold & shipped by Keychron — the brand itself);
  Newegg $317.29 (feed authorized_retailer row — higher than the
  $229.99 direct price, noted not used as the reference). This is
  the retry of the batch 33 hold: the hold reason is gone — the
  feed now carries Keychron-direct + Best Buy rows at $229.99,
  same pattern as the batch 33 PA279CRV retry. 75% ANSI full-metal
  QMK/VIA board, CNC aluminum, 2.4 GHz / Bluetooth 5.1 / USB-C,
  1000 Hz polling, hot-swappable Gateron Jupiter, 4000 mAh, KSA
  double-shot PBT keycaps, knob. Not the Q1M-M1 (Red, barcode
  4895248870593) or the Q1M-M4 (Banana, 4895248870616) or the
  Q1M-M3-UK (ISO) or the Q1M-M3-SW (Swiss, EAN 7640156523034) or
  the barebone Q1M-B1 ($209.99) or the Q1 HE ($239.99) or the Q1
  Pro ($149.99) or the Q1 Ultra 8K — different SKUs/models.
- Skipped this batch, list-only: ASUS ROG Keris II Ace Black —
  no clean brand_direct Black row in the dedicated search ($159.99
  authorized_retailer row + a $118.99 poor-quality row; the
  brand_direct rows are the Keris II Origin and the Keris Wireless
  AimPoint, different models); Samsung Galaxy Buds Core — no
  clean US row (Latin American Stock $103.33 row, a $7,999
  marketplace row, and Buds4 rows dominate the search); Keychron
  K3 Max — no K3 Max row surfaced at all (the search returned the
  K2 Max, the K3 Ultra 8K and the Q1 Max instead), stays
  list-only; Corsair HS80 MAX Black — no Black variant exists
  (the HS80 MAX comes in White and Steel Gray only; the Steel
  Gray rows conflict, $119.99 vs $149.99 at Corsair direct), stays
  list-only; Microsoft Bluetooth Ergonomic Mouse — carried over
  from batch 33, feed still messy after Microsoft's accessories
  exit, no clean Black US row; Dell UltraSharp 34 Curved
  Thunderbolt Hub Monitor U3425WE — carried over from batch 33,
  feed still bundle-only; Garmin dash cams — blocked by DECISIONS
  016 until the category-expansion phase. No phones and no TVs
  were considered (new categories, DECISIONS 016).
- Eval on the new snapshot: 195 models, 97 verified identifiers,
  5 with quotes, 20 total quotes, 0 identifier-matched, 20
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 190 → 195, verified 94 → 97, for the
  continuous expansion; the pending set gains the 2 new pending
  keys: jbl-charge-6-black, keychron-q1-max-carbon-black).

## 074 — 2026-11-06: Expansion batch 35 — 195 → 200 models (DECISIONS 057) — FINAL batch of the 175 → 200 leg

- Membership check (against the 195-model set in
  price_agent/catalog.py, by name, MPN and UPC — recorded here so
  a later session can repeat it): JBL Xtreme 4 — NO MATCH (no
  Xtreme 4 in the set; JBLXTREME4BLKAM and 050036398190 match
  nothing — the set's only Xtreme mention is the Flip 7 entry
  noting the Xtreme line); Razer Basilisk V3 Pro 35K — NO MATCH
  (no Basilisk in the set; RZ01-05240100-R3U1 matches nothing —
  the set's only Basilisk mention is a note inside the Viper V4
  Pro entry); Garmin Forerunner 265 — NO MATCH (the set has the
  Forerunner 570 and the fēnix 9, different models; 010-02810-00
  matches nothing); Corsair K70 CORE RGB — NO MATCH (the set has
  the K65 Plus Wireless, a different model; CH-910971E-NA matches
  nothing); ASUS ROG Keris II Ace — NO MATCH (the set has the
  Gladius IV Ace and the Harpe Mini Core, different models;
  90MP03N0-BMAA00 matches nothing). Anker Soundcore Boom 2 Plus —
  NO MATCH but skipped (see skipped list); Microsoft Bluetooth
  Ergonomic Mouse — NO MATCH but skipped; Dell UltraSharp 34
  Curved Thunderbolt Hub Monitor U3425WE — NO MATCH but skipped.
  No candidate was dropped by the membership check.
- JBL Xtreme 4, Black (JBLXTREME4BLKAM) — identifiers VERIFIED:
  UPC 050036398190 + MPN JBLXTREME4BLKAM (Amazon US, ASIN
  B0CTP191Z3, Model JBLXTREME4BLKAM, UPC 050036398190, GTIN
  11200130008129, + Ubuy, Model JBLXTREME4BLKAM, UPC 050036398190,
  GTIN 11200130008129, imported from US, agree; Best Buy US
  confirms the MPN, Model JBLXTREME4BLKAM, SKU 6582050). The
  manuals.plus code 094148673325 for JBLXTREME4BLKAM is a
  single-source conflict and was rejected, same pattern as the
  XM6 094148746326 rejection in batch 1; the Camo UPC
  050036398213 (Amazon US + Target US agree) is a different color
  and was not carried over. Quotes (3): JBL direct $379.95 list /
  $309.95 sale (feed brand_direct row); Target $379.99 (page read
  fresh 2026-11-06 22:12 UTC, OutOfStock, TCIN 90786749); Rock &
  Soul $379.99 (feed authorized_retailer row). Portable Bluetooth
  speaker, 100W RMS, up to 24 hours playtime + 6 hours Playtime
  Boost, IP67 waterproof/dustproof, Auracast multi-speaker,
  built-in powerbank, replaceable battery, USB-C, launched Feb
  2024. Excluded: the feed's Best Buy $299.99 row — page read
  fresh 2026-11-06 22:13 UTC shows SKU 12829838 sold & shipped
  by Simple Cell, Inc, a marketplace seller (DECISIONS 021); the
  Macy's $398.95 / $325.45 row (speaker + hard-shell case
  bundle); the $29,998 feed row (bad data). Not the Xtreme 3 or
  the Xtreme 5 — different models.
- Razer Basilisk V3 Pro 35K, Black (RZ01-05240100-R3U1) —
  identifiers PENDING: MPN RZ01-05240100-R3U1 is corroborated
  (Razer US direct URL + Amazon US ASIN B0DG837JYP + Best Buy US
  Model RZ01-05240100-R3U1 + manuals.plus agree) but no US UPC
  was found for the R3U1 Black — the EAN 8886419334606 (startech24
  datasheet) and the White R3G1 GTIN 8886419334644 (Scan UK) are
  EU/regional codes and were not used. MPN is not recorded either
  (0 MPN-only entries in the set). Quotes (4): Razer direct
  $159.99 (feed brand_direct row); Macy's $159.99 list / $99.99
  sale (feed authorized_retailer row); CDW $167.99 (feed
  authorized_retailer row); ShopMyExchange $127.00 (feed
  authorized_retailer row). Ergonomic wireless gaming mouse, Focus
  Pro 35K Optical Sensor Gen-2 (35,000 DPI), HyperScroll Tilt
  Wheel, 13-zone Chroma RGB with full underglow, HyperSpeed
  Wireless + Bluetooth + USB-C, up to 140 hours battery, launched
  Oct 2024. Not the White (RZ01-05240200-R3U1) or the Phantom
  Green/White editions or the Xbox 25 Anniversary Edition
  ($179.99) or the original 30K Basilisk V3 Pro (RZ01-04620100-
  R3U1, $99 sale) — different SKUs/models. Distinct from the
  set's Viper V4 Pro and DeathAdder V4 Pro — the Basilisk is
  Razer's ergonomic flagship line.
- Garmin Forerunner 265, Black — Black Bezel and Case with
  Black/Powder Gray Silicone Band, 46mm (010-02810-00) —
  identifiers PENDING: MPN 010-02810-00 is corroborated (Abt US
  Model 010-02810-00 + Best Buy US Model 010-02810-00, SKU
  6544440 + BikeTiresDirect Mfg PartNum 010-02810-00 agree) but
  no UPC was found for the -00 suffix — the only UPC circulating,
  753759313715 (EAN 0753759313715), belongs to the -10 suffix
  (DID.ie + dbykstore) and was not carried over; 753759313661 is
  the Whitestone -01 and 753759313678 is the Aqua -02 (Abt US
  spec tables). MPN is not recorded either (0 MPN-only entries in
  the set). Quotes (5): Abt $449.99 (page read fresh 2026-11-06
  22:12 UTC, JSON-LD InStock); Kohl's $449.99 (feed
  authorized_retailer row); BikeTiresDirect $449.99 (feed
  authorized_retailer row); BuyDig $449.99 (feed
  authorized_retailer row, SKU GRFR265BKPG); Sportsman's $449.99
  (feed authorized_retailer row). 46mm AMOLED GPS running
  smartwatch, 1.3-inch touchscreen, up to 13 days smartwatch mode
  / 20 hours GPS, 30+ sports apps, Garmin Pay, 5 ATM, launched
  Mar 2023. Excluded: the Best Buy $459.99 Aqua/Black row
  (different color variant). Not the Whitestone (010-02810-01) or
  the Aqua (010-02810-02) or the 42mm Forerunner 265S or the
  Forerunner 570 (already in the set) — different SKUs/models.
- Corsair K70 CORE RGB, Black, no palm rest (CH-910971E-NA) —
  identifiers PENDING: MPN CH-910971E-NA is corroborated (Corsair
  US direct page SKU CH-910971E-NA + Amazon US Model CH-910971E-NA
  + pricehistory.app Model CH-910971E-NA agree) but no UPC was
  found for the no-palm-rest Black — the palm-rest variant's UPC
  840006665762 (Amazon US, CH-910981E-NA) and the TKL's UPC
  840006678786 (Amazon IN, CH-911911E-NA) are different SKUs and
  were not used. MPN is not recorded either (0 MPN-only entries
  in the set). Quotes (1): Corsair direct $99.99 list / $79.99
  sale (feed brand_direct row + Corsair US page read via search
  index fresh 2026-11-06, InStock; the $79.99 is a current sale —
  umatechnology.org confirms both Black and Steel Gray at $79.99
  vs $99.99 list). Only one clean quote this round: the feed's
  Newegg $99.99 / $79.99 row is the Steel Gray (CH-910991E-NA,
  confirmed by page read fresh 2026-11-06 22:12 UTC) and was
  excluded as the wrong color; no Best Buy row surfaced for the
  Black. Full-size wired mechanical keyboard, pre-lubed MLX Red
  linear switches, SOCD, ABS double-shot keycaps, sound
  dampening, media control dial, 1000 Hz polling, 104 keys,
  QWERTY NA. Not the Steel Gray (CH-910991E-NA) or the
  with-palm-rest Black (CH-910981E-NA, $109.99) or the K70 CORE
  TKL (CH-911911E-NA) or the K70 CORE SE — different SKUs/models.
- ASUS ROG Keris II Ace, Black (90MP03N0-BMAA00) — identifiers
  PENDING: MPN 90MP03N0-BMAA00 is corroborated (ASUS eShop US +
  shop.asus.com CA, Product Name P714 ROG KERIS II WL ACE/BLK,
  Part Number 90MP03N0-BMAA00, agree) but no US UPC was found —
  the EAN 4711387394571 (Icecat + Direct Computers UK) belongs to
  the EU part 90MP03N0-BMUA00 and was not used. The White is
  90MP03N0-BMAA10 (P714 ROG KERIS II WL ACE/WHT), a different
  SKU. MPN is not recorded either (0 MPN-only entries in the set).
  Quotes (2): ASUS eShop US $109.99 (feed brand_direct row,
  BMAA00 — a sale vs the $159.99 list; MicroCenter lists $159.99
  list / $118.99 sale); MicroCenter $159.99 list / $118.99 sale
  (feed authorized_retailer row, poor quality). This is the retry
  of the batch 34 hold: the hold reason is gone — the feed now
  carries a clean ASUS-direct Black row at $109.99, same pattern
  as the batch 33 PA279CRV and batch 34 Q1 Max retries.
  Ultralight 54 g ergonomic wireless gaming mouse, 42,000-dpi ROG
  AimPoint Pro sensor, ROG Optical Micro Switches, SpeedNova
  wireless, Polling Rate Booster up to 4,000 Hz wireless / 8,000
  Hz wired. Not the Moonlight White (90MP03N0-BMAA10) or the
  Keris II Origin or the Keris Wireless AimPoint — different
  SKUs/models. Distinct from the set's ROG Gladius IV Ace and
  Harpe Mini Core — the Keris II Ace is the ultralight ergonomic
  line.
- Skipped this batch, list-only: Anker Soundcore Boom 2 Plus
  Black — the feed's soundcore-direct row is a German-language
  page at $499.98 (bundle/wrong listing) and the only clean US
  rows are Best Buy $249.99 / $169.99 (color not pinned on the
  page) and Walmart $174.99; the Black MPN A3134 was not pinned
  to a clean single-color US row this round, stays list-only;
  Microsoft Bluetooth Ergonomic Mouse — carried over from
  batches 33–34, feed still messy after Microsoft's accessories
  exit, no clean Black US row; Dell UltraSharp 34 Curved
  Thunderbolt Hub Monitor U3425WE — carried over from batch 33,
  feed still bundle-only; Garmin dash cams — blocked by
  DECISIONS 016 until the category-expansion phase. No phones
  and no TVs were considered (new categories, DECISIONS 016).
- Eval on the new snapshot: 200 models, 98 verified identifiers,
  5 with quotes, 15 total quotes, 0 identifier-matched, 15
  suspected (snapshot offers carry no identifier — the rule
  working, not a bug). Tests: 19 passed (test_snapshot_eval
  counts updated 195 → 200, verified 97 → 98, for the
  continuous expansion; the pending set gains the 4 new pending
  keys: razer-basilisk-v3-pro-35k-black,
  garmin-forerunner-265-black, corsair-k70-core-rgb-black,
  asus-rog-keris-ii-ace-black).

## 075 — 2026-11-06: Phase 2 website v1 — static site live (DECISIONS 058)

- Consolidated snapshot: new `price_agent/build_site_snapshot.py`
  (stdlib-only) merges all 46 `data/eval_snapshots*.json` files, latest
  `collected_at` per model, output `data/site_snapshot_2026-11-06.json`:
  exactly 200 models, 98 verified / 102 pending identifiers, 448 offers
  (455 raw rows minus 7 exact duplicates), 182 models with offers, 18
  with none. All 200 models' latest snapshot is 2026-11-06. The 7
  snapshot keys not in the catalog are retired entries (AirPods 4
  USB-C, AirPods Max USB-C, AirPods Pro 2 Lightning, iPad Pro M4 11,
  K8 Pro, MX Master 3S, Buds2 Pro White) and are ignored, never added.
  Identifiers copied from the catalog only; every offer flagged
  identifier-null / suspected. Verified by script + assertions.
- Static generator: new `price_agent/build_site.py` (stdlib-only)
  renders `site/`: 203 pages (home + search, 200 product pages,
  method, coverage). Every product page states the verified ranking
  is empty and shows title-matched offers only, with merchant, price,
  source link, fetch time and staleness label; shipping unknown on
  every offer, so landed totals are lower bounds. Home search covers
  name/UPC/MPN across the 200 models; unknown models say "not
  indexed". Method copy follows DECISIONS 001/002/004/018/021.
  Coverage page lists the 18 no-quote models and all gaps truthfully.
- Tests: 27 passed (19 baseline + 4 merge + 4 generator). New
  `tests/test_site_snapshot.py` (latest-wins, exact-catalog,
  invents-nothing, dedupe) and `tests/test_build_site.py` (page
  count, no faked ranking, no-quotes wording, not-indexed wording).
- Excluded from this build (M1.4, later): alert subscription,
  read-only API, price history, Apple showcase page. No Amazon in
  any way; no catalog.py identifier changes; Kindle pin untouched
  (B0CFPL6CFY). No spending, no registrations, no purchases.
- Deliverable: static web artifact (review build) bundling the same
  consolidated dataset; the repo generator is the durable,
  re-runnable asset.

## 076 — 2026-11-07: Identifier-bearing quote source connected (DECISIONS 059)

- New collector `price_agent/collect_identified.py` (stdlib-only):
  reads `data/shopify_handles.json` (31 entries, one pinned variant
  each), fetches each store's public product JSON (`.js`, `.json`
  fallback), writes
  `data/eval_snapshots_identified_2026-11-07.json` (31 offers, 29
  models; 1 hand-verified B&H row appended). Paced 12 s between
  requests, retry on 429/5xx; per-entry failures are warnings, never
  fatal. Safety enforced in the collector: only the pinned variant
  (or the single variant) is ever written; multi-variant without a
  pin is skipped, never guessed; bundle-titled variants/handles are
  skipped; the identifier is recorded exactly as the store states
  it (barcode preferred, else sku); matching is decided by the
  merge, never here.
- Two implementation bugs found live and fixed: (1) the `.js`
  endpoint returns the product object at the top level, not wrapped
  in a `product` key — the first Keychron pilot run skipped all 7
  entries with "no variants" before the fix; (2) the config's K8
  Ultra 8K pin pointed at the Banana variant (barcode
  4894979057983) while the catalog entry is the Red K8U-J1 (EAN
  4894979057969) — corrected to variant 43266301755481 after
  checking each pinned variant's barcode against the catalog.
  HyperX's 4 null pins were hand-pinned from live `.js` reads
  (Alloy Rise 75 UPC 197192334096 resolves a pending UPC; the other
  three HyperX SKUs match the catalog MPNs). Xbox Series X was
  rate-limited (429) during pinning but collected on the paced sweep
  via the single-variant fallback ($799.99, catalog UPC).
- Merge rewrite `price_agent/build_site_snapshot.py`: two-stream
  merge per DECISIONS 059 (filename-prefix partition + meta-flag
  cross-check; matched-only supersede; pending-model guard; new
  meta fields `verified_ranking_models`, `matched_offers`,
  `suspected_offers`, `identified_source_files`; per-model
  `identified_source_file` / `identified_collected_at`). Render
  rewrite `price_agent/build_site.py`: matched offers render in a
  new "Verified ranking (identifier-matched)" table with a green
  notice; the empty-ranking warning stays verbatim where nothing
  matched; the suspected table is unchanged in structure; home /
  method / coverage copy is conditional on the new counts.
- Apple hand row: AirPods Pro 3 B&H $224.99, UPC 195950543698,
  re-verified personally via browser.open on the B&H PDP (In Stock,
  $224.99, UPC on the page, JSON-LD 224.99 USD, crawled 2026-11-07
  11:05 UTC). Target Pro 3 $199.99 (TCIN 85978609) was NOT added:
  price and item identity were re-verified on the PDP, but the UPC
  did not appear in the extracted page text, so worker evidence
  alone was not enough for a ranking row.
- Results: site rebuilt — 200 models, 470 offers (448 Meta + 31
  identified - 9 superseded), **11 matched offers in 11 verified
  rankings**, 0 matched on any pending model, 18 no-quote models
  unchanged. Tests: 52 passed (27 baseline + 9 new merge + 6 new
  render + 10 new collector). No catalog.py identifier changes; no
  spending; no registrations; no Amazon.
- Deliverable: the live site at gopriceproof.com now shows a
  populated verified ranking on 11 product pages; the other 189
  pages keep the honest empty-ranking warning and the suspected
  table. The generator + collector are the durable, re-runnable
  assets; the daily-refresh cron body edit is proposed to the
  parent, not done here.

## 077 — 2026-11-07: Generic retailer JSON-LD parser ruled out (DECISIONS 060)

- Hypothesis test (phase 1 of this task): raw curl over 27
  retailer pages found ZERO JSON-LD blocks; Target confirmed
  genuinely negative (Next.js shell, product data loads
  client-side via the redsky API); B&H / Best Buy / Newegg /
  Adorama / Walmart all bot-block raw fetches (Cloudflare
  challenge, DataDome, timeout). Live-browser check of 22 URLs
  verified exactly ONE JSON-LD Product block: Walmart Logitech
  MX Vertical (gtin13 097855144461, $94, InStock); the other 21
  were unverifiable either way (validator fetches blocked, the
  browser cannot expose script tags).
- Verdict: no generic parser built — no reliable input exists. A
  Walmart-only collector was evaluated and rejected too: curl and
  the text-fetch route both return Walmart's "Robot or human?"
  bot-check page (text-fetch re-confirmed 2026-11-07), the W3C
  validator fetched 1 of 3 Walmart pages, there is no public
  product JSON endpoint, and the affiliate/Open API needs a key +
  registration. No code, catalog, or snapshot changes; only the
  DECISIONS 060 + BUILD_LOG 077 record.
- MX Vertical (logitech-mx-vertical-graphite) is a candidate 12th
  verified ranking, NOT counted: its gtin13 + model match the
  catalog's verified UPC 097855144461 / MPN 910-005447 exactly,
  but the seller was never verified and the page is now
  bot-blocked to every fetch route. It enters a ranking only after
  a live-browser check confirms "Sold and shipped by Walmart" at
  $94 with the same gtin13 — the same bar that kept the Target
  AirPods Pro 3 row out in DECISIONS 059.
- Coverage unchanged: 11 of 200 models with a verified ranking;
  98 verified / 102 pending identifiers. Next coverage step is
  Shopify expansion (more pinned stores), not a new parser.

## 078 — 2026-11-07: Shopify expansion — verified ranking 11 → 53 models (DECISIONS 061)

- Survey: 4 workers by brand cluster, all pins verified at the
  store `.js` endpoint and checked against the catalog with
  `identity.normalize_identifier` before ingest. 50 new pins
  across 44 models (0 bad, 0 duplicates): Expercom 14, Datavision
  8, Beach Camera 9, Focus Camera 4, Audio46 2, Heart Rate Monitors
  USA 5, Contender Bicycles 2, Incycle 1, Recovery For Athletes 1,
  CompTechDirect 1, 6ave 1, Keychron/HyperX 2.
  `data/shopify_handles.json` 31 → 81 entries (25 merchants).
- Collector: main sweep 55 offers collected, 26 skipped (25× HTTP
  429, 1× 404 — Samsung Tab S10 FE+ @ Datavision, handle resolves
  on www but not the bare domain the collector uses). Retry at
  30 s pace recovered 29 offers (3 still skipped: Edge 850 @
  Incycle 429, Forerunner 570 @ Recovery For Athletes 429, Tab S10
  FE+ 404). All 6 previously-ranked models that 429'd in the main
  sweep recovered in the retry.
- Hand-row rescue: the main sweep overwrote the 2026-11-07
  identified file and clobbered the B&H AirPods Pro 3 $224.99
  tier-4 row. Rescued verbatim from git (3bc92c8) into
  `data/eval_snapshots_identified_hand_2026-11-07.json`, which the
  collector never writes; retry output went to a separate dated
  file. Builder unions all identified files (3 this run).
- Rebuild: site snapshot 200 models, 98 verified / 102 pending,
  517 offers (58 matched, 53 models with a verified ranking),
  191 models with offers. All 11 prior rankings intact; 42 new.
  Site rebuilt (203 pages). 52 tests pass (27 baseline + 25 from
  the identifier work). Home page now reads "53 of 200 models now
  have a verified ranking".
- Rulings recorded in DECISIONS 061: (1) Shopify Collective counts
  as brand-direct when the vendor of record is the brand's own
  official store (Meta Quest 3S @ Beach Camera, vendor Meta Store
  Official, SKU-only match); (2) 7 out-of-stock pins held, not
  ingested — the renderer shows no OOS label, so an OOS row would
  display as a buyable price; held for restock recheck.
- Still unranked: 45 priority models, incl. PS5 consoles
  (structural — no Shopify retailer lists bare consoles), Logitech
  MX / Nintendo hardware (no US Shopify retailer), Google Pixel
  Buds, Razer DeathAdder V4 Pro, Bose QC Earbuds / QC Headphones.
  Forerunner 570 + Tab S10 FE+ missed on 429/404, not on merit.

## 079 — 2026-11-07: Daily refresh — full 200-model sweep, builder hardening, PS5 Pro $899.99

- Sweep: 200/200 Meta Catalog calls OK, 3,984 raw listings (prev
  2,287 — the feed returned more rows per model). Snapshot
  `data/eval_snapshots_2026-11-07.json`: 580 quotes, 165/200 models
  with offers. Eval: 200 models, 98 verified identifiers, 165 with
  quotes, 580 total, 0 identifier-matched (all suspected — the
  feed carries no UPC, the rule working). 52 tests pass.
- Identified stream: no full re-sweep (2 h after the morning one —
  429 risk, would overwrite the file). Targeted retry of the 3
  still-skipped products only, to
  `data/eval_snapshots_identified_2026-11-07-retry2.json`: Edge 850
  @ Incycle $599.99 and @ Contender Bicycles $599.99 (UPC
  753759356644), Forerunner 570 @ Recovery For Athletes $549.99
  (UPC 753759349820) — all recovered. Tab S10 FE+ @ Datavision
  still 404 (handle resolves on www, not the bare domain the
  collector uses). Site snapshot: 650 offers, 60 matched, 54
  models with a verified ranking (was 53). Site rebuilt (203 pages).
- Builder reconstruction: yesterday's builder lived in /tmp and was
  lost on VM restart. Reconstructed at /tmp/build_snapshot.py and
  saved durably to the goal hidden_files
  (`build_snapshot.py`) so later runs reuse it. Validated against
  the 2026-11-06 snapshot; LOST quotes (12) are all intended
  corrections (wrong config / color / variant / bundle rows), and
  the ADDED prices were spot-checked as legit.
- Builder fixes this run (all evidence-driven from the raw files):
  (1) NON_US_TLDS completed — .lb, .pa, .uk, .ee, .lt, .lv, .bm,
  .zw and 60+ more were missing; the "Com" merchant (titan.com.pa
  and other LatAm hosts) was leaking through. (2) Country-subdomain
  check — a first label that is a country code or region
  (uy.jbl.com = JBL Uruguay, row.* = rest of world) now blocks;
  "us" deliberately allowed. (3) Shopezio block typo fixed: the
  entry read "shopeizio.com", the real host is "shopezio.com" —
  the $85 Buds4 Pro row was slipping through. (4) T-Mobile
  store-locator pages (/stores/pd/) excluded — they show monthly
  installment prices ($11.95) that poisoned the Watch 9 in-run
  median; Samsung $379.99 / Best Buy $409.26 now kept. (5) Color
  words: mocha→brown, latte→beige, whitestone→white, mist→gray,
  porcelain→white, peony→pink, moonstone→gray; Pop Keys colorway
  rule (Cosmos/Mist/Heartbreaker/Daydream/Blast, incl. the
  "Hearbreaker" merchant misspelling). (6) "global model/version"
  and "international model/version" excluded (Target Buds4 Pro
  $219.99 "Global Model" dropped; US price $259.99). (7) Handedness
  rule now catches "left mouse" (Dell Lift $79.99 left-handed row
  dropped; both remaining Dell listings are right-handed).
  (8) "12-core CPU" spec strip + Unicode-hyphen normalization
  (U+2011 in the Datavision title broke the word-boundary rule) —
  Mac mini recovered at Datavision $898 (pinned MHQK4LL/A).
  (9) "palm rest", "lock fit", "headphone cable/cord" excluded.
  (10) Designer-collab exclusion (Thom Browne $950 Bose row).
  (11) Roman numerals ii/iii/iv in the model-line suffix list;
  CN/UK/DE/FR/JP/KR in the layout list. (12) Title-word
  extra-suffix check ("forerunner265s", "q1max" — 265S rows
  dropped). (13) "mx creative" added to the bundle trap (B&H MX
  Master 4 $319.98 bundle dropped). (14) jbl.pr canonicalized to
  "JBL" (Puerto Rico is a US territory — allowed).
- KNOWN_BAD additions (page-verified): DualSense Edge Macy's
  $224.95 (all-black variant; page says "Shipped and sold by
  Offer Express" — third-party marketplace); DualSense White
  Kohl's $84.99 (page shows Color: Red, not White). Carried quote
  added: MX Master 4 Graphite Target $119.99 (browser-verified,
  Target A-95007381 — the retailer hunt is resolved; Target is a
  new source after Best Buy, B&H, Adorama ruled out and Walmart
  bot-blocked).
- Confirmed price moves (merchant-page verified): PS5 Pro $899.99
  at PlayStation Direct / Boolchand / NFM — Sony raised the US
  list price $200 on Apr 2, 2026 (multiple news sources confirm;
  sold out at major retailers ahead of GTA 6, Nov 19); iPad Air
  M4 13" Apple $949.00 for MH5N4LL/A (apple.com JSON-LD — up from
  the $799 launch price; feed gap today, no Apple row in the
  snapshot); Nintendo Switch neon $299.99 at nintendo.com (SKU
  117972-3, in stock — the $339.99 listing is a stale duplicate).
  Unverified on the page (feed-only): Lift Dell $69.99 / $79.99
  (Dell's page did not render a price), PlayStation Portal Macy's
  $288.99 -> $283.99, Buds4 Pro Target $259.99 (Target page text
  had no price). PlayStation Direct's PS5 Pro page hides the price
  behind "See Price"; the $899.99 is corroborated by two other
  merchants plus news coverage.
- Rotation: pending-item = M6 Pro UPC (reused the 10:00 PT
  three-source check: B&H, Adorama, Micro Center all confirm
  195951080291; catalog entry still pending until the user
  confirms the upgrade to verified). MX Master 4 Graphite hunt:
  Target carries it at $119.99 (resolved — see carried quote).
  Brand patrol = Sony: WH-1000XM6 in stock at
  electronics.sony.com, $379.99 sale (was $459.99); PULSE 3D not
  listed on Sony's electronics store (PlayStation product, not in
  that store's catalog — search by CFI-ZWH1 returns 0 results);
  sony.com/en-us/store/search is retired and 404s.
- Zero-quote models (35): feed gaps, not delistings. Notable:
  G502 X Plus (feed returned only wrong-color / 44K-sensor rows
  today; the black HERO 25K rows are absent), PS5 Digital 825GB
  (original 825GB model discontinued), PULSE 3D, MacBook Air 13/15
  M5 (feed surfaces only wrong-config Apple rows), Mac Studio
  (Abt 1TB row vs pinned 512GB), Watch SE 3 40mm (feed surfaces
  only Starlight 40mm / 44mm rows; pinned Midnight MEH94LW/A
  absent), iMac M6 blue (only the 512GB MWV13LL/A row; pinned
  256GB absent).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.
## 080 — 2026-11-07: M6 UPC verified; Kindle re-pinned to US code (DECISIONS 062)

- MacBook Pro 14 M6 (MHWT4LL/A): UPC 195951080291 verified by three
  retailers (B&H $1,999.00, Adorama $1,999.00, Micro Center
  $1,999.99); upgraded to verified on user confirmation.
- Kindle Paperwhite 16GB: re-pinned B0CFPL6CFY → B0CFPJYX7P, UPC
  840268942847 → 840268989538 (NFM + CamelCamelCamel agree on the
  UPC; US code confirmed by Best Buy US, Dell US, TrustedReviews,
  pricehistory.app). Old non-US pin retired.
- Identifiers 98 → 99 verified / 101 pending. No new verified
  rankings (54 of 200, 60 matched, 650 offers). Tests 52 pass;
  count guard updated 98 → 99; pending fixture M6 → DualSense Edge.
- Site rebuilt; M6 and Kindle pages verified locally before push.
## 081 — 2026-11-07: M6 first verified ranking via B&H hand row

- Hand-verified tier-4 row added (DECISIONS 059 mechanism): MacBook
  Pro 14 M6 @ B&H Photo $1,999.00, UPC 195951080291, in stock —
  price + UPC on the same B&H spec page, re-verified 2026-11-07
  21:05 UTC before ingest. Row appended to the hand file
  (eval_snapshots_identified_hand_2026-11-07.json), which the
  collector never overwrites.
- Result: verified ranking 54 → 55 of 200 models; matched offers
  60 → 61; total offers 650 → 651. M6 page now shows B&H $1,999.00
  in the verified ranking; Apple and Best Buy $1,999.00 rows stay
  suspected (identifier-null Meta rows, correctly unmatched).
- Tests 52 pass. No catalog identifier changes, no DECISIONS
  changes, no models added, no Amazon touch, no spending.
## 082 — 2026-11-07: Target redsky API evaluation — NOT VIABLE (DECISIONS 063)

- 1 plain request to redsky PDP endpoint (AirPods Pro 3 TCIN
  85978609): HTTP 435, PerimeterX captcha. No data returned; no
  retry, no key hunt, no header tricks.
- Terms: Target ToS bans commercial collection of listings/prices
  and automated tools; redsky robots.txt is a total disallow
  (User-agent: * / Disallow: /). No authorized route (developer
  portal restricted; Target Plus API seller-side only).
- Coverage cost: Target carries 28 of 42 unranked priority models;
  lift would have been 23–28 models (55 → ~78–83). Unattainable
  via this route. Target hand rows need a fresh compliance call —
  not cleared here.
- No code, catalog, or snapshot changes; record only.
## 083 — 2026-11-07: Coverage round 2 — verified ranking 55 → 73 models

- Lane A (Shopify): 4 new JustPressPlay pins (all "New" variant ids;
  Used variants share the same barcode and were NOT pinned):
  Switch 2 Pro Controller $89.99 (UPC 045496885861), Switch Pro
  Controller $79.99 (045496590161), Switch OLED Neon $399.99
  (045496883409), Switch Lite Turquoise $229.99 (045496882266).
  All verified at the .js endpoint by the coordinator before
  ingest. shopify_handles.json 81 → 85 entries.
- Lane B (hand rows): 16 tier-4 rows across 14 models, all fresh
  browser reads 2026-11-07 22:25–22:27 UTC, price + UPC on the same
  page: 14 B&H rows (MX Keys S $129.99, Pixel Buds Pro 2 $229.99,
  iPad A16 $419.00, MX Anywhere 3S $89.99, MX Keys Mini $89.99,
  G502 X Plus $159.99, MX Vertical $74.99, QC Earbuds $129.00, MX
  Mechanical $179.99, Ergo K860 $149.99, ULT WEAR $148.00, G915 X
  $259.99, Legion Tab Gen 5 $799.99, PA279CRV $429.00) + 2 Adorama
  rows (MX Keys Mini $96.49, Ergo K860 $149.99 — second merchants
  for those models; Ergo K860 Adorama page notes Ships from
  Manufacturer). All 16 rows verified against the catalog with
  identity.normalize_identifier before ingest; 0 mismatches.
- Result: verified ranking 55 → 73 of 200 models; matched offers
  61 → 80; total offers 651 → 668. No catalog identifier changes
  (99 verified / 101 pending).
- Process incident — full-sweep overwrite lost rows, recovered by
  retry: the round-2 collector sweep overwrote the day's main
  identified file while 28 pins were rate-limited (429), dropping
  2 rankings (WF-1000XM6 @ Moon Audio, JBL Xtreme 4 @ Rock & Soul)
  and 4 second-merchant rows. A 30 s-pace retry (retry3 file,
  30 offers) recovered all but one: Edge 850 @ Incycle still 429
  after two attempts (model keeps its ranking via Contender
  Bicycles). Lesson: run the retry before rebuilding when a sweep
  has skips; never rebuild on a partial sweep without diffing
  before/after.
- Held, not ingested: K8 hot-swappable red @ Keychron (barcode
  617748997921 confirmed at the .js, available false — restock
  recheck); Anker Boom 2 @ B&H (UPC confirmed, Temporarily Out of
  Stock); Bose QC Headphones @ Adorama $359 (UPC confirmed, stock
  not confirmed in text fetch); 2 B&H partials + 9 other near-misses
  (price confirmed, UPC not visible in text fetch — live-browser
  SPECS-check jobs, listed in the round report).
- Not covered: Teds Electronics is Shopify-confirmed but no
  non-bundle target stock found (XM5 handle absent); ThinkEdu no
  new pins proposed (DECISIONS 021 call on its HP listings not
  returned — no action taken); Samy's Camera / Antonline not
  attempted. PS5 consoles, Logitech MX Master 4 graphite, Razer
  DeathAdder V4 Pro, Dell S3225QS, HP 920, Alienware Pro mouse
  still uncovered — no qualifying Shopify store or hand row found.
- Identifier evidence collected (proposals only, NOT applied):
  InZone H5, WF-C510, DualSense Edge (US), Watch Series 12,
  Watch Ultra 4 (box barcode), Pulse Explore, Elite Core white
  (US), DEX (US), Wave Keys, WH-1000XM4, Pulse Elite, Access
  Controller — graded in the round report; strongest is WF-C510
  (B&H + Abt agree) and InZone H5 (Datavision + Focus Camera
  .js agree on UPC 027242927919). Pop Keys Cosmos + Pro X TKL US
  UPC still unfound; DualSense White deliberately not attempted.
- Tests 52 pass. No Amazon, no Target, no spending, no
  registrations, no purchases.
## 084 — 2026-11-07: WF-C510 + InZone H5 identifiers verified (DECISIONS 064)

- WF-C510: UPC 027242930339 verified (B&H spec page + Abt agree);
  MPN WFC510/B. InZone H5: UPC 027242927919 verified (Datavision
  + Focus Camera public product JSON agree at $128); MPN WHG500/B.
  Both upgraded to verified on user confirmation.
- Identifiers 99 → 101 verified / 99 pending. Rankings 73 → 74
  (InZone H5: Datavision + Focus Camera $128 matched). WF-C510
  ranking still empty — no identifier-bearing quote yet; B&H hand
  row proposed as next step.
- Tests 52 pass; count guard 99 → 101; both keys out of pending set.
## 085 — 2026-11-07: WF-C510 first verified ranking via B&H hand row

- Hand-verified tier-4 row added (DECISIONS 059 mechanism): Sony
  WF-C510 @ B&H Photo $58.00, UPC 027242930339, in stock — price +
  UPC on the same B&H spec page, re-verified 2026-11-08 00:32 UTC
  before ingest. Row appended to the hand file
  (eval_snapshots_identified_hand_2026-11-07.json), which the
  collector never overwrites.
- Result: verified ranking 74 → 75 of 200 models; matched offers
  82 → 83; total offers unchanged at 667 (the identified B&H row
  supersedes the suspected Meta B&H row for the same merchant and
  price). Abt, Electronic Express and Focus Camera $58.00 rows stay
  suspected (identifier-null Meta rows, correctly unmatched).
- Tests 52 pass. No catalog identifier changes, no DECISIONS
  changes, no models added, no Amazon touch, no spending.
## 086 — 2026-11-07: Coverage round 3 — B&H/Adorama re-check, 0 new rows (ranking stays 75)

- Scope: the 26 verified-but-unranked models (direction B, user-approved
  2026-11-07). Kindle skipped per rule (Amazon-exclusive, no compliant
  quote). The other 25 were checked with fresh B&H/Adorama page reads
  2026-11-08 ~03:06-03:10 UTC, three workers in parallel. No rows met
  the price + catalog UPC + In Stock on the same page bar.
- Result: verified ranking stays 75/200; matched offers 83; total
  offers 667; identifiers unchanged (101/99). No hand-file, snapshot
  or site change — no rebuild, no ranking lost. Tests 52 pass.
- Why each model failed:
  - Not carried at either retailer: MX Master 4 graphite (B&H has
    only Business 910-007616; Adorama only Pale Gray 910-007559 and
    Mac 910-007575 BackOrder), PS5 Pro, PS5 1TB (disc), PlayStation
    Portal, Pixel Buds 2a Hazel, Dell S3225QS, Alienware Pro mouse,
    DeathAdder V4 Pro, Tab S10 FE+ (B&H has only S9 FE+ / S10 Ultra,
    discontinued).
  - Discontinued: Switch OLED White (Adorama $399.99), WF-1000XM5
    (B&H "No Longer Available", replaced by XM6), Joy-Con pair neon
    (Adorama $79.99), Switch neon HACSKABAA (B&H $289 / Adorama
    $299.99), HP 920 (B&H $99.99), Xbox Stereo Headset (Adorama
    $46.99), Bose QC Headphones (B&H 884367-0100; in-stock 2nd Gen
    is a variant mismatch), PS5 Digital (Adorama only a discontinued
    Horizon bundle), Switch 2 (Adorama only a discontinued bundle,
    no BEE-001).
  - Out of stock / backordered on re-check: K8 hot-swappable red
    (Keychron.com: Red still Out of stock, $69.99; no B&H/Adorama
    K8 page), Boom 2 (B&H correct variant, UPC confirmed, $99.99,
    still Temporarily Out of Stock), Xbox Elite Series 2 (Adorama
    $179.99, Temporarily On Backorder, expected 01/2027).
  - In stock but UPC not in the page text: G Pro X Superlight 2
    (B&H $159.99 InStock, /specs read too; Adorama $159.99 InStock)
    and Lift graphite (B&H $74.99 In Stock, overview + /specs;
    Adorama $65.49/$69.99 listings) — no UPC string surfaced in
    either retailer's extracted text. Watch SE 3 (Adorama page is
    marketing copy only: no price/UPC/stock in text; no B&H page).
  - Variant / UPC mismatch: Anker Prime 100W (B&H page UPC is
    194644289638 for variant A2688J41-1, not catalog 194644040635;
    Adorama discontinued, MFR NJ4311); Switch neon Adorama
    HADSKABAH $399 InStock is the wrong MPN (catalog HADSKABAA).
  - Bose QC Headphones @ Adorama ($359.00, UPC 017817848961
    confirmed) is the closest near-miss: full 842-line page text
    has no "In Stock" wording anywhere (only "Add to Cart"), so no
    row per the strict rule. If "Add to Cart" is ever accepted as
    stock evidence, this becomes a row — not decided here.
- Lane finding: the B&H/Adorama hand-row lane is effectively
  exhausted for this set. The remaining unranked models are mostly
  not carried or discontinued at these two retailers, and where a
  model is in stock the UPC often does not surface in extractable
  page text (Adorama text never shows UPCs; B&H omits them for the
  two Logitech mice). Next levers need a different source or a
  different verification method — not decided here.
- Flag (no action taken, catalog untouched): Switch neon catalog
  pairing may be inconsistent — UPC 045496883775 appears to belong
  to HADSKABAH, while HADSKABAA's barcode is 045496882174 (the
  previously rejected one). Needs a catalog review before any
  further Switch neon work.
## 087 — 2026-11-07: Coverage round 4 — Abt hand rows, 1 new ranking (75 → 76)

- Scope: the 25 verified-but-unranked models (Kindle excluded per
  rule), checked at Abt only (user-approved lane, 2026-11-07
  19:13 PT). Three workers in parallel, fresh Abt page reads
  2026-11-08 ~03:14-03:16 UTC. No blocking in the Abt lane.
- One HIT, independently re-verified by the coordinator before
  ingest: Logitech G Pro X Superlight 2 Black @ Abt $159.99, UPC
  097855177797, InStock (price + "UPC # 097855177797" + JSON-LD
  InStock on the same page, crawled 2026-11-08 03:14 UTC). Row
  appended to the hand file
  (eval_snapshots_identified_hand_2026-11-07.json).
- Result: verified ranking 75 → 76 of 200 models; matched offers
  83 → 84; total offers 667 → 668 (the Abt row is genuinely new —
  no suspected row was superseded). Identifiers unchanged
  (101/99). No ranking lost. Tests 52 pass.
- Why the other 24 failed:
  - No Abt page: MX Master 4 graphite (Abt has Space Black
    910-007560 + White Silver 910-007559, no Graphite 910-007558),
    Anker Prime 100W (Abt lists the 200W 6-port instead), Lift
    graphite, Pixel Buds 2a, K8 (Abt carries no Keychron), Dell
    S3225QS, Alienware Pro mouse, HP 920, Xbox Stereo Headset
    (Abt has the Wireless version only, also discontinued), Boom 2.
  - Discontinued at Abt: Switch OLED White, WF-1000XM5 (UPC on
    page matches catalog — corroboration only), Watch SE 3 40mm
    (Model MEH94LW/A + UPC 195950387070 match catalog —
    corroboration only; other SE 3 variants in stock are different
    MPNs), Joy-Con pair neon (UPC matches, no price), Xbox Elite
    Series 2 (UPC matches, no price), PS5 Pro (a different MPN
    1000050805 lists at $899.99 SoldOut — not a substitute), Tab
    S10 FE+ (128GB and 256GB both discontinued), Bose QC
    Headphones (no price for Black; UPC 017817848961 appears only
    on Q&A/Reviews subpages).
  - In stock and priced but UPC not in the fetched page text:
    PS5 Digital $599.99 InStock (page also says CFI-2100 group /
    Abt model 1000049898, not catalog CFI-2015) and PlayStation
    Portal $249.99 InStock. PS5 1TB $649.99 is SoldOut, no UPC.
    Pattern: Abt's newer Sony pages do not expose the "Model # /
    Abt # / UPC #" header block in fetched text; older
    Nintendo/Microsoft pages do.
  - Switch 2: $499.99 InStock, but no "UPC #" line on the page and
    Abt's MPN for the base console is BEESKB6AA, not catalog
    BEE-001 — MISS per the stated rule. The UPC 045496885816
    appears only in the URL slug and JSON-LD product name.
  - DeathAdder V4 Pro: no standalone Abt page located; a
    related-product tile on the Razer Naga V2 Pro page shows it at
    $169.99 — needs a live-browser click-through to close.
- Evidence recorded, catalog untouched: Switch neon — Abt's page
  title is "Nintendo Switch with Neon Joy-Con Controllers –
  HADSKABAH", heading "Nintendo 045496883775 Gaming Console
  Switch…", and the search snippet reads "Abt Model: HADSKABAH
  UPC: 045496883775". This confirms UPC 045496883775 belongs to
  HADSKABAH, not HADSKABAA — the catalog pairing is wrong. The
  Abt page is discontinued anyway, so no row either way. Catalog
  review still open.
- Bose QC Headphones: Abt does NOT resolve it (discontinued at
  Abt). The open Adorama "Add to Cart" decision is unchanged and
  was not touched.
- Lane finding: Abt yielded 1 of 25. Between B&H/Adorama (round
  3: 0 of 25) and Abt (round 4: 1 of 25), the single-retailer
  hand-row lane is nearly exhausted for this set — the remaining
  24 are mostly not carried, discontinued, or have UPCs that do
  not surface in extractable page text.
## 088 — 2026-11-07: Switch neon MPN corrected (DECISIONS 065)

- MPN HADSKABAA → HADSKABAH; UPC 045496883775 unchanged. Evidence:
  Abt (HADSKABAH + UPC 045496883775) + Amazon B0BFJWCYTL (Model
  HADSKABAH + same UPC) + Best Buy (Model HADSKABAH) + Nintendo
  store (SKU 117972, same UPC). The old HADSKABAA barcode
  045496882174 is the 2017 revision, a different SKU.
- Tests 52 pass; site rebuilt; no ranking change (UPC unchanged).
## 089 — 2026-11-07: Coverage round 5 — Micro Center, 0 new rows (strict bar unmeetable via text reads)

- 24 models checked at Micro Center (3 workers, fresh browser.open
  reads 2026-11-08 ~03:52–03:54 UTC). 0 hand rows added: the strict
  same-page bar (price + catalog UPC + In Stock on one page) cannot
  be met through browser.open text reads at Micro Center. Verified
  by the coordinator on both sides: /product/ pages render price +
  JSON-LD availability but never the specs table (Joy-Con 674408:
  $89.99 InStock, no UPC in text); quickView pages render the specs
  (UPC/MPN) but never price or stock (Dell 693762: UPC 884116485131,
  no price/stock in text). No blocking/captcha/429 in the lane.
- Split evidence exists for 6 models (same product ID: UPC from
  quickView + price/stock from /product/) — NOT added, pending a
  parent/user decision on whether split evidence counts: Joy-Con
  Neon $89.99 (045496590130, InStock Mayfield Heights), Portal
  $249.99 (711719579779, InStock Mayfield Heights), Switch Neon
  $339.99 (045496883775, InStock Mayfield Heights), Xbox Elite 2
  $199.99 (889842196344, InStock Parkville), Dell S3225QS $329.99
  (884116485131, 25+ In Stock Overland Park), Tab S10 FE+ $699.99
  (887276992563, 4 In Stock Chicago). Accepting them would take the
  ranking 76 → 82. Alternative: live-browser check of the /product/
  pages, where the specs tab renders — keeps the same-page bar
  intact. Coordinator recommends the live-browser route.
- Other findings: Switch OLED White $399.99 InStock and Switch 2
  $499.99 InStock at Micro Center, but UPC never surfaced in any
  text read (quickView unchecked — could close either way); Watch
  SE 3 exists at Micro Center (id 716339, $249.99, in stock per
  listings) but no /product/ URL surfaced for a fresh read; PS5
  Pro $615.57 OutOfStock (below $749.99 MSRP, possible clearance);
  WF-1000XM5 $329.99 OutOfStock (was $199.99 in a 31-day-old crawl);
  PS5 Digital Slim $599.99 InStock at Indianapolis only, UPC not
  in any page text and CFI-2015 vs CFI-2100 unconfirmable — flag:
  other retailers associate UPC 711719541035 with CFI-1015B, so
  the catalog UPC/revision pairing may need a second look; PS5
  1TB disc at Micro Center is the CFI-2000 group (MPN 1000039671,
  UPC 711719573364), not catalog CFI-2100 group; Lift page is the
  Left Handed variant (910-006467), not the catalog right-handed
  910-006466; MX Master 4 Graphite not carried (Black/Pale Gray
  only); Anker Prime 100W, Pixel Buds 2a, K8, Alienware Pro mouse,
  Xbox Stereo Headset, Boom 2 — no Micro Center page found.
- Bose QC Headphones (verbatim): two Micro Center listings both
  show $169.00 InStock on fresh reads (older crawls showed
  $359.00), but neither page's text contains UPC 017817848961 or
  MPN 884367-0100, so the listing cannot be tied to the catalog
  model. No Adorama checked; the open Adorama "Add to Cart"
  decision is unchanged.
- Tests 52 pass. No hand-file, snapshot, or site change; ranking
  stays 76/200. No catalog changes, no Amazon touch, no spending.
## 091 — 2026-11-07: Identified-stream merge bug fixed (DECISIONS 066)

- Root cause: _latest_per_model was applied to the identified
  stream. The hand file's meta.collected_at is stale (11:32Z), so
  retry3's BrandsMart Switch 2 row (BEESKB6AA, mismatched) won and
  the live-browser-verified Micro Center Switch 2 row
  (UPC 045496885816, $499.99, in stock) never reached the merge.
  Only Switch 2 was affected among hand-file models.
- Fix: identified stream now unions across files per model
  (_union_identified); Meta stream stays latest-wins. Regression
  test added: two identified files, same model, both rows survive.
- Result: 53 tests pass. Ranking 82 → 83 (Switch 2 ranks);
  matched 90 → 92; total 674 → 676. The union also restored the
  Edge 850 Incycle $599.99 row that round 2 lost to a 429 — a
  second matched merchant for that model. No other rows changed.
- Lesson: the hand file's stale meta timestamp was the tell — a
  cumulative file must never compete on recency with incremental
  collector files.
## 092 — 2026-11-07: DeathAdder V4 Pro first verified ranking (Abt hand row)

- Row added on user approval: Razer DeathAdder V4 Pro Black @ Abt
  $169.99, UPC 840272920718, MPN RZ01-05330100-R3U1 — price + UPC
  + MPN on the Abt product page (live-browser verified
  2026-11-08). Stock evidence is ADD TO CART available on the
  product page plus Abt's search listing showing "In Stock" (no
  "In Stock" wording on the product page itself); the evidence
  note is recorded verbatim in the row's source field. This is a
  narrower call than the open Bose Adorama question (ADD TO CART
  only, no "In Stock" anywhere) — Bose stays open.
- Result: verified ranking 83 → 84 of 200; matched offers
  92 → 93; total offers unchanged at 676 (the identified Abt row
  supersedes the suspected Meta Abt row at the same price). NFM
  $166.99 stays suspected (identifier-null, correctly unmatched).
- Tests 53 pass. No catalog changes, no DECISIONS changes.
## 093 — 2026-11-07: Adorama search listing check for Bose QC (no row)

- Live-browser check of Adorama search results for "Bose QuietComfort
  Headphones": the 2023 model listing (SKU BO884367000) shows NO stock
  wording — only a "SELECT OPTIONS" button; "Starting at $359.00".
  Other listings on the same page DO state stock ("On Backorder",
  "1 Available", "5+ Available"), so the absence is specific to
  this listing.
- The old product URL boqcblkak.html now returns 404; the listing
  links to the new /p/bo884367010u page (Black with stand & wall
  charger $369; base kit $359).
- Decision: Bose stays pending — the two-signal standard from
  DeathAdder (product-page button + search-listing "In Stock") is
  not met. No standard change.
## 094 — 2026-11-08: PS5 Digital 825GB corrected per DECISIONS 067 (option B)

- Catalog: sony-ps5-digital-825gb variant MPN CFI-2015 → "CFI-2100
  model group"; identifiers emptied (UPC 711719541035 returned to
  pending — evidence points to the 2020 launch CFI-1015B, not the
  Slim); status verified → pending. Model name and prices unchanged.
- Verified identifiers 101 → 100; verified ranking unchanged at 84
  (model was never ranked; zero offers in the snapshot). Tests
  updated (101 → 100, pending set + this key). 53 tests pass.
## 095 — 2026-11-08: Expansion path decided (DECISIONS 068)

- User approved: hold at 200, then batches of 50 to 250; 500 is a
  long-term target only. Stabilization first: daily refresh +
  Black Friday recheck + close the 16 verified-unranked gap +
  out-of-stock table annotation.
## 096 — 2026-11-08: Out-of-stock annotation on offer tables (stabilization, DECISIONS 068)

- Both product-page tables (verified ranking and title-matched)
  gained a Stock column: "In stock" normally, "Out of stock" in
  red bold (.oos) when the offer's in_stock is false. Missing
  in_stock (older fixtures) defaults to in stock.
- The fix surfaced two rows that were silently out of stock in the
  ranking: XM5 @ Focus Camera $198.00 and Xbox Series X 1TB @
  ShopCGX $799.99. Counts unchanged (84 ranked, 93 matched, 676
  total); the rows stay ranked, now labeled. Test added
  (test_offer_rows_label_stock_status). 54 tests pass.
## 097 — 2026-11-08: Two Best Buy hand rows (Xbox headset, Pixel Buds 2a Hazel)

- Rows added on user approval (live-browser verified 2026-11-08,
  Best Buy spec pages carry UPC under "See all specifications" >
  Other): Xbox Stereo Headset Black @ Best Buy $59.99 (UPC
  889842748031, MPN 8LI-00001; Add to Cart, same-day pickup 1 left;
  snapshot feed price was $74.99) and Pixel Buds 2a Hazel @ Best
  Buy $129.00 (UPC 840353930506, MPN GA06155-US; Add to Cart,
  same-day pickup 3 left; Hazel page SKU 6642707, not Iris 6642709).
- Not added in this round: WF-1000XM5 (Best Buy listing is a
  marketplace seller, 17th Street Photo Supply — violates the
  seller-direct rule); MX Master 4 graphite (no Best Buy listing
  found for MPN 910-007558 / UPC 097855207623; closest Pale Gray is
  a different MPN/UPC); Kindle Paperwhite (page is clean but the
  "Amazon exclusive, skip" note needs a separate user decision).
- Result: verified ranking 84 → 86 of 200; matched offers 93 → 95;
  total 676 → 677 (the Hazel identified row supersedes the suspected
  Meta Best Buy $129 row). Tests 54 pass.
## 098 — 2026-11-08: Daily refresh (Meta sweep + identified sweep + merchant-page verification)

- Full 200-model Meta Catalog sweep, 200/200 calls OK (3,966 raw
  listings; driver saved to goal hidden_files `sweep.py`). Snapshot
  `data/eval_snapshots_2026-11-08.json`: 567 offers, 163/200 models
  with quotes (prev 580/165), 36 zero-quote models. Eval: 200 models,
  100 verified identifiers, 567 total, 0 identifier-matched (all
  suspected, by design). 54 tests pass.
- Identified stream: full Shopify sweep, 84 offers across 73 models,
  1 skipped (Datavision Tab S10 FE+ 404 — handle resolves on www,
  not the bare domain; same as 2026-11-07, logged not worked around).
  Site rebuilt (203 pages): 668 offers, 96 matched, 86 verified
  rankings (unchanged from the 00df36f hand-row commit, which landed
  mid-run and already carried this run's first-build snapshot).
- Confirmed moves (merchant-page verified): Corsair K65 Plus @
  Corsair $29.99 -> $129.99 (In Stock; the $29.99 was a bad feed row);
  HyperX Alloy Rise 75 $84.99 -> $169.99 (In Stock, Black/US layout);
  MX Vertical @ B&H $74.99 -> $119.99 (In Stock, UPC 097855144461;
  $24 coupon in cart noted); HyperX Cloud III S $179.99 -> $139.99
  (In Stock, all colors); LinkBuds Fit @ Bloomingdale's $208.00 ->
  $228.00 (JSON-LD InStock, WFLS910N/B; page's returns text mentions
  a third-party seller — caveat, row kept); HyperX QuadCast 2 S
  $149.99 -> $159.99 (sale, was $199.99, In Stock); Keychron K2 HE @
  Byok $129.99 -> $139.99 (page price confirmed, variant sold out —
  stock change). Trivial: Bose SoundLink Plus @ Macy's $272.99 ->
  $269.00 (<$5, no page check).
- Feed rows proven wrong and excluded (KNOWN_BAD, builder hardened):
  MelroseMac Studio Display XDR $1,599 (merged page; that variant is
  the 2026 standard display — XDR tilt-height is $3,299); Bose QC
  Earbuds $129 (a /p/service/ replacement-parts page, not the retail
  product — Bose stays $179); B&H MX Keys S Pale Grey $223.98 (MX
  Keys S for Mac + MX Master 4 combo kit, Space Gray) and Ergo K860
  $245.98 (K860 + MX Vertical productivity kit) — both kit rows, not
  the standalone models; Dell Switch Pro Controller $59.99 (Zen PRO
  third-party controller; the real Dell row $79.99 stays); Best Buy
  Switch OLED neon $411.38 (marketplace seller Michael Electronics 2,
  White model); CDW Tab A11+ $329.99 (AT&T 5G SM-X238; catalog pins
  Wi-Fi SM-X230 — model now has zero quotes, honestly). Builder also
  gains "chocolate" as a color word (Target Ultra Open Earbuds
  "Melted Chocolate" row excluded). Unverified (feed-only): CDW Tab
  A11+ price (page renders no price; row excluded anyway as the wrong
  variant).
- Hand-row maintenance: stale B&H MX Vertical hand row refreshed
  $74.99 -> $119.99 in the tier-4 hand file (same B&H page verified
  today, UPC matches); it now supersedes the Meta B&H row instead of
  double-listing. Other hand rows untouched (not re-verified today).
- Rotation: pending items — M6 Pro UPC closed (user-confirmed
  195951080291, catalog verified); MX Master 4 retailer hunt closed
  (Target $119.99, browser-verified 2026-11-07); DualSense White UPC
  — no new evidence, not re-searched. Apple patrol: MacBook Pro 14
  M6 $1,999 at Apple, available from Nov 6 (Apple press release);
  iPad Air M4 13" $949 at Apple (Store configurator, retrieved
  2026-10-31; June 25 price rise corroborated by EveryMac); Abt
  shows MH5N4LL/A as PreOrder — possible stock note, not confirmed.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.
## 099 — 2026-11-08: Price history deferred (DECISIONS 069); merged snapshot renamed

- Price history page deferred to early December (~30 daily
  snapshots); the dated snapshots in git already are the complete
  record. Build spec recorded in DECISIONS 069 (verified rows only,
  promo annotations, gaps as breaks).
- Merged snapshot renamed data/site_snapshot_2026-11-06.json →
  data/site_snapshot.json (git mv); DEFAULT_OUT / DEFAULT_INPUT
  updated in both generators. No data change; counts unchanged.
## 100 — 2026-11-09: Daily refresh (Meta sweep + identified sweep + merchant-page verification)

- Full 200-model Meta Catalog sweep, 200/200 calls OK (3,963 raw
  listings; sweep driver saved in goal hidden_files). Snapshot
  `data/eval_snapshots_2026-11-09.json`: 549 offers, 162/200 models
  with quotes (prev 567/163). Eval: 200 models, 100 verified
  identifiers, 549 total, 0 identifier-matched (all suspected, by
  design). 54 tests pass.
- Identified stream: full Shopify sweep, 84 offers across 73 models,
  1 skipped (Datavision Tab S10 FE+ 404 — handle resolves on www,
  not the bare domain; same as 2026-11-07/08, logged not worked
  around). Site rebuilt (203 pages): 651 offers, 98 matched, 86
  verified rankings (unchanged). New matched rows: Mac mini M6 @
  Expercom $854 (UPC 195951021089), Studio Display 2026 standard @
  Expercom $1,499, WH-1000XM6 @ Audio46 $379.99.
- Confirmed moves (merchant-page verified): Bose SoundLink Plus @
  Best Buy $179 -> $269 (In Stock, sold by Best Buy) and @ Lenovo
  $179 -> $269 (In Stock); JBL Xtreme 4 @ JBL $309.95 -> $379.95
  (In Stock, JBLXTREME4BLKAM); ASUS ROG Azoth 96 HE $359.99 ->
  $299.99 (In Stock, ROG page); Pixel Buds Pro 2 @ Best Buy $169 ->
  $229 (In Stock, Porcelain GA05760-US, sold by Best Buy); JBL
  Charge 6 @ JBL $149.95 -> $199.95 (In Stock); Dell S3225QS @ Best
  Buy $369.99 -> $329.99 (In Stock, Save $50, comp $379.99); HyperX
  Cloud III S @ HP $179.99 -> $139.99 (page shows $139.38, In
  Stock); HyperX Cloud III @ HP $99.99 -> $69.99 (In Stock, Black
  Friday Top deal); JBL Flip 7 @ Sweetwater $129.95 -> $149.95
  (In Stock, Black); Sony LinkBuds Open @ Beach Camera $239.99 ->
  $228 (In Stock, Black); HyperX QuadCast 2 S @ HyperX $159.99 ->
  $149.99 (was $199.99, Black Available). All twelve are promo ends
  except the ASUS/HP/Beach Camera/HyperX cuts. Trivial: Bose
  SoundLink Plus @ Macy's $269.00 -> $272.99 (+$3.99, no page check);
  Sony MDR-MV1 @ Macy's $419.99 -> $418.00 (-$1.99, no page check).
  JBL pages were read from same-day crawls (Charge 6 05:28 PT,
  Xtreme 4 07:28 PT); the live-browser task for them stayed open
  with no result by commit time — prices confirmed from the crawls,
  task left running, not re-dispatched.
- Feed rows proven wrong and excluded (KNOWN_BAD, 18 rows; builder
  hardened): B&H Mac mini M6 $1,199 is the MHQM4LL/A 24GB/512GB
  (UPC 195951021867) and $1,699 the M6 Pro config — catalog pins
  MHQK4LL/A 16GB/256GB (the correct B&H $899 row also left the
  feed; ranking now carried by Expercom $854 identified); Lenovo
  Legion Tab $899.99 — Lenovo's own page still $699.99; Target
  Pixel Buds Pro 2 $229.99 is the Hazel page; Best Buy Xtreme 4
  $379.95 is Camouflage (JBLXTREME4CAMOAM) and Crutchfield $379.95
  is Camo; Abt SoundLink Plus $269 — page still $179 (rebate ended
  11/08, price unchanged); Best Buy MX Master 4 $144.46 is the Black
  910-007560 sold by marketplace seller IPC-STORE, not the pinned
  Graphite 910-007558 (reinforces the 2026-11-07 hunt closure:
  Target $119.99 is the only verified graphite row); T-Mobile Tab
  A11+ $339.99 is the 5G SM-X238; NFM DualSense $79.99 is Chroma
  Pearl; Focus Camera QC Earbuds $179 is Rosewood Mauve; Target
  SoundLink Flex 2nd Gen $159.99 is Sandstone and NFM $159 is
  Rosewood Mauve; Best Buy Switch Lite $324.10 is the Pokémon
  special edition; MelroseMac XDR $2,899 sits on a merged
  standard/XDR page whose variant is unprovable (XDR tilt-height
  is $3,299); Clemson Mac mini $799 is a campus-store education
  price; BrandsMart Flip 7 $149.95 is the Squad colorway;
  Bloomingdale's Tour Pro 3 $229.95 is a Live Beam 3 page whose
  description wrongly carries Tour Pro 3 copy (description-trust
  gap noted, no code change); HP Cloud III Black-Red $69.99 points
  at the Black PDP (same URL as the Black row, feed title says
  Black). Builder gains nine color words (hazel, sandstone,
  rosewood, mauve, pearl, chroma, camo, camouflage, squad), a 5G
  connectivity check, and host blocks for clemsontigertechshop.com
  (campus store) and mikesrenttoown.com (lease pricing — the $65
  Buds4 Pro installment row is gone with it).
- New quotes kept (suspected, not ranked): Nintendo Switch 2 @
  Nintendo $499.99 (page-verified base system, UPC 00045496885816,
  In Stock — the console's list price is now $499.99) and @ BJ's
  $499.99; PS5 Pro @ PlayStation $899 list row (feed carries no
  stock; patrol says sold out — see below); PS5 1TB only Macy's
  $769.99 (above $649.99 MSRP) and PS5 Digital only Drtechpr
  $699.99 (unknown merchant, above $599.99 MSRP) — both left in
  suspected, flagged not verified; Mac mini M6 Meta row now only
  ar-lb.com $1,099 (unknown merchant, exact pinned config) — ranking
  covered by Expercom identified.
- Rotation: pending items — M6 Pro UPC closed (user-confirmed);
  MX Master 4 hunt closed (Target $119.99 still present); DualSense
  White UPC — no new evidence, not re-searched. Sony patrol:
  WH-1000XM6 Black @ Sony $379.99 (Nov 3 check; page shows an
  availability-alert button — possible stock note, not confirmed);
  PS5 Pro $899.99 sold out at PlayStation Direct and all five major
  US retailers (Nov 3 stock check; IGN corroborates); PS5 disc
  $649.99 in stock at most retailers, Digital $599.99. List-only
  candidates for a future batch (no catalog change): Sony WH-CH520,
  Sony WF-C700N.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 101 — 2026-11-09: B&H/Adorama re-probe of the 10 verified-unranked models; Lift hand row added

- User-approved 2026-11-09 (second of the two parallel items):
  re-probe the 10 verified-unranked models with no Best Buy row on
  B&H Photo first, Adorama second (B&H only for Bose QC, per the
  earlier Adorama check). Live-browser, read-only, no blocks.
- ADD (1): Logitech Lift Graphite @ B&H Photo $74.99, In Stock with
  Add to Cart, UPC 097855170927 and MPN 910-006466 on the product
  page, first-party. Hand row added to
  `data/eval_snapshots_identified_hand_2026-11-07.json` (models
  28→29); site rebuilt: offers 651→652, matched 98→99, verified
  rankings 86→87; verified-unranked 14→13. 54 tests pass.
- NO (9): PS5 Pro, PS5 1TB disc, Keychron K8 red, Alienware Pro
  mouse, HP 920 — not listed at either merchant (B&H: no exact
  match; Adorama UPC search: no results). Watch SE 3: B&H does not
  carry Apple Watches; Adorama's GPS 40mm Midnight is MFR
  MJKY4LW/A (Navy Blue Sport Band), $299, Ships from Manufacturer,
  no In Stock wording, catalog UPC not on the page. Anker Prime
  100W: B&H $69.99 In Stock, but the page (MFR A2688J41-1) shows
  UPC 194644289638, not the catalog 194644040635 — catalog UPC
  flag open, needs a second source; Adorama UPC search no results.
  Bose QC: B&H shows 884367-0100 discontinued; the in-stock $359
  QC on B&H is the 2nd Gen (MFR 895491-0100), a different model.
  Boom 2: B&H UPC matches, $99.99 (was $129.99, Holiday Savings
  $30), but Temporarily Out of Stock — no row; watch for restock.
- No catalog identifier changes, no DECISIONS.md changes, no
  models added, no Amazon touch, no spending. First-batch-50
  candidate list prep (the other parallel item) still running
  separately; not part of this entry.

## 102 — 2026-11-09: Expansion batch 32 — first 50-model batch added (200 → 250)

- User approved all 50 at 2026-11-09 17:11 PT ("50 款全批"), per
  DECISIONS 068/070. Added as catalog section "Expansion batch 32":
  200 → 250 models, 100 → 122 verified identifiers, 100 → 128
  pending. Source: data/candidates_batch1_250.md (list-only prep;
  reserve Corsair HS80 v2 MAX held out; 7 flagged items kept in
  for add-time row verification).
- Identifier honesty: 22 UPC verified with sources (19 with MPN,
  3 MPN-pending: ULT FIELD 1, Go 4, Clip 5 — UPC-only); 28 pending
  with identifiers empty and leads/conflicts recorded in
  identifier_sources/notes (incl. Tune 770NC and Prime 140W
  conflicting leads, Cloud Alpha's two circulating UPCs). No
  identifier invented; all 50 cross-checked against the candidate
  file (UPC/MPN/status) after insertion.
- Counts: site rebuilt (253 pages: 250 models + home/method/
  coverage); total offers unchanged at 652 (new models have no
  quotes yet), matched 99, verified rankings 87 — unchanged, as
  expected. New category "handheld-consoles" (Legion Go S). Site
  copy updated 200 → 250. 54 tests pass.
- Tests updated: test_snapshot_eval.py (250 models, 122 verified,
  pending set +28 keys) and test_site_snapshot.py (250 models,
  122 verified / 128 pending). Working tree left dirty for review;
  NOT committed or pushed.

## 103 — 2026-11-09: Anker Prime 100W UPC flag closed — catalog code vindicated, B&H row not added

- Flag from BUILD_LOG 101 (B&H page UPC 194644289638 for variant
  A2688J41-1 vs catalog 194644040635) closed by second-source
  check 2026-11-09: Amazon US AnkerDirect ASIN B0CZ6LXL8R lists
  Model A2688, UPC 194644040635, GTIN 00194644040635 — a fourth
  corroboration alongside Ubuy, Desertcart, CamelCamelCamel
  (DECISIONS 012). Anker US official page confirms Model A2688,
  $69.99, InStock, no UPC listed.
- Conclusion: catalog UPC kept as-is; B&H $69.99 row NOT added —
  A2688J41-1 is a different SKU/packaging (J41 suffix matches
  Anker bundle SKUs, e.g. bundle-a2688t41-1), not the plain A2688.
  A2688341 (UPC 194644041021) remains a different variant
  (DECISIONS 012).
- Uncertainties: B&H code 194644289638 has no other indexed
  source; Amazon page text crawled 2026-04-13 (UPC stable per
  model, not relied on for price/stock). No CDW/Newegg spec page
  surfacing 194644040635 found — a live-browser spec-page probe
  for a first ranked row remains an open optional lever, not
  claimed.
- No catalog/snapshot change. Model stays unranked (0 matched
  rows).

## 104 — 2026-11-09: Anker Prime 100W first-row probe — CDW and Newegg spec pages, both NO

- User-approved follow-up to BUILD_LOG 103: probe CDW then Newegg
  spec pages for UPC 194644040635 (plain A2688) to give the model
  its first ranked row. Live-browser, read-only.
- CDW (CDW #8208814): $69.99, In Stock, 312 units, Add to Cart —
  but MPN shown is A2688141 (another A2688 variant), and no UPC
  anywhere on the page (full Tech Specs expanded; site search for
  the UPC: zero results). Fails: no UPC + wrong variant.
- Newegg (Item 9SIACCUKU68582): MPN A2688 matches, $69.99, Add to
  Cart — but no UPC in the Specifications table, no explicit In
  Stock wording, and the listing is sold/shipped by Anker Official
  Store (marketplace), not Newegg first-party. Fails: no UPC + not
  first-party.
- Outcome: model still has no qualifying spec-page row (0 matched
  rows). CDW/Newegg route closed. Remaining unprobed spec-page
  lever: Best Buy / Adorama (not yet checked for this model). No
  catalog/snapshot change.

## 105 — 2026-11-09: Anker Prime 100W first-row probe — Best Buy and Adorama, both NO

- Follow-up to BUILD_LOG 104: probe Best Buy then Adorama spec
  pages for UPC 194644040635 (plain A2688) to give the model its
  first ranked row. Live-browser, read-only, 2026-11-09 ~18:38–18:43 PT.
- Best Buy (SKU 10466977, BSIN JJ8586WQ7P): UPC 194644040635 exact
  match in expanded "See all specifications" > Other, MPN A2688,
  $69.99, Add to Cart enabled, free shipping — but sold & shipped
  by AnkerDirect, a marketplace seller, not Best Buy first-party.
  No Best Buy first-party new offer on the page. Fails: not
  first-party. (Text-fetch crawl 2026-11-02 independently confirms
  Model A2688, $69.99, InStock, AnkerDirect seller.)
- Adorama: search page never loaded — DataDome device check
  escalated to "Access is temporarily restricted" (bot activity),
  persisted across reloads; no workaround, login, or CAPTCHA
  solve attempted. No UPC, price, stock, or seller obtained.
  Unverifiable, not evidence Adorama lacks the product; a retry
  later or from a different network might succeed.
- Outcome: model still has no qualifying spec-page row (0 matched
  rows). Spec-page route now exhausted across CDW, Newegg, Best
  Buy (all checked); Adorama alone remains unprobed due to the
  block. No catalog/snapshot change.

## 106 — 2026-11-10: Daily refresh (first full 250-model Meta sweep + identified sweep + merchant-page verification + merge fix)

- Full 250-model Meta Catalog sweep, 250/250 calls OK (4,951 raw
  listings; sweep driver saved in goal hidden_files). Snapshot
  `data/eval_snapshots_2026-11-10.json`: 679 offers, 205/250 models
  with quotes (prev 549/162 on 200 models). Eval: 250 models, 122
  verified identifiers, 679 total, 0 identifier-matched (all
  suspected, by design). 56 tests pass (2 new).
- Identified stream: full Shopify sweep, 84 offers across 73 models,
  1 skipped (Datavision Tab S10 FE+ 404 — handle resolves on www,
  not the bare domain; same as 2026-11-07/08/09, logged not worked
  around). One move: Bose QC Ultra 2 @ Beach Camera $399 -> $449
  (page-verified $449.00, InStock, pinned variant 64020822851955).
- Confirmed moves (live-browser verified, read-only, no blocks):
  JBL Flip 7 @ JBL $129.95 -> $149.95 (Black, In Stock, JBL direct
  — promo end; Datavision identified row agrees $149.95); Logitech
  MX Vertical @ Sweetwater $119.99 -> $99.99 (In Stock, only 1
  left); HyperX Cloud III S @ HyperX $139.99 -> $129.99 (Black-Red,
  In Stock; page MSRP is $179.99, not the feed's $139.99 was-price;
  identified stream agrees $129.99, UPC 198415435569); Keychron K2
  HE @ Byok $139.99 -> $129.99 (Black, Standard version, In Stock;
  other variants sold out). Trivial: MX Vertical @ Walmart $94.00
  -> $90.12 (-$3.88, no page check); Sony MDR-MV1 @ Macy's $418.00
  -> $419.99 (+$1.99, no page check).
- Feed rows proven wrong and excluded (KNOWN_BAD, 25 tuples; builder
  gains a beirutcart.com host block for Lebanon): accessories —
  Keychron Folio Case $29.99, V1 MAX PE Foam $12.00, Legion Go S
  Carry Case $24.99, silicone cover $8.04; wrong variant — Corsair
  M75 AIR (EU) $14.99 (corsair.com/ww), Alienware AW3425DWM $349.99,
  Forerunner 965 Whitestone/Powder Grey $599.99, Studio Display XDR
  nano glass $3,599; non-Sony access hardware — Covisec ST902-MEK
  $94.99, Proteccontrols EMX TRES-400 $369.50, Uslocksupply
  Seco-Larm $177/$303, Homecontrols Seco-Larm $168.95; AT&T Galaxy
  Watch8 $11.12/$11.95 monthly installments; MelroseMac standard
  display $2,899 (merged-page variants table: $1,599 standard vs
  $2,899/$3,299 XDR, page copy describes the XDR mini-LED panel);
  Bose SoundLink Max $279 is Citrus (CSYEL, page image
  SLMPSLE-Citrus), not Black; JBL Flip 7 $134.96 is White WHTAM on
  jbl.pr/es. Marketplace rows confirmed on their pages and excluded
  per DECISIONS 021 even when the price itself was confirmed:
  Macy's PS5 $869.99 is Velztorm; Macy's XM5 $326.00 (was $398.00,
  same listing) is Adorama; Best Buy Watch9 $446.54 is SpaceBound;
  Macy's SoundLink Plus page shows $269.00 from Offer Express, not
  the feed's $179.00; Bose QC Earbuds $119.00 is the Chilled Lilac
  page ($179.00), not Black. Consequences: PS5 1TB now has zero
  quotes (its only row was marketplace); Watch9 40mm keeps only
  Samsung direct $379.99; QC Earbuds keeps Bose $179 Black.
- Merge fix (price_agent/build_site_snapshot.py): `_identified_dedupe`
  collapsed on (merchant, identifier, price), so an identified price
  change left the stale price as a second matched row — the ranking
  showed prices that no longer exist. Now collapses on (merchant,
  identifier) keeping the newest read. Stale rows removed by the fix
  (audited across all identified files): QC Ultra 2 Beach Camera
  $399, Flip 7 Datavision $129.95, Cloud III S HyperX $179.99 and
  $139.99, QuadCast 2 S HyperX $159.99, Alloy Rise 75 HyperX $84.99.
  Companion fix: `_exact_dedupe` kept the first-seen duplicate,
  pinning the oldest collected_at — QuadCast $149.99 -> $159.99 ->
  $149.99 kept the $159.99 row; it now keeps the newest read.
  Per-merchant granularity preserves DECISIONS 066 (hand rows for
  merchants the collector does not cover still survive). Two new
  regression tests; 56 pass. Site rebuilt (253 pages): 776 offers,
  96 matched, 87 verified rankings (unchanged).
- Rotation: pending items — M6 Pro UPC closed (user-confirmed);
  MX Master 4 hunt closed; Target graphite row re-verified today
  ($119.99, InStock, A-95007381; the separate Target Business
  variant 910007-616 at $122.24, Out of Stock, is a different
  listing and was not confused with it); DualSense White UPC — no
  new evidence, not re-searched. Nintendo patrol: Switch 2 system
  @ Nintendo $499.99, InStock, UPC 00045496885816 (fresh crawl
  2026-11-10 18:54 UTC) — unchanged; Choose Your Game bundle
  OutOfStock. List-only candidates carried: Sony WH-CH520, WF-C700N.
- Measurement note: the day's first snapshot build (before the
  KNOWN_BAD rounds) measured known-bad 17 / 701 offers; rebuilding
  from the pre-edit builder gives 14 / 703, and the final snapshot
  is verified consistent with the current builder by a replica
  experiment (exact 14-row difference, all 25 KNOWN_BAD tuples
  accounted for). The 2-offer / 3-tally gap on the superseded first
  build is unexplained and is recorded here, not smoothed over.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 107 — 2026-11-10: PS5 1TB disc hand row added (Best Buy $649.99)

- User-approved 2026-11-10: PS5 1TB disc was at 0 quotes after
  today's refresh (only Macy's $869.99 Velztorm marketplace row,
  excluded per DECISIONS 021). Best Buy spec page probed
  2026-11-10 12:38–12:48 PT (read-only): UPC 711719021452 + MPN
  1000049888 match the catalog exactly; $649.99; Best Buy
  first-party; Add to Cart available with green Pickup/Shipping
  ticks (no literal 'In Stock' wording — same evidence shape as
  the Pixel Buds 2a Hazel row, user-approved 2026-11-08).
- Hand row added to
  data/eval_snapshots_identified_hand_2026-11-07.json (models
  29→30); site rebuilt: offers 776→777, matched 96→97, verified
  rankings 87→88. 56 tests pass.
- Corroboration / discrepancies: PlayStation Direct $649.00 and
  GameStop new $649.99 corroborate the price. GameStop's listing
  is a different SKU (UPC 711719573364 / VPN 1000039671) — no row,
  no catalog MPN change. Target was bot-blocked (unverified, not
  out of stock); Walmart not probed (Best Buy row already
  qualified).
- Caveats: green ticks were for the browser default Miami Beach
  store, not Irvine; shipping tick is the more useful signal.
  Black Friday week + 'High Demand' warning — the row may drop at
  tomorrow's refresh if sold out. No catalog identifier changes,
  no DECISIONS.md changes, no Amazon touch, no spending.

## 108 — 2026-11-10: Anker Prime 100W — Adorama retry still blocked; Anker direct has no UPC on page

- Adorama retry, live-browser read-only, 2026-11-10 ~17:38 PT:
  search for "Anker Prime Charger 100W A2688" and direct search by
  UPC 194644040635 both hit the DataDome device check
  ("Verification Required", bot activity) — blank page, no product
  data. Same block as 2026-11-09 (BUILD_LOG 105). No workaround,
  login, or CAPTCHA solve attempted. Still unverifiable, not
  evidence Adorama lacks the product.
- Anker direct (anker.com), live-browser read-only, 2026-11-10
  ~17:44–17:45 PT: standalone gray A2688 page
  https://www.anker.com/products/a2688-anker-prime-charger-100w-3-ports-gan
  — $69.99 (auto $10 code, ending in ~5 days), "In Stock —
  Estimated delivery in 3 - 7 business days", Add to Cart enabled,
  sold by Anker itself. Overview confirms Model Number A2688.
  But UPC 194644040635 appears nowhere on the page: two searches
  for "UPC" and the code, before and after expanding the
  Specifications panel, returned no matches. So Anker direct
  cannot supply a visible first-party row tying A2688 to this UPC.
- Outcome: spec-page route now exhausted across CDW, Newegg, Best
  Buy (all checked, each fails on its own grounds), Anker direct
  (no UPC shown), and Adorama (blocked twice — the only route
  never actually probed). Model still has no qualifying row and
  stays unranked. No catalog/snapshot change.

## 109 — 2026-11-10: PS5 Digital Slim 825GB UPC found (711719021483); pending→verified, Best Buy $599.99 row added

- User-approved 2026-11-10. Closes the DECISIONS 067 open item
  (CFI-2100 true UPC was unknown; UPC 711719541035 had been
  returned to pending as the 2020 launch code).
- Evidence: Best Buy spec page (SKU 6646420, live-browser verified
  2026-11-10 ~18:40 PT): UPC 711719021483 + MPN 1000049898,
  $599.99, sold by Best Buy, Add to Cart available with green
  Pickup/Shipping ticks (no literal 'In Stock' wording — same
  evidence shape as the PS5 1TB disc row). MPN matches Abt's
  '(CFI-2100 group – slim)' page; UPC is in the same block as the
  disc version's 711719021452 and does not conflict with
  711719541035. Independent text-fetch of the Best Buy page
  corroborated Model 1000049898, $599.99, InStock, Add to Cart
  (UPC and seller rest on the live probe's expanded spec section).
- Changes: catalog sony-ps5-digital-825gb pending→verified (UPC +
  MPN written in, sources updated with the resolution); Best Buy
  $599.99 hand row added (hand models 30→31); site rebuilt: offers
  777→778, matched 97→98, verified rankings 88→89, verified
  identifiers 122→123, pending 128→127. 56 tests pass.
- Caveats: green ticks were for the browser default Lake Worth
  store, not Irvine; shipping tick is the more useful signal. High
  Demand warning — the row may drop at tomorrow's refresh if sold
  out. GameStop's different SKU (UPC 711719573364) noted, no row.
  DECISIONS 071 records the promotion; no other DECISIONS.md
  changes, no Amazon touch, no spending.

## 110 — 2026-11-10: JBL Clip 5 black @ B&H Photo $79.95 row added (rankings 89→90); 6 Best Buy pages live-verified, 4 addable

- User-approved 2026-11-10 (JBL row). B&H page live-verified
  2026-11-10 ~21:05 PT: UPC 050036400077 on page, $79.95,
  "In Stock, No Store Display", green Add to Cart clickable,
  B&H first-party. JBL's own site has the same $79.95/InStock
  but no UPC field, so it cannot carry the row. Hand models
  31→32; offers 778→779, matched 98→99, rankings 89→90.
  56 tests pass.
- Same live pass verified 4 more Best Buy rows (all UPC + price
  + self-operated seller + clickable Add to Cart; pickup defaults
  to the Orange store, not Irvine — shipping tick is the more
  useful signal): Kindle Scribe 16GB Tungsten $399.99 (UPC
  840414615816, SKU 6603848, "Only 1 left!"); Galaxy Tab S10
  Lite 128GB Gray $399.99 (UPC 198957219764, SKU 6639132, $399.99
  row confirmed Best Buy, not the DataVision variant); Sony
  WF-1000XM5 black $199.99 Holiday Deal (UPC 027242925601, SKU
  6546812, "Only 2 left!"); Sony WH-CH520 black $57.99 clearance
  (UPC 027242925205, SKU 6533161, "Only 1 left!"). All four
  await the user's nod; none added yet. Low-stock flags mean
  they may drop at the next refresh.
- 3 NOs from the same pass: Xbox Elite Series 2 black (UPC
  889842196344 + $171.99 match, but main item out of stock,
  button disabled); Pixel Watch 4 41mm Wi-Fi (UPC 840353931503
  + $349.99 match, but "Unavailable", Notify Me only — resolves
  the conflicting stock signals); PS5 Pro @ Best Buy (UPC
  mismatch: Best Buy spec page shows 711719024538, not the
  catalog's 711719595946, and the item is sold out; Best Buy
  search for 711719595946 returns no results). Catalog UPC for
  PS5 Pro is NOT changed on one source — flagged as an open
  identifier question.
- Earlier text-probe NOs (same evening, BUILD_LOG scope): MX
  Master 4 @ Target (only the Business version, MPN 910007-616,
  out of stock); PS5 Pro @ PlayStation Direct (stock flags not
  attributable + no UPC/MPN); Bose QC gen 1 (discontinued, no
  page ties MPN 884367-0100 to an in-stock offer); K8
  hot-swappable red @ Keychron (white-light variants all out of
  stock, page has no UPC); HP 920 (no Best Buy product page).
  No DECISIONS.md changes, no Amazon touch, no spending.

## 111 — 2026-11-11: Four Best Buy hand rows added (user-approved, rankings 90→94)

- User-approved 2026-11-11 ("4 行全加"). All four live-verified
  2026-11-10 ~21:05 PT (BUILD_LOG 110): UPC + price + Best Buy
  self-operated seller + clickable Add to Cart on each spec page.
- Kindle Scribe 16GB Tungsten @ Best Buy $399.99 (UPC
  840414615816, SKU 6603848); Galaxy Tab S10 Lite 128GB Gray @
  Best Buy $399.99 (UPC 198957219764, SKU 6639132); Sony
  WF-1000XM5 black @ Best Buy $199.99 Holiday Deal (UPC
  027242925601, SKU 6546812); Sony WH-CH520 black @ Best Buy
  $57.99 clearance (UPC 027242925205, SKU 6533161).
- Hand models 32→36; offers 779→783, matched 99→103, verified
  rankings 90→94. 56 tests pass.
- Caveat: three rows were flagged "Only 1 left!" (Scribe,
  WH-CH520) or "Only 2 left!" (WF-1000XM5) at verification; the
  2026-11-11 10:52 PT daily refresh rechecks and drops any that
  sold out. No catalog identifier changes, no DECISIONS.md
  changes, no Amazon touch, no spending.

## 112 — 2026-11-11: Daily refresh — Meta sweep 250/250, identified 84 offers, 45 KNOWN_BAD rows, jbl.pr host block; rankings unchanged at 94

- Full 250-model Meta Catalog sweep, 250/250 calls OK (4,980 raw
  listings). Snapshot `data/eval_snapshots_2026-11-11.json`: 1,013
  offers, 209/250 models with quotes (prev 679/205). Eval: 250
  models, 123 verified identifiers, 1,013 total, 0 identifier-matched
  (all suspected, by design). Identified sweep: 84 offers, 73 models;
  Datavision Tab S10 FE+ 404 skipped (same as 11-07/08/09/10 —
  handle resolves on www, not the bare domain; logged, not worked
  around). Site rebuilt (253 pages): 1,108 offers, 103 matched, 94
  verified rankings (unchanged). Tests 56 pass.
- The offer jump (679 -> 1,013) is feed breadth, not a builder
  regression: the replica experiment rebuilds 2026-11-10 from its
  raw files with the current builder at 680 vs 679 offers (1 diff
  line — a PS5 Af Rentall quote the final build dropped). The feed
  returned a much wider merchant set today, including first-time
  Target/Best Buy/B&H rows for the 2026-11-09 batch models.
- Feed rows proven wrong and excluded (KNOWN_BAD, 45 tuples total
  after 17 added today + 3 new host blocks): aliexpress.com /
  s.click.aliexpress.com (marketplace); mundomac.com (Spain);
  ufostorekh.com (Cambodia); jbl.pr (Puerto Rico storefront — page
  check proves its prices differ from jbl.com US). AT&T installments
  (iPad Air 13 $30.56, iPad Pro 11 $38.89, Watch8 40/44mm $15.28);
  B&H for-Mac variants (MX Master 4 910-007575, MX Keys S
  920-011621, Magic Keyboard MJLY4LL/A with Touch ID); ShopMyExchange
  K860 Business BOLT $198; Nexoltic AW3425DWM $475.59; Sam's Club
  nano-glass Studio Display $1,999; CDW Portuguese Magic Keyboard
  $179; Gamingcomputerfinancing Cloud III rows link to Cloud II
  pages; Lenovo Superlight 2 $149.99 is the 2c; Soundbar 600 bundle
  rows (Macy's $1,098/$1,298.79, Best Buy $948/$1,098, BuyDig
  $1,358.30 — titles prove bundles, builder gap: the bundle-word
  filter misses "with Bass Module" phrasing). Live-browser-proven:
  Macy's Soundbar $948 is Adorama marketplace; Meijer Elite 2
  $149.99 page shows $199.99 OOS; Bose Micro $99 page shows $129;
  Staples MX Keys Mini $100.99 is the comp value (final $89.99);
  Dell POP Keys $79.99 is a dead Yellow URL (Cosmos $99.99).
- Poisoned-anchor cascade, recorded not smoothed over: yesterday's
  snapshot carried only the AT&T $15.28 installment rows for the
  Watch8 40mm/44mm, so today's prev-median sanity check dropped the
  legitimate Best Buy $298 row for the 44mm (>3x the $15.28 median).
  Both Watch8 models and the iPad Pro M5 11 now have zero quotes
  (their only rows were the excluded installments). The anchor heals
  at the next refresh because today's snapshot no longer contains
  the installment rows.
- Confirmed moves (live-browser verified, read-only, 11:17-11:27 PT):
  Pixel Watch 4 41mm @ CDW $341.99 -> $439.99; SoundLink Plus @
  Staples $179 -> $269; Studio Display XDR @ B&H $3,239 -> $3,299;
  SoundLink Micro 2nd Gen @ Bose $79 -> $129; Switch neon @ Nintendo
  $299.99 -> $339.99 (Gray $299.99 sold out — the $299.99 baseline
  was stale); Pulsefire Haste 2 @ HyperX $59.99 -> $89.99; Pixel
  Buds Pro 2 Porcelain @ Best Buy $229 -> $209.99 (only 2 left,
  Costa Mesa); Cloud III Black-Red @ HP $69.99 -> $57.99. Identified
  move: Buds3 FE @ Silarius $169.99 -> $195.99 (page-verified
  $195.99 InStock, MPN/UPC match). Price confirmed but out of stock:
  Pixel Watch 4 41mm @ Best Buy $349.99 and 45mm @ Best Buy $399.99
  (both Unavailable, Notify Me). Not confirmed: Silarius webcam
  $235.99 is special order (10-14 business days). Trivial moves
  (<$5, no page check): SoundLink Plus @ Macy's $272.99 -> $269;
  SoundLink Max @ Macy's $401.95 -> $399; Signature M650 @ CDW
  $41.99 -> $39.99; MDR-MV1 @ Macy's $419.99 -> $418; MDR-7506 @
  Macy's $113 -> $114.99.
- Feed quirks noted: Best Buy Pixel Buds Pro 2 feed URL ends in
  "/sku/" with no number (dead link; listing verified via Best Buy
  search); HyperX feed variant ID loads the White Haste 2 (Black
  variant 43416225185949, same $89.99). Flagged, left in suspected:
  ShopMyExchange Quest 3S $149 and Tab S10 Lite $159 (implausibly
  low vs $349/$399.99 — unproven, not blocked); Target Liberty 4
  Pro $109.99 (vs Anker $149.99 — possible sale, unproven).
- Rotation: Logitech patrol — MX Master 4 Graphite $119.99 InStock
  at logitech.com (direct page, unchanged); MX Vertical $99.99 sale
  at Logitech; G Pro X Superlight 2 US page price not cleanly
  verifiable from search (no US price/stock shown). MX Master 4
  retailer hunt — Newegg: listing shows the Black variant, no
  Graphite row, no price/seller visible on the crawl (next: Costco).
  DualSense White UPC — no new evidence, not re-searched. M6 Pro
  UPC closed. Four low-stock Best Buy hand rows rechecked via
  same-day crawls and still live (Scribe $399.99, Tab S10 Lite
  $399.99, WF-1000XM5 $199.99, WH-CH520 $57.99 — all InStock, Add
  to Cart present).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 113 — 2026-11-11: Four more Best Buy hand rows added (user-approved, rankings 94→97)

- User-approved 2026-11-11 ("4 行全加"). All four live-verified
  2026-11-11 ~12:39–12:50 PT: UPC + price + Best Buy
  self-operated seller + clickable Add to Cart on each spec page.
- Sony WH-1000XM5 black @ Best Buy $198.00 (UPC 027242923232,
  SKU 6505727; the existing Focus Camera $198 row is out of
  stock — this row makes the ranking in-stock); Sony ULT FIELD 1
  black @ Best Buy $139.99 (UPC 027242928923, SKU 6577658, "Only
  3 left"); Apple Magic Keyboard (USB-C) (2026) white @ Best Buy
  $99.99 (UPC 195951258386, MPN MJLX4LL/A, SKU 6556936; old
  MXCL3LL/A is a different model); Garmin Forerunner 965 black @
  Best Buy $599.99 (UPC 753759313838, MPN 010-02809-00, SKU
  6544443; titanium black 010-02809-02 is a different model).
- Hand models 36→40; matched 103→107, verified rankings 94→97
  (not 98: WH-1000XM5 already had a matched out-of-stock row,
  so its Best Buy row upgrades the ranking rather than adding
  one), verified-unranked 29→26. 56 tests pass.
- Caveat: ULT FIELD 1 "Only 3 left" — the 2026-11-12 10:52 PT
  refresh rechecks and drops it if sold out. Not added: JBL Go 4
  black (Fulfillio marketplace seller, DECISIONS 021), Switch 2
  GameCube controller (no Best Buy product page found), MX Master
  4 Graphite @ Costco.com (not listed online; only Logitech's own
  spec page remains unverified for its UPC). No catalog identifier
  changes, no DECISIONS.md changes, no Amazon touch, no spending.

## 114 — 2026-11-11: Eight hand rows added (user-approved, rankings 97→104)

- User-approved 2026-11-11 ("8 行全加"). Third backlog round:
  20 verified-unranked models probed in 3 parallel groups, then
  2 live-browser passes (11 pages) the same day; 8 rows verified,
  13 models NO.
- Anker Space One Pro black @ B&H Photo $169.99 (UPC
  194644042479, MPN A3062Z11; $30 Holiday Savings off $199.99;
  "In Stock, No Store Display", JSON-LD InStock; page-read
  verified). Caveat: the probe draft gave a wrong B&H URL
  (product 1823533 resolves to an Eclipse screwdriver); the hand
  file uses the correct URL, product 1863101.
- JBL Live Beam 3 black @ Best Buy $199.99 (UPC 050036401210,
  MPN JBLLIVEBEAM3BLKAM, SKU 6582671; Save $29.96, comp $229.95;
  sold by Best Buy; pickup at Orange "Only 1 left!", Shipping
  FREE Tomorrow) + @ B&H Photo $229.95 (same UPC, In Stock).
  The short Best Buy URL /jbllivebeam3blkam 404s — the hand file
  uses the /J7LXFWXHFP/sku/6582671 URL found via Best Buy search.
- Garmin Edge 540 @ Excel Sports $349.99 (UPC 753759299804,
  MPN 010-02694-00; "Only 4 in stock", Add to Cart present and
  not disabled; no pickup/delivery section on this retailer's
  page).
- Garmin Lily 2 Cream Gold @ Best Buy $249.99 (UPC 753759324711,
  MPN 010-02839-00, SKU 6574617; sold by Best Buy; Shipping FREE
  Tomorrow (green); pickup at Orange "Not in stock - Ready Tue,
  Nov 17" — in stock per the Hazel precedent, Add to Cart +
  delivery green tick; marketplace variants on the page (6ave
  Electronics / FrontRow Tech) not used).
- Microsoft Surface Pro 12 Platinum @ Best Buy $1,049.99 (UPC
  196388550555, MPN EP2-33670, SKU 6623676; sold by Best Buy;
  pickup at Orange "Only 2 left!", Shipping FREE Tomorrow).
- Samsung Galaxy Watch8 40mm Graphite @ Best Buy $299.99 (UPC
  198957101786, MPN SM-L320NDAAXAA, SKU 6635084; sold by Best
  Buy; Shipping FREE Tomorrow (green); pickup at Orange "Not in
  stock - Ready Tue Nov 17" — in stock per the Hazel precedent;
  marketplace variants Esquared Trading $271 / WackyJacky $273
  not used).
- Samsung Galaxy Watch8 44mm Graphite @ Best Buy $329.99 (UPC
  198957098482, MPN SM-L330NDAAXAA, SKU 6635080; sold by Best
  Buy; pickup at Orange ready in 1 hour, Shipping FREE
  Tomorrow).
- Hand models 40→47, hand offers 42→50; matched 107→115,
  verified rankings 97→104 (7 newly ranked models — Live Beam
  3's two rows count as one model), verified-unranked 26→19,
  models with offers 220→223. 56 tests pass.
- Not added (13): HP 920 (HP page has no UPC field); JBL Go 4
  (B&H discontinued, replaced by Go 5); Liberty 4 Pro Glossy
  Black (B&H carries Matte only; soundcore page has no UPC);
  Boom 2 (no verifiable row source); Alienware Pro mouse (Dell
  page has no price/UPC, B&H doesn't carry it); AW3425DW /
  AW2524HF (Dell pages structurally show no UPC); Vivosmart 5
  (Best Buy sold out + UPC conflict — DECISIONS 072); Legion Go
  S (Best Buy main offer is marketplace seller Back in the Box);
  Pixel Watch 4 41mm (Google Store out of stock + no UPC on the
  page); Watch SE3 40mm (Best Buy Unavailable); GameCube
  controller (Nintendo page shows the UPC but Add to Cart needs
  sign-in, so stock is unverifiable); MX Master 4 Graphite
  (route closed — DECISIONS 073).
- No catalog identifier changes, no Amazon touch, no spending.

## 115 — 2026-11-12: Daily refresh — Meta sweep 250/250, identified 84 offers, 9 KNOWN_BAD rows, rankings unchanged at 104

- Full 250-model Meta Catalog sweep, 250/250 calls OK (4,992 raw
  listings). Snapshot `data/eval_snapshots_2026-11-12.json`: 1,035
  offers, 210/250 models with quotes (prev 1,013/209). Eval: 250
  models, 123 verified identifiers, 1,035 total, 0 identifier-matched
  (all suspected, by design). Excluded: title-mismatch 2,735,
  known-bad 46, non-us/blocked 941, marketplace 67,
  prev-median-sanity 23. Identified sweep: 84 offers, 73 models, 0
  moves, 0 added, 0 gone; Datavision Tab S10 FE+ 404 skipped (same as
  11-07/08/09/10/11 — handle resolves on www, not the bare domain;
  logged, not worked around). Site rebuilt (253 pages): 1,142 offers,
  115 matched, 104 verified rankings (unchanged), 223 models with
  offers. Tests 56 pass.
- Service restart mid-run: the first identified collection was killed
  at ~11:21 PT (service restart; /tmp wiped, scratch diffs lost).
  Re-ran collect_identified from scratch at 11:22 PT; completed
  19:40 PT with the same 84 offers. The Meta snapshot and all page
  verifications were done before the restart and survived (data/ is
  persistent); the diffs were re-derived from the rebuilt snapshots,
  not re-typed from memory.
- Confirmed moves (merchant-page verified, read-only crawls,
  2026-11-12 11:11-11:16 PT): Sony INZONE H9 @ ListenUp $328 ->
  $178 (Open Graph $178, in stock); Apple Magic Keyboard (USB-C) @
  MelroseMac $199 -> $99 (JSON-LD $99 InStock; the $199 was the Touch
  ID variant 46348329320660 on the merged page — variant correction,
  not a price cut); Garmin Venu 3 @ Thefeed $349.99 -> $449.99 (page
  $449.99, og price; stock not explicitly stated on the crawl); Apple
  Mac Studio M5 Max @ B&H Photo $2,369 -> $2,299 (In Stock, $200
  Holiday Savings off $2,499; MHL64LL/A 36GB/512GB, UPC 195951078564);
  Samsung Galaxy Tab S10 Lite @ P.C. Richard $349.99 -> $399.99
  (JSON-LD $399.99 InStock); Samsung Galaxy Watch9 40mm @ Best Buy
  $409.26 -> $429.99 (InStock, Sold by Best Buy, Graphite LTE 40mm);
  Keychron Q1 knob Navy Blue/Red @ Keychron $69.99 -> $89.99 (page
  $89.99 sale, was $189.99; stock not explicitly stated); Corsair M65
  RGB Ultra @ Corsair $59.99 -> $79.99 (og $79.99 InStock, Corsair
  Atelier direct); HyperX Cloud III Black @ HyperX $57.99 -> $69.99
  (variants table: Black $69.99 Available). Trivial (<$5, no page
  check): Xbox Series S @ Macy's $568.99 -> $564.99; Magic Keyboard
  Touch ID @ NFM $180 -> $176.40; SoundLink Max @ Macy's $399 ->
  $401.95; MDR-7506 @ Macy's $114.99 -> $113; Mac Studio @ NFM $2,499
  -> $2,498; Wolverine V3 Pro @ Best Buy $149.99 -> $149.69.
- Feed rows proven wrong and excluded (9 rows: 8 KNOWN_BAD + 1 new
  title filter "weekly price"): PS5 Pro @ Best Buy $1,829 is
  marketplace seller EZ Tech (page: "Sold & shipped by EZ Tech";
  yesterday's $1,694 row added to KNOWN_BAD too); Switch Lite
  Turquoise @ Best Buy $349 is marketplace seller Ultra Discounts
  Corp and the Coral colorway (model HDHSPAZAA, color selector
  Coral), not pinned Turquoise; JBL Live 680NC @ Kohl's $159.99
  resolves to the White variant page (skuid 61603147, Color: White,
  JSON-LD OutOfStock), not Black; HyperX Cloud III Black-Red @ HyperX
  $69.99 is a feed variant conflation — the page's variants table
  still lists Black-Red at $57.99 (only Black rose to $69.99);
  Logitech G502 X Plus @ Macy's $179.99 is marketplace seller Focus
  Camera and the page price is $159.99; Xbox Stereo Headset @ Macy's
  $81.19 is a feed error, the page shows $87.11; MacBook Pro 14
  PROLED XDR @ Apple $3,699 is the wrong config — URL product
  MMF64LL/A (48GB/1TB) vs pinned MJ2K4LL/A (24GB/1TB, $2,899);
  MacBook Neo Blush @ Gomajik $29.99 is a "(weekly price)" lease row
  (title filter "weekly price" added to the builder). Builder gap
  noted, not fixed today: a different MPN in the URL is not checked
  when the model token matches the title (the PROLED XDR case — the
  builder's MPN check only runs as a positive hit when the token is
  absent).
- Unverified, left in suspected: JBL Tune 770NC @ Walmart $149.95 ->
  $99.95 — the Walmart page shows a bot check ("Robot or human?");
  stopped, marked unverified, no workaround. Walmart rows also carry
  marketplace-seller risk, so this one is doubly unconfirmed.
- Zero-quote models, recorded not smoothed over: Samsung Galaxy
  Watch8 40mm has zero Meta quotes again — the feed returned only
  AT&T installments ($11.12, known-bad), a Silver T-Mobile row
  ($349.99, wrong color), Lebanon 961souq ($210, blocked host) and a
  T-Mobile store-locator row ($9.73); no legit Graphite row. The
  44mm has only BrandsMart USA $289.99. Yesterday's poisoned
  prev-median ($15.28 AT&T) is gone from today's snapshot, so the
  sanity anchor heals at the next refresh. Apple iPad Pro M5 11 has
  zero quotes again — the feed returned only higher configs (1TB/2TB
  nano-texture, cellular) plus AT&T installments ($38.89, known-bad);
  the pinned 256GB Wi-Fi standard-glass config has no row. Rankings
  for the Watch8 40/44mm still come from the hand rows in the
  identified stream.
- Flagged, left in suspected (unchanged): ShopMyExchange Quest 3S
  $149 (vs $349-349.99 everywhere else — implausibly low, unproven);
  Target Liberty 4 Pro $109.99 (vs Anker $149.99 — possible sale,
  unproven). Tab S10 Lite ShopMyExchange $159 row is gone from the
  feed today (was flagged yesterday).
- Rotation: pending items — MX Master 4 retailer hunt, Costco: no
  standalone MX Master 4 at Costco; the only MX listing is the MX
  Keyboard and Mouse Combo (Item 1939040, Model 920-013372, $99.99,
  OutOfStock), a different product. Next retailer: Walmart.
  DualSense White UPC — no new evidence, not re-searched. M6 Pro UPC
  closed. Small-brands patrol (Anker): Anker Prime 100W (A2688) @
  anker.com $69.99, InStock (JSON-LD), Model Number A2688 on the
  page matches the pinned MPN; the model stays unranked in the Meta
  stream (identifier-null by design) and the identified stream is
  unchanged.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 116 — 2026-11-12: INZONE H9 white UPC verified (027242923522); two hand rows added (rankings 104→105)

- User-approved 2026-11-12 ("两行都加"). Catalog
  `sony-inzone-h9-white` flipped pending→verified: white UPC
  027242923522 from five agreeing sources (ListenUp Shopify JSON
  barcode + SKU SON-WH-G900N-WHI; Best Buy spec page UPC +
  Model WHG900N/W, SKU 6510363; Kawartha TV JSON-LD; Amazon
  white ASIN B0B1TDHLPT as identifier evidence only; Tanotis /
  Volza WH-G900N-WZ). Black is a different code 027242928343,
  kept separate (DECISIONS 074).
- Rows added to the hand file (both in_stock true):
  ListenUp $178.00 (Shopify JSON re-verified before writing:
  price 17800, compare_at 32800, barcode 027242923522, available
  true) and Best Buy $179.99 (live-browser verified 2026-11-12
  15:16–15:18 PT: UPC in expanded specs, Add to Cart clickable,
  free delivery Sat 2026-11-14; text-fetch re-check confirms
  $179.99, Sold by Best Buy, JSON-LD InStock, no contradiction).
  The $178 drop was already reported in today's refresh (BUILD_LOG
  115) but the rows were identifier-empty/suspected then; this
  round makes them matched.
- Verified numbers from the rebuilt merged snapshot: verified
  identifiers 123→124, pending 127→126, verified rankings
  104→105, matched offers 115→117, total offers 1,142→1,143
  (the hand ListenUp row supersedes the feed's suspected ListenUp
  row for the same merchant, per the matched-supersede merge rule;
  Crutchfield / Sweetwater $178 rows stay suspected until a
  refresh matches them). Hand models 47→48, offers 50→52.
  Tests 56 pass (two hardcoded count assertions updated
  123→124 / 127→126 plus the pending-keys set, same precedent
  as the PS5 Digital flip in 083fd4b).
- Caveat: H9 is previous-generation (H9 II out) and $178 is a
  clearance price — tomorrow's 10:52 PT refresh re-checks it;
  Black Friday may move it. No catalog identifier changes
  besides the H9 UPC, no Kindle pin change, no models added,
  no Amazon touch (Amazon cited only as UPC identifier
  evidence), no spending.

## 117 — 2026-11-13: Daily refresh — Meta sweep 250/250, identified 83 offers, Garmin-wide sale, 13 KNOWN_BAD rows, rankings unchanged at 105

- Full 250-model Meta Catalog sweep, 250/250 calls OK (4,992 raw
  listings). Snapshot `data/eval_snapshots_2026-11-13.json`: 1,011
  offers, 213/250 models with quotes (prev 1,035/210). Eval: 250
  models, 124 verified identifiers, 1,011 total, 0 identifier-matched
  (all suspected, by design). Identified sweep: 83 offers, 72 models,
  10 moves (all Garmin), 0 added, 1 gone; 2 skipped — Datavision Tab
  S10 FE+ 404 (same as 11-07/08/09/10/11/12 — handle resolves on www,
  not the bare domain) and Heart Rate Monitors USA vivoactive-6
  (handle now 301s; logged, not worked around — the model drops out
  of the identified stream until the handle is fixed, but the site
  merge still carries its 2026-11-12 row). Site rebuilt (253 pages):
  1,123 offers, 117 matched, 105 verified rankings (unchanged), 223
  models with offers. Tests 56 pass.
- Confirmed moves (merchant-page verified, read-only crawls,
  2026-11-13 11:06-11:15 PT): Garmin-wide sale — Forerunner 265 @
  Garmin $449.99 -> $299.99 (JSON-LD; also Abt/Backcountry/Fleetfeet
  $299.99), Venu 3 @ Backcountry/Competitive Cyclist/Fire Authority/
  Thefeed $449.99 -> $299.99, Forerunner 965 @ Racycles $599.99 ->
  $449.99, Edge 1050 @ Crutchfield/Performancebike $699.99 ->
  $599.99, Edge 850 @ Bikemart/Eriksbikeshop/Scheels/Sportsbasement
  $599.99 -> $499.99, Forerunner 570 @ Garmin $549.99 -> $449.99,
  Edge 540 @ BuyDig/Competitive Cyclist/Performancebike/Recovery
  for Athletes $349.99 -> $299.99, Forerunner 165 @ Divecatalog/
  Fleetfeet $249.99 -> $199.99, Lily 2 @ Ascent Outdoors/Crutchfield/
  Garmin $249.99 -> $199.99, Vivoactive 6 @ Fleetfeet $299.99 ->
  $249.99 and @ Best Buy $299.99 -> $285.49, Instinct 3 @ Kohl's
  $349.99 -> $299.99. Identifier-matched Shopify rows confirm the
  same sale (Edge 1050 $599.99 Beach Camera/Focus Camera, Venu 3
  $299.99 Focus Camera/Heart Rate Monitors USA, Forerunner 165
  $199.99, Instinct 3 $249.99 and Venu 4 $449.99 at Heart Rate
  Monitors USA, Edge 1050 $649.95 at 6ave). Other confirmed moves:
  Mac mini M6 @ NFM $1,398 -> $898 (JSON-LD InStock, pre-order,
  still $299 over Apple's $599); Surface Laptop 13 @ Best Buy
  $1,499 -> $1,169.99 (InStock, Early Black Friday, save $430 off
  comp value $1,599.99); Corsair Virtuoso Max @ Corsair $147.99 ->
  $299.99 (InStock — the $147.99 promo ended); Bose Soundbar 600 @
  Beach Camera $549 -> $399 (sale, regular $549; BuyDig same
  price); Bose SoundLink Flex 2nd Gen @ B&H $159 -> $99 (InStock,
  Holiday Savings $60; Abt also $99); Logitech K860 @ Dell $119.99
  -> $149.99 (Dell direct, MPN 920-009166); Pixel Watch 4 41mm @
  CDW $439.99 -> $341.99 (expected in stock in 1-3 days); ASUS
  Keris II Ace @ ASUS $109.99 -> $159.99 (InStock — promo ended);
  G502 X Plus @ B&H $159.99 -> $149.99 (InStock, Holiday Savings
  $40 off $189.99); ROG Pelta @ ThinkEdu $129.99 -> $148.99
  (InStock, MPN A501ROGPELTABLK); Magic Keyboard Touch ID +
  Numeric Keypad @ Best Buy $179.99 -> $161.99 (clearance, sold by
  Best Buy); K2 HE @ Byok $139.99 -> $129.99 (price confirmed, but
  the page shows that variant sold out — the feed carries no stock
  for it). Trivial (<$5, no page check): SoundLink Plus @ Macy's
  +$3.99; Pro X TKL @ ThinkEdu +$1.00; Harpe Mini Core @ Best Buy
  +$0.14; Frame 4000D @ Corsair +$5.00 (at threshold, not over).
- Feed rows proven wrong and excluded (13 KNOWN_BAD): Anker Prime
  26K @ Anker $329.99 is the with-charging-base bundle (SKU B110A),
  catalog explicitly excludes it (pinned standalone is $229.99);
  Macy's PS5 Pro $1,945.99 is marketplace ("will not ship in
  Macy's packaging") and the page shows $1,897.99 (yesterday's
  $1,874.99 is the same listing, added too); J&L Game Switch 2 Pro
  Controller $199.99 is the Resident Evil Requiem Edition
  (URL says so, title does not — same builder gap as the PROLED
  XDR case: a different variant in the URL is not checked when the
  model token matches the title); GameStop Xbox Wireless Headset
  $64.99 URL is the wired stereo headset, not the wireless
  headset; B&H G915 X $199.99/$259.99 is the Clicky 920-012704
  (UPC 097855195029), catalog pins Tactile 920-012670 (UPC
  097855195005); Walmart Switch Pro Controller $43.79 is
  marketplace seller ID EXPRESS TRADING and the page says "First
  Copy" (counterfeit, not genuine Nintendo); MelroseMac Magic
  Keyboard $149 is the Touch ID variant MXCK3LL/A, catalog pins
  no-Touch-ID MJLX4LL/A (yesterday's $99 row was the right
  variant); CDW Watch8 40mm $399.99 is the 4G LTE variant,
  catalog pins Bluetooth SM-L320NDAAXAA; NFM Colorsoft page shows
  $269.99, feed says $284.99; J2Games N64 $19.99 is the Old Skool
  third-party controller (genuine gray still $29.99); MelroseMac
  Magic Mouse $99 is variant 46348329386196 (Black), catalog pins
  White MXK53AM/A ($79 — yesterday's row was the right variant).
- Unverified, left in suspected: Bose SoundLink Flex 2nd Gen @
  Bose $99 — bose.com returns a CloudFront 403; stopped, no
  workaround (B&H $99 confirms the price for the model, Abt also
  $99, so the sale is real but the Bose-direct row itself is
  unconfirmed). Yesterday's unverified Walmart Tune 770NC $99.95
  row is gone from the feed today.
- PS5 Pro UPC, new evidence: the Macy's listing states UPC
  711719024538 — a second source agreeing with the Best Buy
  spec page against the catalog's 711719595946 (verified from
  Amazon US ASIN B0DGY63Z2H + Desertcart + SeekMonkey EAN).
  Catalog unchanged — the Macy's listing is a marketplace
  seller's copy, so this is weak evidence; needs a user decision,
  not a unilateral flip.
- Zero-quote models, recorded not smoothed over: iPad Pro M5 11
  has zero Meta quotes again (ranking still from the Expercom
  identified row, $1,139); Watch8 40mm has only an unverified
  Heyupnow $299 row in Meta (ranking still from the hand rows);
  iPad Air M4 13 has zero Meta quotes again (apple.com $949
  confirmed by patrol, so feed churn, not a delisting). Anker
  Prime 100W's Anker-direct row is gone from the feed (was
  $69.99; anker.com confirmed $69.99 InStock on 2026-11-12, so
  feed churn); Ankersolix/CDW still $69.99, plus a new unknown
  merchant "Ar Lb" $100 (suspected-only, flagged).
- Flagged, left in suspected (unchanged): ShopMyExchange Quest 3S
  $149 (vs $349-349.99 everywhere else — implausibly low,
  unproven); Target Liberty 4 Pro $109.99 (vs Anker $149.99 —
  possible sale, unproven). New unproven rows, suspected-only:
  AirPods Pro 3 @ Walmart $199.00 (marketplace risk), @
  Govauctions $250 / @ Peblswagstore $300 (unverified merchants);
  Watch8 40/44mm @ Heyupnow $299 (unverified merchant); WF-1000XM6
  $298 at ListenUp/Macy's/Sweetwater (three merchants at the same
  new price — looks like a real sale, not page-checked); Xbox
  Series X @ Meijer $499.99 (new low quote, not page-checked).
- Rotation: pending items — MX Master 4 retailer hunt, Walmart:
  no listing found (search returns no walmart.com row; the feed
  has no Walmart row either; the 2026-11-06 attempt was
  bot-blocked). Next retailer: Micro Center. DualSense White UPC
  — no new evidence, not re-searched. M6 Pro UPC closed. Apple
  patrol (rotation back to Apple): iPad Air M4 13 @ apple.com
  $949 confirmed; AirPods Max 2 @ apple.com $549 confirmed; no
  Apple model delisted. H9 white clearance held: ListenUp/
  Crutchfield/Sweetwater still $178, Best Buy hand row $179.99.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.
## 118 — 2026-11-13: Two more INZONE H9 white hand rows added (Crutchfield + Sweetwater $178.00; matched 117→119, rankings stay 105)

- User-approved 2026-11-13 ("继续"). Rows added to the hand file
  (both in_stock true): Crutchfield $178.00 and Sweetwater $178.00.
- Verification: live-browser verified 2026-11-13 15:24–15:25 PT
  (read-only). Crutchfield: $178.00, was $328.00 ($150 off), Low
  stock, Item #158WHG900, MFR #WHG900N/W, Add to Cart clickable.
  Sweetwater: $178.00, was $328.00, savings through 11/22/2026,
  In Stock! Only 1 left in stock, Item ID WHG900NWht, MPN
  WHG900N/W in Tech Specs, green Add to Cart clickable.
  Text-fetch re-check before writing confirms both ($178.00, Low
  stock, MFR #WHG900N/W, JSON-LD LimitedAvailability for
  Crutchfield; $178.00 InStock for Sweetwater, fresh crawl).
- Model tie for these two rows is MPN WHG900N/W, not a page-shown
  UPC — neither page displays a UPC. The catalog UPC 027242923522
  was already verified in BUILD_LOG 116 (DECISIONS 074); no
  identifier change, no new DECISIONS entry, no Kindle pin change,
  no models added, no Amazon touch, no spending.
- Verified numbers from the rebuilt merged snapshot: matched
  offers 117→119, verified rankings stay 105 (H9 was already
  ranked), total offers unchanged at 1,123 (both hand rows
  supersede the feed's suspected rows for the same merchants, per
  the matched-supersede merge rule). Hand models 48, offers
  52→54. H9 now has 4 matched rows (ListenUp $178.00, Crutchfield
  $178.00, Sweetwater $178.00, Best Buy $179.99); only Datavision
  $215 stays suspected. Tests 56 pass.
- Caveat: Sweetwater has only 1 left and the $150-off ends
  11/22/2026; Crutchfield is Low stock — tomorrow's 10:52 PT
  refresh re-checks both. H9 is previous-generation (H9 II out),
  $178 is a clearance price.

## 119 — 2026-11-14: Daily refresh — Meta sweep 250/250, identified 83 offers (0 moves), 13 wrong rows excluded + 3 builder fixes, rankings unchanged at 105

- Full 250-model Meta Catalog sweep (4,992 raw listings, 250/250
  calls OK) + Shopify identified sweep (83 offers, 72 models, 0
  moves; Datavision Tab S10 FE+ 404 skipped, same as
  2026-11-07/08/09/10/11/12/13; Heart Rate Monitors USA
  vivoactive-6 handle now 404s — was a 301 on 11-13 — so that model
  stays out of the identified stream until the handle is fixed; the
  site merge still carries its 2026-11-12 row). Snapshot
  `data/eval_snapshots_2026-11-14.json`: 1,021 quotes / 210 models
  (prev 1,011/213). Site rebuilt (1,133 offers, 119 matched, 105
  verified rankings — unchanged). Tests 56 pass.
- Confirmed moves (read-only page checks): Garmin sale propagation
  from 11-13 — Forerunner 265 / Venu 3 / 965 -$150, Edge 1050 / 850
  -$100, Edge 540 / 165 / Vivoactive 6 -$50, now at BrandsMart,
  NFM, Kohl's, Target, Als, Eriksbikeshop, Excelsports, Trekbikes,
  Cabelas, Mackspw, Ascentoutdoors; NFM Forerunner 265 $299.99
  live-browser confirmed (On Sale, comp $449.99, Add to Cart);
  Forerunner 965 @ Miyaradventures $444.99 (JSON-LD InStock, all
  variants $444.99 — $5 under the Garmin sale price) and Vivosmart
  5 @ Miyaradventures $134.99 (S/M variant) confirmed; HyperX
  Pulsefire Haste 2 (wired) @ HyperX $89.99 -> $59.99 (og metadata,
  Black Available); ROG Pelta @ ThinkEdu $148.99 -> $129.99
  (og metadata InStock, MPN A501 ROG PELTA/BLK); SoloCast 2 @ Best
  Buy $44.99 -> $59.99 (Sold by Best Buy, JSON-LD InStock); MX
  Vertical @ Jestik $137.99 -> $152.99 (og metadata InStock, SKU
  910-005447, above-list small-retailer markup); Dell U3225QE @
  Tekswork $1,278.81 -> $1,029.99 — price confirmed on the page but
  stock is contradictory (page text "Sale Sold out" vs JSON-LD
  InStock), reported as price-confirmed / stock-unclear. WF-1000XM6
  $298 confirmed as a real sale (ListenUp page: Black $298.00
  Available; 8 merchants at $298.00; matched Moon Audio $298).
  SoundLink Flex 2nd Gen $99 re-confirmed at Abt (PRICE DROP, save
  $60, manufacturer rebate ends 12/27/2026, limit 2, JSON-LD
  InStock) — corroborates this morning's B&H + Abt verification;
  the B&H/Abt hand rows are NOT added (recommendation pending the
  user's nod since this morning); Bose direct $99 still unverified
  (bose.com page carries no price in its 21-day-old crawl).
- Feed rows proven wrong and excluded (13 pairs + 2 host blocks):
  Bose QC Earbuds @ Bose $149 (live-browser check: page shows
  $179.00, no $149 sale price); Best Buy H9 White $178 is Adorama
  marketplace on the Best Buy page — Best Buy's own listing is
  still $179.99 (live-browser verified, SKU 6510363, Sold by Best
  Buy), so the $179.99 hand row holds; Macy's PS5 Pro $1,842.99
  and Series S $580.99 are marketplace ("will not ship in Macy's
  packaging"; page $1,845.99 / $580.99 vs $749.99 / $379.99 MSRP) —
  the PS5 Pro page also restates UPC 711719024538, the same
  marketplace copy as the $1,945.99 row, not a new independent
  source for the UPC decision (still awaiting the user's nod);
  Surface Laptop 13 Best Buy $1,499.00 (Dune colorway, sold by PC
  Heaven marketplace) and $1,499.99 (X2 Elite 12-core Dune) and
  NFM $1,339.99 (X2 Elite) — catalog pins the X2 Plus 10-core
  Platinum, whose own Best Buy page is still $1,169.99 (JSON-LD
  InStock, SKU 12740896), so the diff's "$1,169.99 -> $1,499.00"
  move was a feed-composition artifact, not a price rise; G915 X
  Lenovo $199.99 is the Clicky switch and NFM $199.99 is Linear —
  catalog pins Tactile 920-012670; Mainevintagetoys N64 $19.99 is
  the Old Skool third-party controller (same pattern as J2Games);
  Dkhardware Access Controller $194.87 is Altronix access-control
  hardware; Focus Camera LinkBuds Clip $198 is the Greige colorway;
  Myshopify PartyBox Stage 320 $599.95 is an unnamed myshopify
  storefront (host blocked) and Bodeguitadelahorro $543.47 is a
  Spanish-language LatAm store (host blocked); Corsair K65 Plus
  Wireless @ Corsair $129.99 is the TACTILE variant (CH-91D441F-NA),
  catalog pins the MLX Red linear CH-91D401L-NA.
- Builder fixes (validated by rebuilding 2026-11-13 from its raw
  files: 6 quotes removed, each verified correct): (a) keyboard
  switch type (tactile/clicky/linear) is now compared on its own,
  ungated — the old check only ran when the title contained
  "switch" and compared only the first switch word, so "Brown
  Clicky Switch" passed against pinned "GL Tactile (Brown)" and
  "Linear" titles with no "switch" word were never checked;
  (b) config_pairs now reads hyphenated counts ("10-core") — the
  Surface Laptop's pinned 10-core never entered the variant pairs,
  so the X2 Elite 12-core title passed; (c) COLOR_WORDS gains
  "dune" (Surface color) and "greige" (LinkBuds Clip colorway).
  KNOWN_BAD gains the 12 tuples above; BLOCKED_HOSTS gains
  sc0m4g-fq.myshopify.com and bodeguitadelahorro.com.
- Surface Laptop 13 Platinum added to CARRIED: the feed dropped
  the Platinum row today and the only remaining rows were the
  excluded Dune/Elite ones, so the model would show zero offers.
  Carried Best Buy $1,169.99 (browser-verified 2026-11-14). Early
  Black Friday price ends Nov 15 — the next refresh must re-check
  the Platinum page before trusting the carry.
- Unverified: G502 X Plus @ NFM $146.99 (page shows "See Price in
  Checkout", no numeric price; in stock in Omaha store); Xbox
  Series X @ Walmart $899.99 (bot check "Robot or human?", no
  workaround); Bose Flex 2nd Gen $99 at Bose direct (see above).
  Zero-quote models: 41 (incl. Surface Laptop 13, G915 X, K65 Plus
  — all due to today's exclusions, not delistings; iPad Pro M5 11
  and iPad Air M4 13 still zero; Watch8 40mm only unverified
  Heyupnow $299; Watch8 44mm Best Buy $298.00 is back in the feed).
  Datavision rows vanished from the Meta feed wholesale (incl. the
  H9 $215 suspect row — H9 white now has only the 4 matched rows
  plus Focus Camera $178 suspected). AirPods Pro 3: yesterday's
  unproven Walmart $199 / Govauctions $250 / Peblswagstore $300
  rows are gone; new unproven rows BJ's $199.99 and Plug $199.99
  (Plug is a refurb seller) stay suspected, not page-checked.
- Rotation: pending items — MX Master 4 Micro Center hunt: no
  standard Graphite 910-007558 listing (only the for-Mac Black
  910-007575, $119.99 InStock); next retailer Staples. Sony
  patrol: WH-1000XM6 Black $379.99 at Sony direct (save $80 vs
  $459.99), unchanged from the Nov 3 check; latest page copy
  crawled 2026-11-02, no explicit stock wording. DualSense White
  UPC — no new evidence, not re-searched.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 120 — 2026-11-14: Two Bose SoundLink Flex 2nd Gen black hand rows added (B&H Photo + Abt $99.00; matched 119→121, rankings stay 105)

- Both rows text-fetch verified 2026-11-14 (fresh crawls, no
  contradiction with the parent's morning verification; Abt $99 was
  also re-confirmed by the 10:52 PT daily refresh): B&H Photo
  $99.00 — In Stock, No Store Display, $159.00 struck through,
  Holiday Savings $60.00, Add to Cart, free delivery Wed Nov 18,
  spec column prints UPC 017817852470, Color Black, JSON-LD $99.00 /
  InStock; Abt $99.00 — PRICE DROP $99, Save $60, manufacturer
  rebate ends 12/27/2026, Comp. Value $159, Limit 2 per customer,
  JSON-LD $99.00 / InStock, model 887612-0100 in title and JSON-LD.
  Added on user approval 2026-11-14 ("继续").
- Effect: Flex 2nd Gen black lowest matched price $159.00 (Beach
  Camera) → $99.00; matched offers 119→121, verified rankings stay
  105 (model already ranked), total offers unchanged at 1,133 (both
  hand rows supersede the feed's suspected Abt/B&H rows for the same
  merchants). Hand file: 48→49 models (Flex is a new hand-file
  entry), 54→56 offers. Bose's own $99 row NOT added — its page is
  still blocked, not verified; it stays suspected.
- Both are promo prices (B&H Holiday Savings $60; Abt manufacturer
  rebate to 12/27/2026), so the daily refresh re-checks them; they
  may move again in the Black Friday period. No catalog identifier
  change (Flex black UPC 017817852470 / MPN 887612-0100 already
  verified), no DECISIONS.md change, no models added, no Amazon
  touch, no spending, no registrations, no purchases. Tests 56 pass.

## 121 — 2026-11-14: Expansion batch 2 added — catalog 250 → 300 (DECISIONS 075)

- User-approved 2026-11-14 17:25 PT ("先开第二批 50"). 50 models
  added from data/candidates_batch2_300.md (drafted 2026-11-11):
  11 UPC verified, 39 pending; 18 brands; new categories
  accessories / cameras / docks. Overlap re-verified by script
  (keys + verified UPCs + MPNs vs the 250-model snapshot): 0
  collisions. All 11 verified UPCs re-verified with a second
  agreeing source at add time.
- Kindle 16GB 2024 added as drafted (UPC pending, MPN B0CNV9F72P):
  variant pinned to the 2024 ad-supported model; $149.99 confirmed
  as the current price (Abt InStock, Best Buy sold-by-Best-Buy),
  the Aug 2026 hike from the $109.99 launch MSRP. No Reserve swap.
  Flag re-checks: ULT FIELD 7 B&H stock conflict unresolved (no
  B&H row); ULT FIELD 5 Best Buy $349.99 InStock confirmed; Tune
  Beam 2 Black JBL.com US $109.95 InStock confirmed; Q5 Max Red
  keychron.com US Available confirmed; AW2725DM Dell US $199.99
  confirmed; U4025QW Dell US $1,749.99 confirmed, MPN corrected to
  K1VW5. Reserve (Bose TV Speaker 2nd Gen) stays out.
- Effect: models 250→300, verified identifiers 124→135, pending
  126→165; matched offers 121 and verified rankings 105 unchanged
  (new models have no quotes yet, batch-1 precedent). Total offers
  unchanged at 1,133. Site rebuilt (303 pages). Tests 56 pass.
  No Amazon touch, no spending, no registrations, no purchases.

## 122 — 2026-11-15: Daily refresh — first full sweep of 300 models; builder hardened against wrong-variant rows

- Meta sweep 300/300 calls OK. Snapshot 2026-11-15: 300 models, 255
  with quotes, 1,219 offers; 37 price moves, 300 new quotes, 125
  disappeared quotes (diff vs 2026-11-14). Identified stream:
  72 models, 83 offers, 2 skipped (known 404s: Heart Rate Monitors
  USA vivoactive-6, Datavision Tab S10 FE+). Site rebuilt:
  1,331 offers, 121 matched, 105 verified rankings, 303 pages.
  Eval 1,219 quotes, 0 identifier matches (by design). Tests 56 pass.
- Black Friday week: JBL cuts confirmed on merchant pages — Bar
  1300X MK2 $1,699.95→$1,199.95 (JBL + 4 merchants), Tour One M3
  Smart Tx $449.95→$149.95 (JBL), Xtreme 4 $379.95→$269.95 (JBL,
  Electronicsexpo), Charge 6 $199.95→$139.95 (JBL), Flip 7
  $149.95→$99.95 (JBL), Clip 5 $79.95→$49.95 (JBL), PartyBox Stage
  320 $629.95→$439.95 (RC Willey), Live 680NC $159.95→$79.95
  (Sweetwater, $80 rebate to 12/05). Also confirmed: HyperX Alloy
  Rise 75 $169.99→$84.99, QuadCast 2 S $149.99→$199.99 (sale ended),
  Cloud III S $129.99→$139.99 (sale ended), HP OMEN 32x $503.99→
  $839.99 (yesterday's row was a bad feed row), Forerunner 965
  $599.99→$449.99 (Confluence Running, Garmin sale), Instinct 3
  AMOLED 45mm $349.99→$249.99 (Kohl's), Flex 2nd Gen $159→$99
  (Lenovo, matches B&H/Abt), BlackWidow V4 Pro Green $199.99→
  $179.99 (B&H), G502 X $79.99→$99.99 (BrandsMart), G502 X Plus
  $188.99→$178.99 (Staples), Wolverine V3 Pro $149.69→$199.99
  (Best Buy, sale ended), LinkBuds Clip $198→$228 and WF-1000XM6
  $298→$328 (ListenUp, sales ended). Identified stream agrees on
  all four HyperX/Sony moves. Garmin sale propagation continues.
- Builder hardening (hidden_files/build_snapshot.py): 27 new
  KNOWN_BAD tuples; COLOR_WORDS + matcha/quartz/camoflage;
  BLOCKED_HOSTS + lacuracaonline.com (El Salvador) and
  spinneyslebanon.com (Lebanon); TITLE_EXCLUDE_WORDS + "japanese
  import"; new title_matches checks — LTE, Scribe, Paperwhite,
  Touch ID, numeric keypad. Validation: rebuilding 2026-11-14
  with the new builder changes only 7 rows, all correct
  wrong-variant exclusions (MelroseMac Magic Keyboard $199; Best
  Buy Touch ID keyboards $134.99/$149.99 vs the no-Touch-ID model;
  Pixel Watch 4 LTE $449.95/$449.99/$469.98; Watch9 LTE $429.99).
  A first-draft Touch ID check falsely dropped the numeric-keypad
  model's rows (its variant does not name Touch ID); caught by the
  same validation and narrowed to "no touch id" before use. The
  rebuild also caught two Paperwhite rows ($199.99, Best Buy +
  Target) matched to the base Kindle 16GB 2024 — excluded, leaving
  three correct $149.99 rows.
- Unverified, left in suspected (not excluded): Walmart Switch Pro
  Controller $37.50 (Walmart page bot-blocked); Electronic Express
  BlackShark V3 Pro $219.99 (page shows no price); CDW Pixel Watch
  4 41mm $439.99 (title silent on LTE); Quill Origins 65 Aqua
  $114.99 (likely Red switch, title silent); Ar Lb Origins 65 $85
  (unproven merchant). Tour Pro 3 black now has zero Meta quotes
  (feed churn — JBL/Best Buy rows gone, not a delisting).
- Rotation: MX Master 4 Graphite — Staples has no standard
  Graphite 910-007558 (for-Mac Black 910-007575 $120.11, White
  Silver 910-007574 $123.09, Pale Gray 910-007559 $120.08); next
  retailer Office Depot. Nintendo patrol: Switch 2 $499.99 regular,
  Mario Kart World bundle $549.99 regular / $499.99 promo Nov 22–
  Dec 5, no delistings. Surface Laptop 13 Best Buy carried row
  re-checked $1,169.99 InStock — holds; watch item: page also shows
  "Sold & shipped by antonline" (ambiguous, may attach to another
  config on the merged page).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 123 — 2026-11-16: Daily refresh — Black Friday cuts deepen; four Best Buy marketplace rows excluded

- Meta sweep 300/300 calls OK. Snapshot 2026-11-16: 300 models, 260
  with quotes, 1,187 offers; 57 price moves, 153 new quotes, 179
  disappeared quotes (diff vs 2026-11-15). Identified stream:
  72 models, 83 offers, 2 skipped (same known 404s: Heart Rate
  Monitors USA vivoactive-6, Datavision Tab S10 FE+). Site rebuilt:
  1,300 offers, 121 matched, 105 verified rankings, 303 pages.
  Eval 1,187 quotes, 0 identifier matches (by design). Tests 56 pass.
- Black Friday week, second wave — page-confirmed cuts: JBL Tour
  One M3 Smart Tx $449.95→$149.95 (Wellbots; JBL direct $149.95
  confirmed), Boombox 4 $549.95→$399.95 (JBL direct confirmed),
  PartyBox 330 $629.95→$499.95 (Target $499.99 confirmed; Macy's
  $499.95 / NFM $499.95 corroborated), Live Buds 3 $229.99→$99.99
  (Kohl's confirmed; P.C. Richard $99.95 confirmed), Xtreme 4
  $379.95→$279.95 (Rockandsoul confirmed), Live 680NC $159.95→
  $79.95 (JBL direct confirmed, live browser), Tab S10 Lite
  $399.99→$299.99 (Best Buy confirmed), Stage 320 $499.95→$439.95
  (P.C. Richard confirmed). Sony sale: MDR-M1 $269.99→$199.99
  (Sony direct confirmed, live browser; Sweetwater $198, B&H /
  Guitar Center / Musician's Friend $199.99), LinkBuds Fit
  $199.99→$179.99 (Sony direct confirmed, live browser; Abt /
  Crutchfield $178), WF-C710N $98→$78 at four merchants (Beach
  Camera confirmed), WF-1000XM5 $248→$328 and WH-1000XM6 $378→
  $458 at B&H (sales ended, confirmed), WF-1000XM6 $298→$328
  (B&H confirmed), MDR-MV1 $418→$328/$329.99 (B&H confirmed),
  MDR-7506 $113→$98 (Sweetwater confirmed), WF-C510 $58→$48
  (B&H confirmed), Pelta $104.99→$129.99 (Best Buy confirmed),
  Dell S3225QS $329.99→$379.99 (Best Buy confirmed, sale ended),
  Forerunner 165 $249.99→$199.99 (RoadRunner Sports confirmed),
  DeathAdder V3 HyperSpeed $99.99→$59.99 (P.C. Richard confirmed,
  now OutOfStock), ULT Wear $249.99→$149.99 (RC Willey confirmed;
  Focus Camera $148→$248 is yesterday's bad row vanishing, not a
  rise), LinkBuds Fit Audio46 $199.99→$229.99 (price UP, confirmed).
- Builder hardening (hidden_files/build_snapshot.py): 19 new
  KNOWN_BAD tuples — 13 wrong-variant rows (ASUS Japan yen row,
  Legion Go S 32GB/1TB, Vivosmart 5 Large band x2, Mac mini 1TB,
  Studio Display nano-glass, Kindle Paperwhite-on-base-Kindle,
  MX Keys S for-Mac, Access-controller hardware x2, N64 Old Skool,
  G502 X wireless, two unnamed myshopify storefronts), 4 Best Buy
  feed rows proven to be marketplace sellers on their own pages
  (G915 X $199.99 EP Holdings, Switch 2 Camera $64.99 Electronic
  Express, Pulse Elite $109.99 Newegg Official, OMEN 27QS G2
  $249.99 Pryced LLC — page JSON-LD shows $229.99), HP Haste 2
  $59.99 (wired PDP, catalog pins wireless), Beach Camera ULT
  FIELD 7 $996 (2-pack bundle). BLOCKED_HOSTS +3 (two unnamed
  myshopify storefronts, tecnocostoec.com Ecuador);
  TITLE_EXCLUDE_WORDS + "old skool", "prox reader"; new checks —
  bare country-code first path segment (non-US), "t" as TB alias,
  "nano glass" / "nano-glass", "kindle paper", Logitech-only
  for-Mac, wired/wireless; prev-median anchor now skips KNOWN_BAD
  rows (the ASUS Japan row had poisoned Ally X's prev median to
  $85,399.99 and dropped the good $999.99 US row). Validation:
  rebuilding 2026-11-15 with the fixed builder changes only 11
  rows, all correct exclusions; total 1,208 vs committed 1,219.
  A first-draft for-Mac check falsely dropped the Apple numpad
  keyboard's Best Buy rows; caught by the same validation and
  scoped to Logitech before use. G915 X now has zero Meta quotes
  (its only row was the excluded marketplace row).
- Unverified, left in suspected (not excluded): Bose Smart Ultra
  Soundbar $679→$649 (bose.com 403 CloudFront in the live browser);
  BJ's PartyBox Stage 320 $569.99→$379.99 (BJ's price is member-only
  behind sign-in — read-only, no sign-in); Macy's Boombox 4
  $399.95 (Macy's page JSON-LD shows $0.00 / OutOfStock, no usable
  price); Best Buy WF-1000XM5 $328 (corroborated by B&H same price,
  not separately page-checked); Office Depot MX Vertical $99.99
  (corroborated by Logitech direct $99.99 sale). Still unproven
  from earlier days: Threadfellows Anker Prime 20K $187.43,
  Switch 2 Camera RC Willey $25 / P.C. Richard $29, Bitjumpgames
  Switch neon $199.99, Tecisoft Tab S11 Ultra $1,982.81,
  Magiccellularpr PS5 Pro $1,000, Martly21 MX Master 3S $161.98,
  Mavybdirect soundbar $1,134.99, Pens WH-CH520 $196.40, Target
  Liberty 4 Pro $109.99, AirPods Pro 3 BJ's $199.99, Walmart
  Switch Pro $37.50 (bot-blocked).
- Rotation: MX Master 4 Graphite — Office Depot has no standalone
  910-007558 listing (site search returns only MX Vertical / older
  mice); Sweetwater carries MX Master 4 at $119.99 InStock but the
  page text pins neither color nor part number (URL slug suggests
  Black 910-007560), so the Graphite hunt continues — next
  P.C. Richard (Black 910-007560 $119.99 InStock seen in search).
  Logitech patrol: MX Master 4 Graphite $119.99 InStock at
  logitech.com, MX Vertical $99.99 sale; new list-only products
  spotted (MX Master 4 Special Edition $119.99, MX Keypad $99.99)
  — not adding without approval. The 11-row overnight probe
  proposal (ULT FIELD 7/3/5, Bose soundbar, Boombox 4, PartyBox
  330, Apple Pencil USB-C, Live Buds 3, G915 X TKL, Liberty 5 Pro,
  AW2725Q) is still awaiting the user's nod; ranking stays 105.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 124 — 2026-11-16: 11-row hand-row proposal executed (9 landed, 2 dropped on price moves)

- User approved all 11 rows 2026-11-16 12:27 PT ("继续"). Each row
  re-verified on the live merchant page at add time (text-fetch,
  2026-11-16 20:29 UTC). 9 landed in the hand file (49→58 models):
  ULT FIELD 7 Best Buy $499.99 (SRSULT70, SKU 6577677), ULT FIELD 3
  Best Buy $209.99 (SRSULT30/B, SKU 6620180), ULT FIELD 5 Best Buy
  $349.99 (SRSULT50/B, SKU 6620181), Boombox 4 Best Buy $399.95
  (JBLBOOMBOX4BLKAM, SKU 6644592), PartyBox 330 B&H $499.95 (UPC
  050036422154 on spec page), Apple Pencil USB-C B&H $79.00
  (MUWA3AM/A), Live Buds 3 B&H $99.95 (UPC 050036401661 on spec
  page), Liberty 5 Pro Best Buy $169.99 (D1203Z11, SKU 6673214),
  AW2725Q Best Buy $899.99 (SKU 6640501). Verified rankings 105→114,
  matched offers 121→130, total offers 1,300→1,308 (PartyBox 330's
  suspected B&H sweep row was superseded by the identified hand
  row). Tests 56 pass. Site rebuilt (303 pages).
- 2 dropped on price moves since the 2026-11-15 probe: Bose Smart
  Ultra Soundbar Best Buy $649.00 — live page now $999.00 new
  self-operated ($649 is the open-box/marketplace range low);
  Logitech G915 X TKL Best Buy $209.99 — deal ended, live price
  $229.99. Neither row added; both models stay unranked and can be
  re-proposed at the new prices.
- Caveat: on the 2026-11-16 text extraction the buy-box "Add to
  Cart" button text did not surface for ULT FIELD 3, ULT FIELD 5
  and Boombox 4 (only accessory buttons); Add to Cart was verified
  by the 2026-11-15 probe and price/seller/JSON-LD InStock were
  confirmed live today. Recorded in each row's hand-file source
  string. ULT FIELD 3's .p URL resolves to marketplace SKU 13262517
  (Back in the Box, $179) — the hand row uses the
  /product/.../sku/6620180 self-operated URL.
- No catalog identifier changes, no DECISIONS.md changes, no models
  added, no Amazon touch, no spending.

## 125 — 2026-11-16: Expansion batch 3 executed (300 → 350 models)

- User approved the third batch of 50 2026-11-16 19:32 PT ("按推荐批
  50 款"), with the two adjustments from the recommendation: Echo
  Show 8 out, JBL Live Flex 3 in from Reserve; Switch 2 Carrying
  Case UPC re-checked at add time. Catalog 300 → 350, verified
  identifiers 135 → 150, pending 165 → 200. Tests 56 pass. Site
  rebuilt (353 pages — 350 models + method/principles + index).
- Overlap re-verified at add time by script against the 300-model
  snapshot (keys + verified UPCs + MPNs, intra-batch included):
  0 collisions.
- Add-time re-verification corrected the draft on 9 of its 19
  "verified" identifiers — full detail in DECISIONS 076. Corrected
  and kept verified (5): G502 X LIGHTSPEED → 910-006178 /
  097855167057 (the draft's numbers belong to the wired G502 HERO,
  a different model — the draft's "same SKU" claim is wrong);
  K70 PRO TKL → CH-911911G-NA / 840006683650 (draft UPC was Hydro X
  tubing); K70 CORE TKL → CH-911911E-NA / 840006678786 (draft UPC
  was Dominator Platinum DDR4); Apple TV 4K 4th gen → MLFF4LL/A /
  195951453064 / $299 (draft MPN/UPC/price all wrong); AirTag 2nd
  gen → MFE94LL/A / 195950667295 (draft MPN/UPC both wrong).
  Demoted to pending (4): HomePod mini 2 (MPN + UPC both found in
  no source; price $99 → $149), HomePod 2nd gen UPC (no source;
  MPN confirmed; price $299 → $349), G309 UPC (claimed B&H spec,
  no second source), Live Flex 3 UPC (claimed B&H spec, no second
  source). Confirmed as drafted (10): Bar 9, Bar 8, Lifestyle
  Ultra, QC 2nd Gen, Vibe Beam 2, Tune Flex 2, Tune Buds 2,
  PartyBox 520, HRM-Fit, Switch 2 Case (re-confirmed via the
  search-engine cache of Nintendo's official page, SKU 123697;
  direct URL 404'd).
- New category "streaming-devices" (Apple TV 4K); smart-displays
  drops out with Echo Show 8. ULT TOWER 9 UPC conflict stays
  pending; Bose TV Speaker MPN corrected to 901067-1100. No model
  dropped. No Amazon touch, no spending.

## 126 — 2026-11-17: Daily refresh — first full 350-model sweep; Sony/Garmin cuts, nine bad rows excluded

- Meta sweep 350/350 calls OK (first full sweep of the 350-model
  catalogue). Snapshot 2026-11-17: 350 models, 301 with quotes,
  1,414 offers; 38 price moves, 365 new quotes, 147 disappeared
  quotes (diff vs 2026-11-16). Identified stream: 72 models, 83
  offers, 2 skipped (same known 404s: Heart Rate Monitors USA
  vivoactive-6, Datavision Tab S10 FE+). Identified moves: Garmin
  Edge 1050 $699.99→$599.99 and Edge 850 $599.99→$499.99 (Contender
  Bicycles — Garmin sale propagation), Cloud III S $139.99→$129.90
  (HyperX). Site rebuilt: 1,536 offers, 130 matched, 114 verified
  rankings, 353 pages. Eval 1,414 quotes, 0 identifier matches (by
  design). Tests 56 pass.
- Page-confirmed cuts: JBL PartyBox 330 $629.95→$499.95 (Abt,
  manufacturer rebate ends 2026-12-05); Garmin Edge 850
  $599.99→$499.99 (Wheel & Sprocket); Samsung Tab S10 Lite
  $399.99→$299.99 (P.C. Richard) and Tab A11+ $294.99→$198.99
  (NFM); Sony MDR-MV1 $418→$328 (Focus Camera), MDR-M1 $268→$198
  (Focus Camera; the Target $198 row is sold by Focus Camera),
  PULSE Explore $199.99→$119.99 (P.C. Richard, now OutOfStock),
  PULSE Elite $149.99→$109.99 (Target/GameStop/P.C. Richard),
  WH-1000XM6 $458→$378 and WF-1000XM6 $328→$298 (B&H, Holiday
  Savings), WF-C510 $58→$48 (Focus Camera); HyperX Cloud III
  $69.99→$57.99 (Black-Red variant) and Cloud III S
  $139.99→$129.90 (Black-Red, pinned), SoloCast 2 $59.99→$44.99
  (Best Buy); Razer Wolverine V3 Pro $199.99→$149.99 (Best Buy);
  DualSense White $74.99→$54.99 (Kohl's); DualSense Edge
  $199.99→$169.99 (GameStop/Lenovo — the Macy's $169.99 row carries
  the marketplace marker). Rises confirmed: WF-1000XM5 $248→$329.95
  (P.C. Richard, sale ended), G502 X $79.99→$99.99 (P.C. Richard),
  Buds4 Pro $219.99→$259.99 (Target — the $219.99 row was the
  non-US Global Model). HomePod mini 2 Midnight $149 confirmed on
  apple.com (MGHJ4AM/A); the $129 Apple row is the 1st-gen
  MTJT3LL/A. Tour One M3 $149.95 stands (JBL page + Macy's /
  Walmart / Electronic Express; the JBL feed row's absence is feed
  churn, not a delisting).
- Non-moves (feed artifacts, excluded): JBL Bar 1300X Walt's
  $1,939.90 (soundbar + 5-year protection-plan bundle; standalone
  $1,199.95); Mac Studio B&H $2,649 (1TB config) and $8,899
  (maxed config — catalog pins 36GB/512GB, $2,499); Haste 2 $59.99
  rows at Best Buy / HyperX (wired variant; wireless stays
  $89.99 — the diff's HyperX $59.99→$89.99 line is the wired row
  being replaced, not a rise); Bose SoundLink Micro 2nd Gen $79
  (Twilight Blue) / $129 (Sandstone) / $232 (2-pack set) — catalog
  pins Black, $129 at Best Buy / Abt / Electronic Express.
- Builder (hidden_files/build_snapshot.py): +9 KNOWN_BAD tuples
  (Target MDR-M1 marketplace; Macy's DualSense Edge + MDR-MV1
  marketplace markers; Bose Micro color/set rows; HyperX Cloud
  III S $129.99 Black-Blue; Macy's Lifestyle Ultra $1,798
  marketplace, 2x list; Apple HomePod mini 2 $129 1st-gen) and
  threadfellows.com added to BLOCKED_HOSTS (promo/corporate-gift
  channel — 6-piece minimum, logo customization; Prime 20K
  $229.50 / Boom 2 $183.50 page-verified, both excluded).
  Validation: rebuilding 2026-11-16 with the new builder changes
  7 rows, all correct exclusions (2 Mac Studio configs, Bose
  Micro, Haste 2 HyperX, Razer $300 sanity drop, 2
  Threadfellows). Watch item: Bose Lifestyle Ultra $1,099 Bose
  row (LSULT-SOUNDBAR-BLK-120V-AST) — config unresolved, standing.
- Unverified, left suspected: Tab S11 NFM $698.99 (page carries no
  price) and Macy's $769.00 (merged multi-variant page, JSON-LD
  $1,079.00); Forerunner 165 RoadRunner $249.99 (price range across
  variants, Black not isolated); K860 Dell $119.99 and Live Beam 3
  AT&T $299.95 (no price renders on either page, per Dell
  precedent); Target Colorsoft $169.99 (page $289.99).
- Rotation: MX Master 4 Graphite — P.C. Richard carries only the
  Black variant 910-007560, $119.99 InStock, no standalone
  Graphite listing; next retailer Abt. Small-brands patrol:
  Keychron Q1 Max $229.99 and K2 HE $129.99 in stock at
  keychron.com and Best Buy; no delistings, no models added.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 127 — 2026-11-17: Batch-3 verified-unranked hand rows executed (13 landed, 1 dropped)

- Probe of the 15 verified-unranked batch-3 models found 14
  addable rows; user approved all 14 ("按推荐加 14 行",
  2026-11-17 15:59 PT). 13 landed: Bar 9 B&H $1,398.00, Bar 8
  B&H $998.00, Lifestyle Ultra Best Buy $1,099.00, Vibe Beam 2
  B&H $39.95, Tune Flex 2 Best Buy $49.95, Tune Buds 2 B&H
  $49.95, PartyBox 520 Best Buy $699.95, G502 X LIGHTSPEED Best
  Buy $139.99, K70 PRO TKL Best Buy $169.99, K70 CORE TKL Best
  Buy $99.99, Apple TV 4K Best Buy $299.00, AirTag 2nd gen Best
  Buy $23.00 (holiday deal, ends within ~6 hours), HRM-Fit
  BikeTiresDirect $149.99 (approved backup; Garmin direct showed
  price only). Hand file 58 models / 65 rows → 71 / 78.
- Dropped: Bose QC Headphones 2nd Gen. Abt $359.00 Add to Cart
  never verified live (probe, add-time fetch, search); Best Buy
  $299.00 backup (SKU 13242104) confirmed sold & shipped by
  WackyJacky (marketplace) — excluded. Model stays unranked.
  Lead, not added: Crutchfield $359.00 InStock + Add to Cart.
- Live re-verification at add time, all 2026-11-17: B&H Bar 9 /
  Bar 8 / Vibe Beam 2 / Tune Buds 2 clean two-signal (In Stock +
  Add to Cart + JSON-LD InStock, UPC on page); K70 PRO and G502 X
  Add to Cart in buy-box position; Tune Flex 2, PartyBox 520,
  K70 CORE, Apple TV 4K, Lifestyle Ultra — price, sold-by and
  JSON-LD InStock live, buy-box button text not in extraction,
  caveat recorded in source string (ULT FIELD 3/5 precedent).
  Apple TV 4K InStock today overrides the 2026-11-16
  "Unavailable" snippet. AirTag 2 $23.00 deal countdown seen on
  page. HRM-Fit backup JSON-LD $149.99 / InStock live.
- Result: ranking 114 → 127, matched 130 → 143, total offers
  1,536 → 1,545 (+9, not +13: 4 hand rows superseded
  same-merchant same-price suspected rows via (merchant,
  identifier) dedupe). Tests 56 passed. No catalog identifier
  changes, no models added, no Amazon touch, no spending.

## 128 — 2026-11-17: QC 2nd Gen Crutchfield row held — live verification not completed

- Trigger: user said "继续" (2026-11-17 22:46 PT) after the
  recommendation to add the Crutchfield $359.00 row for Bose QC
  Headphones 2nd Gen — the one row dropped from the 13-row
  execution (DECISIONS 077).
- Done: attempted live re-verification of the Crutchfield page
  (Item # 018QCHG2BK, MFR # 895491-0100): browser.open returned
  only the 2026-11-15 16:32 UTC crawl (In stock + Add to cart +
  $359.00); a fresh-copy request (max_age 30 min) failed with
  page_too_old; a direct fetch failed (HTTP 000, blocked). A web
  search returned the same 2026-11-15 crawl plus a 7-day-old
  crawl, both showing identical signals and price, no
  contradiction — but no fresher copy. The 2026-11-17 Meta sweep
  and identified snapshot carry no Crutchfield quote for this
  model.
- Result: row NOT written. Hand file unchanged (71 models /
  78 rows). Model stays unranked; ranking stays 127, matched
  143, total offers 1,545. Tests 56 passed. No catalog
  identifier changes, no models added, no Amazon touch, no
  spending.
- Next: live-browser check of the Crutchfield page; if In stock
  + Add to cart + $359.00 confirm, add the row (expected ranking
  127 → 128, matched 143 → 144).

## 129 — 2026-11-17: QC 2nd Gen Crutchfield row added at live $219.00 (DECISIONS 079)

- Trigger: user said "继续" (2026-11-17 22:46 PT) after the
  recommendation to add the Crutchfield row; the live-browser check
  completed ~22:49 PT.
- Done: live verification of the Crutchfield page (Item #
  018QCHG2BK, MFR # 895491-0100, Black): price $219.00 (former
  $359.00 struck through, Save $140.00), In stock + Add to cart,
  sold by Crutchfield, free 2-day shipping to California. Row
  written to the hand file at $219.00 with the live evidence in
  the source string.
- Price correction: the 2026-11-15 crawl's $359.00 was already
  stale; DECISIONS 078's "$359.00" expectation is superseded.
  The row is written at the live price and the correction is
  recorded in DECISIONS 079.
- Result: ranking 127 → 128, matched 143 → 144, total offers
  1,545 → 1,546. Tests 56 passed. No catalog identifier changes,
  no models added, no Amazon touch, no spending.

## 130 — 2026-11-18: Daily refresh (DECISIONS 021 / 059)

- Trigger: scheduled daily refresh 10:52 PT.
- Meta sweep: 350/350 OK; snapshot 1,401 offers, 300 models
  with quotes (prev 1,414 / 301). 37 price moves, 165 new
  quotes, 179 disappeared — mostly feed churn.
- Page-confirmed cuts: Dell U4025QW $2,399.99 → $1,749.99
  (Dell, live browser; feed price was wrong — carried at
  $1,749.99), MDR-M1 $269.99 → $199.99 and MDR-7506 $114.99 →
  $99.99 (Samys, live browser; instant rebates expiring
  2026-12-13), Wolverine V3 Pro $199.99 → $159.99 (Razer, live
  browser; pinned RZ06-05200100-R3U1), ROG Pelta $129.99 →
  $104.99 (Best Buy), Frame 4000D $94.99 → $119.99 (B&H, rise),
  Pro X TKL $234.99 → $209.99 (ThinkEdu), WF-C510 $69.99 →
  $48.00 (NFM), Magic Keyboard Touch ID numpad $199 → $179
  (B&H), K70 Core $99.99 → $79.99 (Corsair), Alloy Origins 65
  Aqua $99.99 → $79.99 (HP), Magic Mouse $79.99 → $59.99
  (Best Buy), Liberty 5 Pro $185.99 → $169.99 (Soundcore),
  LinkBuds Fit $229.99 → $179.99 (Audio46), Elite Series 2 Core
  $149.99 → $119.99 (P.C. Richard), Cloud Alpha 2 $299.99 →
  $249.99 (HP), QuadCast 2 S $149.99 → $199.99 (HP, rise),
  OMEN 32X $503.99 → $839.99 (HP, rise), OMEN 27QS G2 $309.27
  → $499.99 (HP, rise), HP 960 keyboard $80.99 → $134.99 (HP,
  rise), Nano 70W $25.99 → $39.99 (Anker, rise), Haste 2
  Wireless $78.99 → $89.99 (HP, rise), G309 $75.99 → $69.99
  (ThinkEdu), Falchion RX $169.99 → $192.99 (ThinkEdu, rise;
  Black RLBL variant), Pelta ThinkEdu $129.99 → $148.99 (rise).
- Feed corrections, not real moves: Kindle Colorsoft Target
  $169.99 → $289.99 (page JSON-LD $289.99; the 11-17 $169.99
  was already a known feed error), ROG Azoth ASUS $219.99 →
  $249.99 (stale feed prices $189.99/$219.99 excluded; live
  rog.asus.com model page $249.99 = eShop list).
- Non-moves (feed artifacts / wrong-variant / marketplace,
  excluded — 13 new KNOWN_BAD rows, see CHANGELOG): iPad Pro
  M5 AT&T $47.23 (installment), Live Beam 3 JBL $49.99 (single
  earbud), Studio Display B&H $1,939 (tilt-&-height stand),
  Venu 4 RoadRunner $549.99 (page $449.99), Azoth ASUS $162.99
  (White), $228.99 (Azoth X), Keris II Ace ThinkEdu $181.99
  (White), Wolverine Razer/Best Buy $199.99 (8K variant), Boom 2
  Target $91.98 (Target Plus bundle), Idea Tab Luna Abt $257.67
  (page $289.99), Huntsman V3 Pro Electronic Express $179.99
  (live page $149.99), Alarmo Walmart $79.99 (marketplace
  seller Rare Games Worldwide).
- Identified stream: 71 models, 82 offers, 3 skips (2 known
  404s: Heart Rate Monitors USA vivoactive-6, Datavision Tab
  S10 FE+). One move: WH-1000XM6 Audio46 $459.99 → $379.99,
  page-verified (Black, pinned variant, Available). Silarius
  Galaxy Buds3 FE: the merchant converted the listing to a
  10-pack ($1,499.90, tag moq-pack-2026-11) while keeping the
  standalone MPN/SKU; the bundle guard only checked handle and
  variant title ("Default Title"), so the pack price came
  through as a matched quote. Fixed collect_identified.py:
  BUNDLE_WORDS now ("bundle", "pack of") and the guard also
  checks the product title; the entry now skips with a clear
  log line. Collection re-run twice (first re-run exposed the
  gap — the guard never saw the product title). The site
  snapshot still shows the 2026-11-17 Silarius $195.99 row
  because the identified stream unions across files with no
  expiry — watch item; the merchant no longer sells single
  units, so no new row will replace it.
- Watch items: PlayStation Portal ShopMyExchange $74.95
  (login-gated exchange, unverified; 62% below $199.99 list);
  Bose Lifestyle Ultra $1,099 Bose row (config unresolved,
  standing); Switch 2 carrying case (sold out, restock wait);
  Bose Smart Ultra / G915 X expired-promo rows (unranked).
- Rotation: MX Master 4 Graphite — Abt carries White Silver
  910-007559 and Space Black 910-007560 ($119.99, InStock), no
  standalone Graphite 910-007558 listing (the "Graphite Finish"
  bullet is generic copy); next retailer Newegg. Apple patrol:
  16 → 15 Apple-direct rows; iPad Air M4 13 $949 and Watch SE 3
  40mm $249 dropped from the feed but still listed at those
  prices on apple.com (feed churn, no delistings); new iMac M6
  24" 10-core Blue $1,499 appeared.
- Result: site 1,534 offers, 144 matched, 128 verified
  rankings (unchanged), 311 models with offers, 353 pages.
  Eval: Meta 1,401 quotes / 300 models with quotes; identified
  82 quotes / 71 models. Tests 56 passed. No catalog
  identifier changes, no DECISIONS.md changes, no models
  added, no Amazon touch, no spending, no registrations, no
  purchases. Kindle pin unchanged (B0CFPL6CFY).

## 131 — 2026-11-18: Buds3 FE Silarius row removed via merge exclusion (DECISIONS 080)

- Trigger: user-approved swap ("按推荐换行").
- Silarius $195.99 matched row removed: Silarius now sells Buds3
  FE only as a 10-pack ($1,499.90); the 11-17 single-unit row is
  stale. Removal via new EXCLUDED_IDENTIFIED in
  price_agent/build_site_snapshot.py (model, merchant, normalized
  identifier) — KNOWN_BAD only filters Meta rows and cannot touch
  the identified stream; dated files never hand-edited.
  Regression test test_excluded_identified_row_removed added.
- Best Buy $125.99 replacement row NOT added: text fetch
  confirms model, price, JSON-LD InStock, but not spec-panel UPC,
  sold-by, or main buy box. Live-browser verification handed to
  the parent agent; if it fails, the deletion stands alone.
- Result: ranking 128 → 127, matched 144 → 143, total offers
  1,534 → 1,533 (verified from the rebuilt snapshot). Tests 57
  passed. No catalog identifier changes, no models added, no
  Amazon touch, no spending, no registrations, no purchases.

## 132 — 2026-11-18: Buds3 FE Best Buy $125.99 row fails live check — marketplace seller (DECISIONS 080 follow-up)
- Live browser, Best Buy SKU 12088602, 2026-11-18 ~14:35 PT:
  price $125.99 (Save $24, comp $149.99), model SM-R420NZKAXAR,
  Black selected. Spec panel prints UPC 198957213090 (12 digits —
  same digits as the catalog's 0198957213090, leading zero only).
  Main buy box has an enabled yellow Add to cart; no "In Stock"
  wording on the page (Pickup Unavailable, shipping free Fri
  Nov 27).
- Decisive fail: the main quote is "Sold & shipped by
  SpaceBound, Inc." (4.37, 150 ratings) — a marketplace seller,
  not Best Buy. Excluded per DECISIONS 021, however cheap. The
  Best Buy $125.99 row is NOT added; the deletion stands alone
  and Buds3 FE stays unranked (ranking 127, matched 143). Do not
  re-probe this SKU as a Best Buy self-operated row.

## 133 — 2026-11-18: Expansion batch 4 added — 50 models (350 → 400), 23 UPC/EAN verified, user-approved (DECISIONS 081)
- Source: data/candidates_batch4_400.md (commit 308b539). User
  approval: "按推荐批 50 款", 2026-11-18, no swaps; Reserve items
  not included.
- Add-time re-verification: 23/23 claimed verified confirmed on
  brand/retailer pages by four parallel checkers (JBL/Sony/
  Samsung/Nintendo/Anker 6/6; Logitech 7/7; Razer/Corsair/HyperX/
  Keychron 4/4; ASUS/Dell/Fitbit/Garmin 6/6). 0 corrections, 0
  downgrades. Thin cases resolved at add time: Enduro 3 UPC gains
  Botach as second source; Inspire 3 UPC gains eWirelessGear.
  G PRO X 2 B&H price fetched $229.99 vs draft $219.99 promo —
  noted, no rows written.
- Membership check: 0 collisions (keys, UPCs, MPNs) — draft check
  script + independent re-check.
- Files: price_agent/catalog.py (+50 EvalProduct entries, batch-4
  block), tests/test_snapshot_eval.py + tests/test_site_snapshot.py
  (counts 350 → 400, verified 150 → 173, pending 200 → 227;
  pending-keys literal +27 batch-4 keys), price_agent/build_site.py
  + price_agent/build_site_snapshot.py (hardcoded 350 → 400).
  Draft's 4 "accessories" filed under existing categories
  (controllers/hubs/docks/power-banks); no new category.
- Result: 400 models, 173 verified / 227 pending, ranking 127,
  matched 143, total offers 1,533 (verified from the rebuilt
  snapshot). All 50 new models present with 0 offers — the daily
  refresh sweeps them next. Tests 57 passed.

## 134 — 2026-11-18: Batch-4 hand rows — all 19 landed, ranking 127 → 146 (DECISIONS 082)
- Source: probe 2026-11-18 ~16:25 PT (13 text-verified rows) +
  live-browser verification 2026-11-18 ~16:28–16:32 PT (6 rows).
  User approval: "按推荐加 19 行", 2026-11-18, including the
  flagged items (Inspire 3 at list $99.95, K8 Max on catalog
  evidence, DeathAdder V3 Pro on clearance $104.99).
- Rows (merchant / live price): PartyBox 720 B&H $899.95; Bar
  1000 MK2 B&H $899.95; G502 HERO B&H $64.99; Astro A50 X Best
  Buy $399.99; G515 Best Buy $159.99 (SKU 6586064); G PRO X 2
  B&H $229.99; G733 B&H $129.99; Zone Vibe 100 Best Buy $99.99
  (SKU 6520149); AeroFit Pro B&H $179.99; ZenScreen MB16ACV B&H
  $189.00; Inspire 3 Best Buy $99.95; tactix 8 Best Buy
  $1,049.99; VG27AQ3A B&H $219.00; Joy-Con 2 Wheel Nintendo
  $24.99; Enduro 3 Garmin $699.99; K8 Max Brown
  MechanicalKeyboards.com $124.99; DeathAdder V3 Pro Best Buy
  $104.99 clearance; Haste 2 Core HP $49.99; A50 Gen 5 Abt
  $299.99.
- Add-time re-verification (2026-11-19 ~03:17 UTC): 19/19
  landed, 0 held. Corrections: PartyBox 720 live $899.95 (not
  probe's $899.99); Enduro 3 list $799.99 (not draft's $899.99).
  G515 / Zone Vibe 100 buy boxes re-confirmed at add time. Caveats
  recorded in row sources: AeroFit Pro price MAP-hidden in today's
  text (probe-verified $179.99); A50 X / Inspire 3 main Add to
  Cart probe-confirmed, not isolable in today's text rendering;
  K8 Max page text now shows "5 in Stock Now" (stronger than
  catalog-only). 8 brief keys did not match catalog keys — real
  keys resolved from catalog.py, nothing guessed.
- Files: data/eval_snapshots_identified_hand_2026-11-07.json (+19
  rows, 72 → 91 models; insertions only, no existing row touched).
  No catalog identifier changes, no models added, no Amazon touch.
- Result: 400 models, 173 verified / 227 pending, ranking 127 →
  146, matched 143 → 162, total offers 1,533 → 1,552 (verified
  from the rebuilt snapshot; all 19 rows present as matched).
  Site 403 pages. Tests 57 passed.

## 135 — 2026-11-19: Daily refresh — Black Friday week, 146 moves, ranking unchanged (146)

- Meta sweep: 400/400 calls OK, 0 failed (7,993 raw listings).
  First full 400-model sweep (batch-4 models quoted for the first
  time). Snapshot `data/eval_snapshots_2026-11-19.json`: 1,639
  offers, 346 models with quotes (prev 1,401 / 300). Diff vs
  2026-11-18: 146 price moves, 400 new quotes (mostly batch-4
  first quotes), 176 disappeared. Eval: 1,639 quotes (Meta) / 81
  (identified), 0 identifier-matched in either stream by design.
  Identified sweep: 81 offers, 71 models, 4 skips (Silarius
  Buds3 FE 10-pack bundle guard; ListenUp WF1000XM6 HTTP 429
  rate-limit — logged, not worked around; 2 known 404s: Heart
  Rate Monitors USA vivoactive-6, Datavision Tab S10 FE+).
  Site rebuilt (403 pages): 1,792 offers, 162 matched, 146
  verified rankings (unchanged), 359 models with offers.
  Tests 57 pass.
- Page-confirmed cuts (Black Friday): ULT Tower Max $1,499.99 →
  $999.99 (Sony direct, live browser; BuyDig/Sweetwater $998;
  Sweetwater page OutOfStock at $998), WH-1000XM4C $299.99 →
  $199.99 (Sony direct, live browser; Target/Crutchfield/B&H/
  Sweetwater also ~$198–199.99, feed-reported), Bose Smart Ultra
  $999 → $699 (Sweetwater, fresh crawl, InStock), WF-1000XM5
  $328 → $248 (Best Buy, fresh crawl, Black Friday Deal, Save
  $80, InStock), SoundLink Max $399 → $279 (B&H, fresh crawl,
  Holiday Savings $120, In Stock), Kindle Paperwhite $199.99 →
  $129.99 (Target, fresh crawl, InStock), ROG Pelta $104.99 →
  $64.99 (Best Buy, fresh crawl, Black Friday Deal, Sold by Best
  Buy), Anker Prime 26K $229.99 → $159.99 (Anker, fresh crawl,
  $70 OFF, InStock), Logitech MX Master 4 $119.99 → $109.99
  (Logitech direct, live browser, $10 off), Dell U2725QE $716.99
  → $849.99 (CDW, live browser, In Stock 96 units — promo ended,
  rise confirmed), ULT Tower 9 $648 → $748 (Abt, live browser,
  plug-in variant; battery variant $798), Forerunner 265 $299.99
  → $449.99 (Fleet Feet, 12-day-old crawl at $449.99 + list price
  — promo ended, rise confirmed).
- Feed corrections, not real moves: NFM Tab A11+ $294.99 is wrong
  (live page $196.99 On Sale, comp $299.99; model SM-X230NZAIXAR
  + UPC 198957270390 match the pinned Wi-Fi variant — carried at
  $196.99); Electronic Express BRAVIA Bar 9 $1,498 is wrong
  (live page $1,398, was $1,499.95, ends Nov 22; UPC 027242929555
  matches — carried at $1,398); CDW Pixel Watch 4 41mm $439.99 is
  the LTE GA06001-US (live browser), catalog pins Wi-Fi
  GA09958-US — the $341.99 → $439.99 "rise" conflates two
  different CDW products; Walmart Xbox Series X $1,039 is
  marketplace seller Hooray Store (live browser); Walmart Switch
  Pro Controller $69.99 is marketplace seller Piranha Performance
  (live browser) — Walmart's own offer is $79.00, carried (MPN
  not shown in page text, second-source check pending); Abt
  Lifestyle Ultra $899 is wrong (fresh crawl $1,099) — the
  Crutchfield/Focus/QVC $899 rows were not page-checked and stay
  feed-reported; 460Estore Tab S10 Lite $402/$504 are the 256GB
  variant (URL pins storage=256gb; raw title null, config check
  blind — builder gap); CDW MX Keys S $129.99/$218.99 is MPN
  920-011558, not pinned Pale Grey 920-011559.
- Not page-confirmed (feed-reported only): WH-1000XM4C $199.99 at
  Target/Crutchfield/B&H/Sweetwater (Sony direct confirmed; the
  Crutchfield crawl is 11 days old at $298); ULT Field 7 $348 at
  BuyDig/Crutchfield/EE (Crutchfield crawl 7 days old at $498;
  three merchants agree at $348); Bose Lifestyle Ultra $899 at
  Crutchfield/Focus/QVC; WH-1000XM4C Best Buy $230.82 (odd cents,
  likely marketplace — unverified); Macy's Pulse Elite $109.99;
  Walmart Space One Pro $113.99. ULT Field 7 Crutchfield carries
  two rows ($348 tracking-URL + $498 plain URL) — duplicate-row
  watch item.
- Builder: +13 KNOWN_BAD (see CHANGELOG 2026-11-19) + 3 CARRIED
  (NFM Tab A11+ $196.99, EE BRAVIA Bar 9 $1,398, Walmart Switch
  Pro Controller $79.00). Galaxy Ring: Samsungpartsusa $99,999
  placeholder excluded; it had poisoned the in-build median
  ($99,999) and dropped the good Heyupnow $399.99 row — builder
  gap: a single absurd outlier can poison the median (no
  trimming/outlier guard on the median anchor). Samsungparts
  $85.68 (charging cradle) and Walmart $214.44 (Size 5) also
  excluded; model now has only Heyupnow $399.99 (list).
- Identified-stream matched moves: Beach Camera Bose drops (QC
  Ultra 2 $449 → $399, SoundLink Max $399 → $339, SoundLink Plus
  $269 → $219, Ultra Open Earbuds 2nd Gen $299 → $289), Keychron
  drops (K2 HE / K8 HE $139.99 → $111.99, Q1 Max $229.99 →
  $203.99, K2 Max $114.99 → $86.24, B39 $54.99 → $46.74, B40
  $49.99 → $42.49, K8 Ultra $119.99 → $107.99), Datavision
  LinkBuds Clip $198 → $159 and WF1000XM6 $298 → $248, Audio46
  WH1000XM6 $379.99 → $349.99. Watch item: Keychron K2 Max shows
  $78.74 in the Meta feed vs $86.24 in the identified Shopify
  stream for the same pinned variant — two Keychron-direct
  sources disagree by $7.50.
- Rotation: MX Master 4 Graphite hunt stays PAUSED (user-nodded
  2026-11-18; 12 retailers exhausted). Sony patrol: Sony-direct
  rows 8 → 11 models (new: BRAVIA Rear 8 $399.99, INZONE KBD-H75
  $249.99, INZONE Mouse-A $109.99, ULT Tower 5 $299.99); ULT
  Tower 9 Sony row dropped from feed (churn); no new Sony model
  outside the catalog spotted — list-only, nothing added.
  MacBook Pro 14 M6 UPC 195951080291 already confirmed three-way
  (B&H/Adorama/Micro Center, 2026-11-07); catalog entry still
  pending user confirmation. DualSense White: no new evidence.
- Watch items: PlayStation Portal ShopMyExchange $74.95
  (login-gated, unverified); Bose Lifestyle Ultra $1,099 Bose row
  (config unresolved, standing); Switch 2 carrying case (sold
  out, restock wait); Bose Smart Ultra / G915 X expired-promo rows
  (unranked); ListenUp WF1000XM6 $328 row persists in the site
  union (429 skip today; identified stream has no expiry);
  Silarius Buds3 FE $195.99 stale row persists the same way.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 136 — 2026-11-19: Two verified hand rows — Smart Ultra $699 + Rear 8 $399.99, ranking 146 → 148 (DECISIONS 083)

- User approved both rows ("两行都加", 2026-11-19 evening); both
  merchant pages live-browser verified 17:23–17:24 PT the same
  evening, minutes before the add — no re-probe needed.
  - Bose Smart Ultra Soundbar (Black): Sweetwater $699.00 (struck
    $999.00, Instant Savings $300, limited-time offer), "In Stock!"
    + green Add to Cart, limited quantity, MPN 882963-1100 in Tech
    Specs, sold by Sweetwater.
  - Sony BRAVIA Theatre Rear 8 (Black): Sony direct $399.99 (Sale
    Price, was $499.99, Save $100), Model: SA-RS8 on page, orange
    ADD TO CART, free delivery est. Nov 23–24, free pickup ready
    Nov 22, 2026, sold by Sony.
- Both rows written with identifier_kind MPN (pages show MPN, not
  UPC) per the H9 precedent; catalog UPCs already verified for both
  models. The Bose $649 feed row stays excluded — confirmed
  open-box interval low.
- Rebuilt snapshot verified from data/site_snapshot.json: 400 models,
  173 verified / 227 pending, ranking 146 → 148, matched 162 → 164,
  total offers 1,792 (unchanged — hand rows upgraded the existing
  same-merchant suspected feed rows), 359 models with offers. Site
  rebuilt (403 pages). Tests 57 passed.

## 137 — 2026-11-20: Batch 5 — 50 models added (400 → 450), user-approved as drafted (DECISIONS 084)

- User approved all 50 ("按推荐批 50 款", 2026-11-20 morning),
  including the new routers category (ASUS RT-BE58U). Keys copied
  verbatim from data/candidates_batch5_450.md; 21 verified / 29
  pending identifiers exactly as drafted. No PENDING upgraded, no
  identifiers invented, no price rows added.
- Add-time re-verification, both weak items KEPT on fresh live
  evidence (fetches 2026-11-20 15:33 UTC):
  - Razer Nommo V2 Pro: Razer US PDP JSON-LD $449.99 InStock —
    draft HOLD lifted on this direct row; Best Buy new row still
    dead, not used. UPC stays pending (lead 840272904794).
  - Dell U3425WE: Dell.com PDP JSON-LD $984.99 InStock — Dell
    direct row confirmed, resolving the Adorama conflict
    (snippets InStock $769 vs page JSON-LD "Discontinued");
    Adorama row not used. UPC stays pending (lead 884116452034).
- Tests: 4 failed on hard-coded 400/173/227 counts after the
  catalog edit; updated the count assertions and the pending-keys
  set (+29) in tests/test_snapshot_eval.py and
  tests/test_site_snapshot.py; 57 passed.
- Rebuilt snapshot verified from data/site_snapshot.json: 450
  models, 194 verified / 256 pending, ranking 148, matched 164,
  total offers 1,792 (all unchanged — new models have no quotes
  yet), 359 models with offers. All 50 new models in the
  snapshot, 0 with offers. Site rebuilt (453 pages); router page
  live. The S2725QC / HP 920 two-row proposal was not approved
  and was not touched.

## 138 — 2026-11-20: Batch 6 — 50 models added (450 → 500), user-approved reworked draft; M4 Air + BT10 UPCs downgraded at add time (DECISIONS 085)

- User approved the reworked draft with the M4 Air UPC downgraded ("按推荐批 50 款（M4 Air 降级，18/50）", 2026-11-20). Keys copied verbatim from data/candidates_batch6_500.md; 17 verified / 33 pending as added (see downgrades below). No PENDING upgraded, no identifiers invented, no price rows added.
- Downgrades:
  - TUF Gaming M4 Air UPC 195553335454: VERIFIED → PENDING (user-approved; SHI + Zoro are both distributors, same shape as the Venu 3S UPC that stays pending).
  - ZenWiFi BT10 UPC 197105429895: VERIFIED with caveat → PENDING (draft's confirm-or-downgrade rule; Best Buy spec panel for SKU 11870821 shows no UPC field; $760.69 BB listing is marketplace Beach Audio Inc).
- Add-time re-verification (fetches 2026-11-20):
  - Huntsman V3 Pro Mini: Micro Center quickView prints UPC 840272909409 cleanly — still a single qualifying source, stays PENDING; MPN still truncated on Micro Center, stays PENDING.
  - HT-A5000 $499.99 HOLDS (SKU 6467455, Sold by Best Buy, InStock); Legion Pro 5 Gen 10 $1,579.99 → $1,774.99; Bar 500 JBL.com back to $399.99 InStock (flip reversed); HW-Q600F $399.99 and Encore Essential 2 $199.95 (SKU 6644260) confirmed live.
  - G435 Best Buy row now reads "no longer available in new condition" — row needs a live-browser re-check; identifiers stay verified. M4 Air Best Buy live listing is marketplace (Newegg Official), SKU 12228723, not Best Buy direct. G16 Dell.com price NOT confirmed (page unfetchable; exact config "Not available" per laptopmedia); no retailer-direct row. X1 Carbon still lenovo.com-only. T16 CDW $1,483.99 holds on the 4-day-old crawl only.
- Tests: 7 failed on hard-coded 450/194/256 counts after the catalog edit; updated the count assertions and the pending-keys set (+33) in tests/test_snapshot_eval.py and tests/test_site_snapshot.py; 57 passed.
- Rebuilt snapshot verified from data/site_snapshot.json: 500 models, 211 verified / 289 pending, ranking 148, matched 164, total offers 1,792 (all unchanged — new models have no quotes yet), 359 models with offers. All 50 new models in the snapshot, 0 with offers. Site rebuilt (503 pages). The daily refresh (~10:52 PT) will be the first full sweep of 500.

## 139 — 2026-11-20: Daily refresh — first full 500-model sweep, Black Friday cuts, ranking unchanged (148)

- Meta sweep: 500/500 calls OK, 0 failed (~9,995 raw listings).
  First full 500-model sweep (batch-5/6 models quoted for the
  first time). Snapshot `data/eval_snapshots_2026-11-20.json`:
  2,194 offers, 442 models with quotes (prev 1,639 / 346). Diff
  vs 2026-11-19: 98 price moves, 681 new quotes (mostly
  batch-5/6 first quotes), 180 disappeared. Eval: 2,194 quotes
  (Meta) / 82 (identified), 0 identifier-matched in either
  stream by design. Identified sweep: 82 offers, 71 models, 3
  skips (Silarius Buds3 FE 10-pack bundle guard; 2 known 404s:
  Heart Rate Monitors USA vivoactive-6, Datavision Tab S10
  FE+). ListenUp WF1000XM6 recovered from yesterday's 429 and
  collected $248. Site rebuilt (503 pages): 2,345 offers, 164
  matched, 148 verified rankings (unchanged), 455 models with
  offers. Tests 57 pass.
- Page-confirmed cuts (Black Friday): ULT Tower Max $1,499.99 →
  $998 (NFM, fresh crawl, Save $501.99, InStock; Sony direct
  $999.99 confirmed yesterday), JBL Bar 1000 MK2 $1,199.95 →
  $899.95 (Best Buy, fresh crawl, Black Friday Deal, Save $300,
  Sold by Best Buy, InStock), Bose Smart Ultra $999 → $749
  (Crutchfield, live browser, was $999, Save $250, In stock, Add
  to cart; Sweetwater $699 unchanged), ULT Tower 7 $649.99 →
  $448 (NFM, fresh crawl, InStock), ULT Tower 5 $449.99 → $298
  (NFM, fresh crawl, InStock), Forerunner 265 $449.99 → $299.99
  (Fleet Feet, live browser, sale $299.99 vs list $449.99, In
  stock — the promo is back after yesterday's list-price
  return), Kraken V4 Pro $399.99 → $299.99 (Razer direct, live
  browser, 25% off, in stock at 9 RazerStores), Kindle
  Colorsoft $289.99 → $169.99 (Target, fresh crawl, InStock),
  Kindle Paperwhite $199.99 → $129.99 (Staples, fresh crawl,
  InStock), G502 X $99.99 → $39.99 (Lenovo + P.C. Richard, both
  fresh crawls, MPN 910-006136 at P.C. Richard, InStock), G502 X
  LIGHTSPEED $159.99 → $99.99 (Best Buy, fresh crawl, Sold by
  Best Buy, Save $60, InStock), G502 X PLUS $179.99 → $119.99
  (Lenovo, fresh crawl, InStock), G915 X $259.99 → $159.99
  (Lenovo, fresh crawl, brown tactile = pinned variant, InStock
  — new Lenovo row, still suspected-table only, model stays
  unranked), Huntsman V3 Pro $249.99 → $189.99 (Best Buy, fresh
  crawl, Sold by Best Buy, Save $60, InStock), Anker Prime 20K
  $179.99 → $119.99 (Anker direct, fresh crawl, $60 OFF,
  InStock), Quest 3S $349.99 → $296.99 (Meta Store Official,
  identified Shopify stream; Meta feed agrees at 6 merchants
  ~$297).
- Feed corrections, not real moves: Tactix 8 $1,349.99 →
  $1,049.99 is a variant correction — Uncharted's variant table
  shows 47mm AMOLED $1,049.99 (pinned), 51mm Solar $1,149.99,
  51mm Solar AB Elite $1,349.99; yesterday's row was the AB
  Elite price (guard added to KNOWN_BAD). ULT Wear Best Buy $148
  → $248 is not a rise — the $248 row is the WHULT900NB-CA1W
  bundle (with wireless audio adapter) sold & shipped by Focus
  Camera (marketplace), not Best Buy's own standalone; excluded
  via KNOWN_BAD. Nordstrom $148 is the standalone price
  (feed-reported). Focus Camera's own standalone WHULT900NB
  listing is $248 (fresh crawl) — a legitimate direct row, it
  stays. WF-1000XM6 Best Buy $328 → $249.99 is not a drop — the
  $249.99 row is the WF1000XM6B-IC bundle (with 3-in-1 portable
  accessory) sold & shipped by Focus Camera; excluded via
  KNOWN_BAD. Standalone XM6 is $248 at Datavision / ListenUp
  (identified stream). HyperX Pulsefire Haste 2 Wireless $89.99
  → $37.99 conflates colors — $37.99 is White (HyperX variant
  table), Black is $59.99; $37.99 excluded and Black carried at
  $59.99 (fresh crawl, InStock). The $149.99 HyperX row is the
  Haste 2 S, a different model — excluded.
- Not page-confirmed (feed-reported only): Forerunner 965 Fleet
  Feet $599.99 → $449.99 — the Fleet Feet page returned 403
  Forbidden in the live browser; stopped, not worked around.
  ULT Tower 7 Macy's $648 → $448, ULT Tower 5 Sweetwater $348 →
  $188, ULT Field 7 $498 → $348 at BuyDig/Crutchfield/EE,
  Boombox 4 Crutchfield $549.95 → $399.95, Watch8 Classic
  BrandsMart $499.99 → $349.99, G502 X PLUS NFM $146.99 →
  $117.99. Small rises feed-reported: Instinct 3 Uncharted
  $249.99 → $299.99 (+$50), WH-CH520 Pens +$11.54, HyperX Cloud
  III +$11.51, Magic Trackpad MelroseMac $129 → $149 (+$20).
  ULT Field 7 Crutchfield still carries two rows ($348
  tracking-URL + $498) — duplicate-row watch item, standing.
- Builder: +5 KNOWN_BAD (Best Buy ULT Wear $248 + XM6 $249.99
  Focus Camera bundles; HyperX Haste 2 Wireless $37.99 White +
  $149.99 Haste 2 S; Uncharted Tactix 8 $1,349.99 AB Elite guard)
  + 1 CARRIED (HyperX Haste 2 Wireless Black $59.99, re-check
  next refresh). Best Buy keeps surfacing Focus Camera
  marketplace bundles as its own rows — the feed does not
  distinguish the seller, so KNOWN_BAD stays the backstop for
  this pattern.
- Identified-stream matched moves: iMac M6 24" Expercom $1,499
  → $1,429 (-$70), Quest 3S Meta Store Official $349.99 →
  $296.99 (-$53), Buds4 Pro Datavision $249.99 → $199.00
  (-$50.99), iPad mini A20 Expercom $699 → $669 (-$30), Cloud
  III S Wireless HyperX $129.90 → $109.99 (-$19.91). New:
  ListenUp WF1000XM6 $248. Watch item: Keychron K2 Max shows
  $78.74 in the Meta feed vs $86.24 in the identified Shopify
  stream for the same pinned variant — still disagreeing.
- Rotation: MX Master 4 Graphite hunt stays PAUSED (user-nodded
  2026-11-18). Nintendo patrol: Nintendo-direct rows 14 → 13
  models — Switch 2 Camera $54.99 Nintendo row dropped from the
  feed (churn; Target/BJ's/NFM/HSN still $54.99); Joy-Con 2 pair
  title refined, price unchanged $99.99; everything else
  unchanged (Switch 2 $499.99, OLED $399.99, Lite $229.99, Pro
  Controller $89.99). No new Nintendo model outside the catalog
  — list-only, nothing added. MacBook Pro 14 M6 UPC 195951080291
  already confirmed three-way (2026-11-07); catalog entry still
  pending user confirmation. DualSense White: no new evidence.
- Watch items: PlayStation Portal ShopMyExchange $74.95
  (login-gated, unverified); Bose Lifestyle Ultra $1,099 Bose row
  (config unresolved, standing); Switch 2 carrying case (sold
  out, restock wait); G915 X Lenovo $159.99 page-confirmed but
  suspected-table only (no identifier in feed) — still unranked;
  Dell S2725QC Best Buy $249.99 hand row still awaiting user nod
  (no Best Buy row in the feed; Dell direct $349.99); HP 920 HP
  direct $68.99 unchanged (Walmart $64.99); Silarius Buds3 FE
  $195.99 stale row persists in the site union (identified
  stream has no expiry).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 140 — 2026-11-21: Four verified hand rows — S2725QC $249.99 + HP 920 $64.99 + G915 X Lenovo $159.99 + Music Frame $399.99, ranking 148 → 151 (DECISIONS 086)

- User approved all four rows ("四行都加", 2026-11-21 10:08 PT);
  merchant pages live-browser verified ~10:13–10:15 PT the same
  morning, minutes before the add.
  - Dell S2725QC: Best Buy $249.99 (Black Friday Deal, Save $120,
    Comp $369.99), Sold by Best Buy, Add to cart, same-day pickup
    / next-day delivery, Model S2725QC / SKU 6619486.
  - HP 920: HP direct $64.99 (MSRP $114.99), ADD TO CART, est.
    delivery Nov 26–Dec 1, free shipping, Product # 6H1A4AA#ABA.
  - Logitech G915 X: Lenovo $159.99 (38% off, Est Value $259.99,
    eCoupon LOGIDEAL shown alongside price), Add To Cart, free
    delivery by Nov 27; title matches the catalogue variant
    exactly; Lenovo prints no MPN/UPC (known limitation).
  - Samsung Music Frame: Samsung direct $399.99 (HW-LS60D/ZA),
    delivery to ZIP 92618 free by Nov 24, Add to Cart enabled;
    in-store pickup not available; default ZIP 10001
    "unavailable" was a ZIP artifact — held until the 92618
    re-check confirmed delivery.
- All four rows written with identifier_kind UPC (catalog UPCs
  already verified for all four models). The G915 X Lenovo row
  superseded the existing same-merchant same-price Meta suspected
  row; the other three moved their models from unranked to ranked.
- Rebuilt snapshot verified from data/site_snapshot.json: 500
  models, 211 verified / 289 pending, ranking 148 → 151, matched
  164 → 168, total offers 2,345 → 2,348 (+3), 455 models with
  offers. Site rebuilt (503 pages). Tests 57 passed.
- Music Frame $299.99 bad feed row still shows in the suspected
  table on the rendered model page (verified ranking correctly
  shows $399.99); the KNOWN_BAD exclusion takes effect at the
  next daily refresh.

## 141 — 2026-11-21: Daily refresh — 65 moves, 5 page-confirmed cuts, ranking unchanged (151)

- Meta sweep: 500/500 calls OK, 0 failed (~9,995 raw listings).
  Snapshot `data/eval_snapshots_2026-11-21.json`: 2,224 offers,
  436 models with quotes (prev 2,194 / 442). Corrected diff vs
  2026-11-20 (after KNOWN_BAD rebuild; raw diff was 72 moves):
  65 price moves, 291 new quotes, 265 disappeared. Eval: 2,224
  quotes (Meta) / 82 (identified). Identified sweep: 82 offers,
  71 models, 3 skips (same as yesterday: Silarius Buds3 FE
  10-pack bundle guard; Heart Rate Monitors USA vivoactive-6
  404; Datavision Tab S10 FE+ 404). Site rebuilt (503 pages):
  2,381 offers, 168 matched, 151 verified rankings (unchanged),
  450 models with offers. Tests 57 pass.
- Page-confirmed cuts: Bose Smart Ultra $999 → $629 (P.C.
  Richard, fresh crawl, JSON-LD InStock), JBL PartyBox Club 120
  $449 → $279.95 (Best Buy, fresh crawl, sold & shipped by JBL
  Store, Save $170, comp $449.95, InStock), Logitech G915 X TKL
  $209.99 → $139.99 (Staples, fresh crawl, LimitedAvailability).
  Page-confirmed rises (promos ended): ULT Tower 7 $448 → $548
  (Macy's, fresh crawl, InStock), Pixel Buds Pro 2 $99 → $169
  (Best Buy, fresh crawl, Sold by Best Buy, Save $60, comp
  $229, InStock).
- Feed corrections, not real moves: AW2725Q Dell $499.99 →
  $899.99 (the $499.99 row was the AW2725QF, wrong model);
  Mac Studio B&H $2,299 → $4,299 and Mac mini B&H $779 →
  $2,099 (the pinned-config rows dropped from the feed; the
  remaining rows are higher configs — both KNOWN_BAD; other
  merchants still $2,498-$2,499 / $779-$899); Bar 1000 MK2 Best
  Buy $899.95 → $1,199.95 (Best Buy's own row dropped; the
  remaining $1,199.95 is sold by marketplace Acoustic Sound
  Design — KNOWN_BAD); Lifestyle Ultra Best Buy $1,798 →
  $2,496 (sold by marketplace Adorama, comp $2,696 — KNOWN_BAD;
  standalone $899 elsewhere); Tab A11+ Best Buy $265.64 →
  $308.87 (sold by marketplace antonline — KNOWN_BAD); Tactix 8
  Uncharted $1,049.99 → $1,149.99 (51mm Solar variant, not the
  pinned 47mm AMOLED — KNOWN_BAD); Virtuoso Max Corsair
  $299.99 → $189.99 (the $299.99 was a checkout-URL row; the
  direct page and Best Buy are $189.99; the $169.99 Xbox
  version is a different SKU — KNOWN_BAD); Haste 2 Wireless
  HyperX $59.99 → $89.99 (yesterday's $59.99 carry was the
  WIRED price — carry removed, wired row KNOWN_BAD; the
  wireless model is $89.99 at HyperX/HP/Best Buy); Haste 2
  wired $37.99 → $59.99 (White sale ended; Black $59.99 per
  HyperX variant table, InStock); WH-CH720N Focus Camera $88 →
  $178 (the $88 was wrong; the identified stream has $178 with
  UPC at Beach Camera).
- Not page-confirmed (feed-reported only): Forerunner 570 Fleet
  Feet $449.99 → $549.99 (list price return), SoundLink Max
  Bose $329 → $399 (Bose page crawl shows no price), Venu 3S
  Fleet Feet $449.99 → $299.99 (only a stale Nov 18 crawl
  shows $299.99; variant color unconfirmed), Bravia Bar 9
  Audioadvice $1,498 → $1,398 (matches the carried Electronic
  Express $1,398), plus niche-merchant moves (ThinkPad T16
  Techtoschool -$246, Descent Mk3 +$200, Venu 3 Vitaloutdoors
  -$90, Oakley HSTN -$89.80, Fenix 8 +$88). G16 Nemixram
  $149.99 → $289.99 and Xbox Series S Macy's $588.99 → $632.99
  are both implausible (feed noise). Switch OLED Best Buy
  $399.99 → $394.13 (sale price in the feed).
- Identified-stream matched moves: Mac Studio Expercom $2,374
  → $2,299 (-$75), WF-1000XM6 Moon Audio $298 → $248 (-$50,
  agrees with the Meta feed at Moon Audio/Walt's), Tab S10 FE
  Datavision $419 → $429 (+$10). Watch item: Keychron K2 Max
  still disagrees — Meta $78.74 vs identified $86.24 for the
  same pinned variant.
- Builder: +13 KNOWN_BAD (B&H Mac Studio $4,299 + Mac mini
  $2,099 higher configs; B&H 140W $48.99 Rocstor + Staples
  $97.39 Plugable wrong brands; B&H ZenWiFi BT8 $699.99 3-pack;
  Uncharted Tactix 8 $1,149.99 51mm Solar; Corsair Virtuoso
  Max $169.99 Xbox version; Best Buy Bar 1000 MK2 $1,199.95 +
  Lifestyle Ultra $2,496 + Tab A11+ $308.87 marketplace rows;
  Cgdj Hi MacBook Neo $42.99 spoof; Macy's QC Ultra Earbuds
  $240.33 Plum; HyperX Haste 2 Wireless $59.99 wired-page row)
  and −1 CARRIED (HyperX Haste 2 Wireless Black $59.99 — that
  price belongs to the wired model). The Music Frame $299.99
  bad row cleared as expected. HP 920's feed row now $64.99 at
  HP direct, agreeing with yesterday's hand-added row.
- Rotation: Logitech patrol — MX Master 4 Graphite $109.99
  InStock at logitech.com (special pricing, was $119.99,
  unchanged), MX Vertical $99.99 sale InStock (unchanged), G
  Pro X Superlight 2 $159.99 at Logitech (feed, unchanged),
  Lift $59.99 at Logitech (unchanged). MX Master 4 retailer
  hunt stays PAUSED (user-nodded 2026-11-18). M6 UPC
  195951080291 already three-way confirmed (2026-11-07);
  catalog entry still pending user confirmation. DualSense
  White: no new evidence.
- Watch items: ULT Field 7 Crutchfield still carries two rows
  ($348 tracking-URL + $498) — duplicate-row watch item,
  standing; PlayStation Portal ShopMyExchange $74.95
  (login-gated, unverified); Bose Lifestyle Ultra $1,099 Bose
  row (config unresolved, standing); Switch 2 carrying case
  (sold out, restock wait); MacBook Neo now has zero offers
  (its only feed row was the $42.99 spoof); ZenWiFi BT8
  ASUS-direct rows span $329.99-$849.99 (pack-size conflation,
  standing); Silarius Buds3 FE $195.99 stale row persists in
  the site union (identified stream has no expiry).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 142 — 2026-11-21: Batch 7 — 50 models added (500 → 550), user-approved; add-time re-verification: 2 UPCs down, 2 up; no hand rows (DECISIONS 087)

- Trigger: user approved the batch-7 draft as-is ("按草稿批 50 款入目录", 2026-11-21 14:02 PT, via option widget). Draft: data/candidates_batch7_550.md (commit 7398d32) — 50 models (deal-site gap-check 38 + batch-6 queue top 11 + 1 substitute), 3 new categories (tvs, phones, action-cameras).
- Add-time re-verification first (skill hard rule): 7 parallel tracks, real-page text fetches 2026-11-21 14:04–14:20 PT, every VERIFIED MPN (39) and UPC/EAN (18) re-checked on brand/retailer pages. Outcome:
  - Downgraded 2: OpenRun Air 2 UPC 810202689213 (Best Buy spec panel SKU 6680820 does not print it — non-US retailers only) and XG27UCG UPC 197105564633 (CompSource + Adorama agree, but the ASUS brochure leg was not live re-opened; strict leg-counting). Both VERIFIED-caveat → PENDING.
  - Upgraded 2: M70F UPC 198957027796 (DataVision second leg beside B&H) and IdeaPad 5 UPC 198154657529 (SHI distributor second leg beside B&H). Both PENDING-lead → VERIFIED. M70F MPN caveat also eliminated — Best Buy page body now prints "Model: LS32FM703UNXZA" (SKU 6632212).
  - Net: UPC/EAN verified 18/50 as drafted → 18/50 as added; MPN verified 39/50 unchanged.
- Price corrections (6, live vs draft, recorded in catalog notes): Era 100 B&H $219.00 → $179.00; AirTag 4-pack Walmart $69.99 → $79.99 (crawl price; live page bot-walled); Galaxy Watch7 Green $249.99 → $149.99; Yoga Slim 7x $649.99 → $1,299.99 (deal ended); Anker Space 2 Pro Best Buy $199.99 → $169.99; GoPro LIT Hero B&H $269.99 → $199.00. Yeti GX B&H also dropped to $89.99 (was $169.99).
- Held rows (8, no row written): OpenFit 2 SE, TCL Q6CH, DJI Action 4 Essential, Insta360 Ace Pro 2 (all out of stock / warehouse-only); ThinkPad T14 Gen 6 (CDW unopenable + conflicting crawls); Arc Ultra Costco $849.99 (OOS + bundle-code mismatch); XG27UCG Best Buy (marketplace Adorama — ASUS eShop $449.00 direct is the alternate); Sennheiser MTW4 SKU 10904810 $249.95 (marketplace — alternate SKU 6575080 $299.99 needs a live Add to Cart check).
- Caveats kept, not cleared: S84H MPN, HW-B650F MPN, OmniBook 3 MPN, Osmo 360 MPN+UPC (.02 vs .01), Marshall EAN (see DECISIONS 087). Zenbook A14 price conflict flagged ($1,199.99 latest crawl vs $1,599.99 3 days ago; fresh open hit 429) — re-verify before writing the row. Osmo 360 B&H $404.77 snippet not trusted (page slug says adventure_combo) — Abt/DroneNerds $417.99 stands.
- Three flags as approved: OpenFit 2 SE in as pending with no row; Echo Show 8 ($129.99 — draft $99.99 was wrong) + Echo Hub ($74.99) in as approved; TCL Q6CH in as pending with no row.
- Done: 50 EvalProduct entries appended to price_agent/catalog.py (keys verbatim from data/rework7/candidates_batch7_50.tsv); snapshot + site rebuilt; pytest 57 passed (7 count assertions updated; pending-keys set +32).
- Result (re-pulled from the rebuilt data/site_snapshot.json, not from the draft): 550 models, 229 verified / 321 pending, 2,381 total offers, 168 matched, 151 ranked, 450 models with offers. Ranking/matched/total unchanged — no hand rows were written this round (live-browser Add to Cart verification is a separate step); the 50 new models have no quotes until the 2026-11-22 10:52 PT daily refresh sweeps them. Site 553 pages.
- Open items carried forward: hand-row candidates for the 45 text-verified models (browser task: live Add to Cart + stock check, esp. Sennheiser MTW4 SKU 6575080 $299.99, XG27UCG ASUS eShop $449.00, Zenbook A14 $1,199.99 re-check); PS5 Pro UPC decision still awaiting user nod; Kindle Paperwhite note decision still open; Vivosmart 5 UPC conflict still single-source.

## 143 — 2026-11-21: Batch 7 hand rows — 18 live-verified rows, ranking 151 → 169 (DECISIONS 088)

- Live-browser gate (main agent, 2026-11-21 14:14–14:22 PT, read-only): 18 rows checked, 17 PASS + 1 price unconfirmed (OpenRun Gray $64.95 code price — code SDopenrun absent from the page; live price $77.95 written instead). All 18 models re-checked against price_agent/catalog.py before writing: status=verified for all 18 (M70F + IdeaPad 5 UPCs were upgraded at batch-7 add time, DECISIONS 087). Keys verbatim from data/rework7/candidates_batch7_50.tsv; identifiers verbatim from catalog.py.
- Rows written to data/eval_snapshots_identified_hand_2026-11-07.json (96 → 114 model entries, 288 insertions, 0 deletions, indent=2 + unicode preserved): OpenDots Air Best Buy $89.99; OpenRun Gray Shokz $77.95 (corrected from $64.95); Era 100 B&H $179.00 (corrected from $219.00); Arc Ultra Best Buy $849.00; Monitor III ANC Cream Best Buy $199.99; Stealth Pro II Xbox Best Buy $249.99; MTW4 Best Buy $299.99 (SKU 6575080; marketplace SKU 10904810 $249.95 held); AirTag 4-pack B&H $95.99; Music Studio 5 Best Buy $299.99; LIT Hero B&H $199.00 (corrected from $269.99); Pocket 3 Creator Combo B&H $466.00; Legion 5a B&H $1,249.99; Osmo 360 Standard Abt $417.99; MAG 321UP B&H $569.99; Yeti GX Best Buy $89.99; ThinkPad E16 Gen 3 B&H $1,217.50; Smart Monitor M70F B&H $299.99; IdeaPad 5 2-in-1 14 B&H $699.00. B&H Sabbath notice noted in all 11 B&H rows (Add to Cart clickable, checkout resumes after 14:50 PT Saturday).
- Result (re-pulled from the rebuilt data/site_snapshot.json): 550 models, 229 verified / 321 pending, ranking 151 → 169, matched 168 → 186, total offers 2,381 → 2,399, models with offers 450 → 468. All 18 rows confirmed matched in the snapshot. Site rebuilt (553 pages). Tests 57 passed.
- Open items carried forward: the other 27 pending batch-7 models get first feed quotes at the 2026-11-22 10:52 PT daily refresh; PS5 Pro UPC decision still awaiting user nod; Kindle Paperwhite note decision still open; Vivosmart 5 UPC conflict still single-source.

## 144 — 2026-11-21: Batch 8 — 50 models added (550 → 600), user-approved; add-time re-verification: 2 MPNs down, 1 UPC lead falsified, 2 UPCs up; new drones category; no hand rows (DECISIONS 089)

- Trigger: user approved the batch-8 draft as-is ("按草稿批 50 款入目录", 2026-11-21 16:21 PT, via option widget). Draft: data/candidates_batch8_600.md (commit 8a10051) — 50 models (deal-site gap-check 35 + queue top 15), 1 new category (drones: Mini 5 Pro, Neo 2), Forza Horizon 6 Limited Edition included per approval.
- Add-time re-verification first (skill hard rule): 7 parallel tracks, real-page text fetches 2026-11-21 16:24–16:35 PT, every VERIFIED MPN (44) and UPC (24) re-checked on brand/retailer pages. Outcome:
  - Downgraded 2 MPNs: Keris II Ace White BMUA10 (ASUS eShop US white page lists BMAA10) and TUF M3 Gen II BMAA00 (eShop US in-stock page lists BMAA03) — both VERIFIED → PENDING-conflict. Do not choose either side.
  - Falsified 1 UPC lead: M3 Gen II 195553909112 binds to non-US MPN BMUA00 — lead void.
  - Upgraded 2 UPCs: Z Flip8 0198957311260 (databitinc + ProvarTech distributor) and WHOOP 810114363317 (Amazon product page + manuals.plus + eBay GTIN; conflicting lead 810114363270 zero support).
  - Upgrades declined on consistency (same bar as the draft's C1/C2 downgrade): iPhone Air 195950621303 (PayMore used-chain scan + eBay seller table) and OnePlus 15 6921815630302 (Swiftronics + eBay.ie + ImportItAll) — reseller/marketplace-grade legs only; leads recorded. Watch Ultra 3 / iPhone 17 Pro Max UPCs stay pending — Best Buy text fetch never renders a UPC field; live-browser spec-page check needed.
  - Net: UPC verified 24/50 as drafted → 26/50 as added; MPN verified 44/50 → 42/50.
- Price corrections (5, live vs draft, recorded in catalog notes): X6 B&H $699.99 → $629.99; Echo Time Best Buy $199.99 → $99.99 (intraday $149.99 → $99.99); Nothing Headphone (1) Pro Nothing $399 list → Best Buy US $319.00; Alienware 16 Aurora AntOnline $2,149.99 → B&H $1,549.00 (top-tier, $600.99 cheaper; AntOnline row superseded); M3 Gen II eShop $24.99 now InStock (draft said OOS).
- Held rows (2): Onyx Studio 9 Newegg $219.50 (marketplace Global Mobiles Inc + Used - Like New — no valid self-operated in-stock row; HK US $299.95 OOS); OnePlus 15 $799.00 (oneplus.com US store closed per 2026-07-16 announcement — no store, no EXTRA100 code; no writable alternative row). Stock notes: HERO13 B&H $349.99 still Temporarily OOS (ETA Dec 07, 2026); QD7 Costco stock mixed (one fetch InStock, one OutOfStock).
- Tier decisions: Book5 360 Connection/Quill accepted (US direct online retailers, two rows agree ~$1,700); G73SH write $699.99 + $100 Shop Card note, NOT $599.99 net; Venu X1 size per Garmin official (46mm case; 51mm is screen diagonal).
- Done: 50 EvalProduct entries appended to price_agent/catalog.py (keys verbatim from data/rework8/candidates_batch8_50.tsv, generator data/rework8/add_batch8.py); snapshot + site rebuilt; pytest 57 passed (count assertions updated; pending-keys set +24).
- Result (re-pulled from the rebuilt data/site_snapshot.json, not from the draft): 600 models, 255 verified / 345 pending, 2,399 total offers, 186 matched, 169 ranked, 468 models with offers. Ranking/matched/total unchanged — no hand rows were written this round (live-browser Add to Cart verification is a separate step); the 50 new models have no quotes until the 2026-11-22 10:52 PT daily refresh sweeps them. Site 603 pages.
- Open items carried forward: hand-row candidates for the text-verified models (browser task: live Add to Cart + stock check, esp. Watch Ultra 3 / iPhone 17 Pro Max Best Buy spec-page UPC check, SB580 Walmart Add to Cart, QD7 Costco stock, C7 Google Store $749 re-check); PS5 Pro UPC decision still awaiting user nod; Kindle Paperwhite note decision still open; Vivosmart 5 UPC conflict still single-source.

## 145 — 2026-11-21: Batch 8 hand rows — 23 live-verified rows, ranking 169 → 192; Watch Ultra 3 + iPhone 17 Pro Max UPCs verified (DECISIONS 090)

- Live-browser gate (main agent, 2026-11-21 16:37–16:49 PT, read-only): 24 rows checked, 23 PASS + 1 HOLD (G73SH Costco — silent robot wall, unverifiable). All 23 models re-checked against price_agent/catalog.py before writing: status=verified for all 23, UPC + MPN copied verbatim. Keys verbatim from data/rework8/candidates_batch8_50.tsv.
- Rows written to data/eval_snapshots_identified_hand_2026-11-07.json (114 → 137 model entries, 368 insertions, 0 deletions, indent=2 + unicode preserved, collected_at 2026-11-22T00:56:53Z): OpenDots 2 B&H $139.95; Solo 4 Best Buy $99.99; SoundSticks 5 B&H $279.95; Venu X1 Best Buy $499.99; WHOOP 5.0 Peak Best Buy $199.00; Z Flip8 Best Buy $999.99; S90H 65 Best Buy $1,399.99; C6 65 Best Buy $1,399.99; Q990H Best Buy $1,497.99; SB580 Walmart $199.00; M70F 43" Samsung US $499.99; Legion Pro 7 Adorama $4,949.00; Alienware 16 Aurora B&H $1,549.00 (corrected from AntOnline $2,149.99); Action 5 Pro B&H $319.00; Pocket 3 B&H $373.00; Mini 5 Pro RC-N3 B&H $759.00; Neo 2 drone-only B&H $259.00; X5 B&H $439.99; X6 B&H $629.99 (corrected from $699.99); GO 3S B&H $299.99; BT8 3-pack B&H $699.99; BT10 1-pack B&H $346.00; Forza controller Walmart $49.00.
- UPC upgrades in price_agent/catalog.py (identifiers only, no price rows): Watch Ultra 3 UPC 195950484311 and iPhone 17 Pro Max UPC 195950638004, both PENDING-lead → VERIFIED — live browser printed both codes on the Best Buy spec page ("See all specifications" > Other), the second leg DECISIONS 089 required; MPNs MF0J4LW/A and MFXH4LL/A already confirmed in notes. Their price rows were NOT written (not live-verified this round; separate re-probe running).
- Not written (3): G73SH Costco $699.99 + $100 Shop Card (robot wall — neither confirmed nor falsified, re-probe queue); Pixel 10 Pro Google Store $749 signal falsified (live $999), model stays pending; HERO13 B&H $349.99 Temporarily OOS (ETA Dec 07, 2026), no buy box to verify.
- URLs: 18/23 recovered verbatim from search; 5 left blank (merger-tolerated, noted in each row's source): SoundSticks 5 B&H, Neo 2 B&H, BT8 3-pack B&H, Legion Pro 7 Adorama, Forza Walmart. SB580 URL is the verbatim goto.walmart.com redirect link resolving to walmart.com/ip/seort/8046752632.
- Result (re-pulled from the rebuilt data/site_snapshot.json): 600 models, 257 verified / 343 pending, ranking 169 → 192, matched 186 → 209, total offers 2,399 → 2,422, models with offers 468 → 491. All 23 rows confirmed matched in the snapshot. Site rebuilt (603 pages). Tests 57 passed (count assertions updated 255 → 257, 345 → 343; pending-keys set −2).
- Open items carried forward: G73SH Costco re-probe (robot wall); Watch Ultra 3 / iPhone 17 Pro Max price-row re-probe (UPCs now verified, rows land after the buy-box check passes); HERO13 re-probe after Dec 07 restock; backfill the 5 blank product URLs on a later re-probe; the other 27 pending batch-8 models get first feed quotes at the 2026-11-22 10:52 PT daily refresh; PS5 Pro UPC decision still awaiting user nod; Kindle Paperwhite note decision still open; Vivosmart 5 UPC conflict still single-source.

## 147 — 2026-11-21: Batch 8 URL backfill — 4 of 5 blank merchant URLs recovered (no ranking/price change)

- Background backfill (2026-11-21 evening PT, live merchant pages re-opened; price + stock + identifier re-verified against the snapshot row): SoundSticks 5 B&H $279.95 (UPC 050036422468); Neo 2 drone-only B&H $259.00 (UPC 190021157224, drone-only page 1940932-REG — not the Fly More page 1940933); BT8 3-pack B&H $699.99 (UPC 197105532090); Legion Pro 7 Adorama $4,949.00 (config/MPN 83RU0006US match; UPC 199271660232 from the earlier live verification, not shown in the fetched page text). Written to data/eval_snapshots_identified_hand_2026-11-07.json (8 insertions / 8 deletions — url + source fields only, no price/stock change).
- Still blank (1): Forza Horizon 6 controller Walmart $49.00 (UPC 196388601059) — Walmart PerimeterX press-and-hold repeatedly rejected the browser; no URL guessed or substituted. Needs the user to open the Walmart page in their own browser and paste the link.
- Result (re-pulled from the rebuilt data/site_snapshot.json): 600 models, 257 verified / 343 pending, ranking 194, matched 211, total offers 2,424, models with offers 493 — all unchanged. Site rebuilt (603 pages); the 4 product pages now carry a working Source link. Tests 57 passed.
- Open items carried forward: Forza Walmart URL (user-supplied link); G73SH Costco re-probe (Costco search wall); QD7 UPC needs a second source; HERO13 re-probe after Dec 07 restock; the other 27 pending batch-8 models get first feed quotes at the 2026-11-22 10:52 PT daily refresh; PS5 Pro UPC decision still awaiting user nod; Kindle Paperwhite note decision still open; Vivosmart 5 UPC conflict still single-source.

## 146 — 2026-11-21: Batch 8 hand rows (supplement) — Watch Ultra 3 + iPhone 17 Pro Max rows, ranking 192 → 194 (DECISIONS 091)

- Live-browser re-probe gate (main agent, 2026-11-21 16:50–17:01 PT, read-only): Watch Ultra 3 Best Buy $549.00 PASS + iPhone 17 Pro Max Best Buy $1,099.99 PASS (both Add to Cart clickable, Sold by Best Buy, in stock). G73SH Costco still unverifiable on a fresh browser; QD7 Costco stock confirmed in stock (delivery Nov 25+, warehouse pickup next day).
- Rows written to data/eval_snapshots_identified_hand_2026-11-07.json (137 → 139 model entries, 32 insertions, 0 deletions, indent=2 + unicode preserved, collected_at 2026-11-22T01:01:49Z): Watch Ultra 3 Best Buy $549.00; iPhone 17 Pro Max Best Buy $1,099.99. Both models checked verified in price_agent/catalog.py first; UPCs match catalog (195950484311 / 195950638004).
- Not written (2): G73SH Costco $699.99 + $100 Shop Card (Costco search data silently withheld — neither confirmed nor falsified, stays held); QD7 Costco $269.99 (stock confirmed in stock, model still pending — no row).
- Result (re-pulled from the rebuilt data/site_snapshot.json): 600 models, 257 verified / 343 pending, ranking 192 → 194, matched 209 → 211, total offers 2,422 → 2,424, models with offers 491 → 493. Both rows confirmed matched in the snapshot. Site rebuilt (603 pages). Tests 57 passed.
- Open items carried forward: G73SH Costco re-probe (Costco search wall); QD7 UPC needs a second source before any row can be written; HERO13 re-probe after Dec 07 restock; backfill the 5 blank product URLs on a later re-probe; the other 27 pending batch-8 models get first feed quotes at the 2026-11-22 10:52 PT daily refresh; PS5 Pro UPC decision still awaiting user nod; Kindle Paperwhite note decision still open; Vivosmart 5 UPC conflict still single-source.

## 149 — 2026-11-22: Catalog hygiene — explicit status="pending" on 47 entries (no count change)

- catalog.py had 47 EvalProduct entries with no status= field (e.g. DualSense White), relying on the dataclass default; the snapshot builder counted them as pending, so 257 verified / 343 pending was already correct. All 47 have empty identifiers — no verified model was miscounted.
- Fix (user-nodded 2026-11-22): added status="pending" to all 47 lines (47 insertions, 0 deletions, no identifier/price/note changes). DualSense White needed a separate one-line edit (its kwargs share the opening line).
- Result (re-pulled from the rebuilt data/site_snapshot.json): 600 models, 257 verified / 343 pending, ranking 194, matched 211, total offers 2,737, models with offers 534 — all unchanged vs the 2026-11-22 morning refresh. Site rebuilt (603 pages). Tests 57 passed.

## 148 — 2026-11-22: Daily refresh — 77 moves, 4 page-confirmed cuts, ranking unchanged (194)

- Meta sweep: 600/600 calls OK, 0 failed (11,978 raw listings).
  A runtime restart mid-run killed both background jobs at 173/600
  models; the sweep resumed from the existing raw files (427 new +
  173 already present). One transient FAIL (Galaxy Tab S11, privsep
  worker disconnect) retried OK on the resume. The identified
  collection was re-run from scratch after the restart (the first
  resume attempt died instantly on a wrong-cwd ModuleNotFoundError
  — the `cd` had been backgrounded with the sweep command).
  Snapshot `data/eval_snapshots_2026-11-22.json`: 2,547 offers,
  511 models with quotes (prev 2,224 / 436). Corrected diff vs
  2026-11-21 (after KNOWN_BAD rebuild; raw diff was 83 moves):
  77 price moves, 539 new quotes (mostly first quotes for the
  batch-7/8 models added 2026-11-21), 251 disappeared. Eval: 2,547
  quotes (Meta) / 82 (identified). Identified sweep: 82 offers,
  71 models, 3 skips (same as yesterday: Silarius Buds3 FE
  10-pack bundle guard; Heart Rate Monitors USA vivoactive-6
  404; Datavision Tab S10 FE+ 404). Site rebuilt (603 pages):
  2,737 offers, 211 matched, 194 verified rankings (unchanged),
  534 models with offers. Tests 57 pass.
- Page-confirmed cuts: OMEN 32X HyperX $839.99 → $362.99 (page
  shows struck-through $839.99, $362.99 InStock, Black variant
  available), OMEN 27qs G2 HyperX $499.99 → $236.99 (struck-through
  $499.99, InStock), Anker Prime Docking Station Target $299.99 →
  $239.99 (reg $299.99, $60 off, In Stock), Fire TV Stick 4K Max
  Target $84.99 → $44.99 (InStock).
- Page-confirmed falsifications (feed rows proven wrong, not real
  moves): Bass Module 700 Macy's $699 → $961.95 (live page $699.00
  InStock; the $961.95 is a marketplace price — carried at $699);
  PartyBox Club 120 Best Buy $279.95 → $449 (the $449 buy box is
  sold & shipped by Wingmoon INC., marketplace; Best Buy's own
  $279.95 Black Friday row is gone — KNOWN_BAD); ULT Tower Max
  Macy's $1,498 → $998 (live page shows $0.00 / OutOfStock — the
  $998 is not confirmed, reported feed-only); ThinkPad T16 Macy's
  $1,743.20 → $1,409.99 (the $1,409.99 page is the Intel Ultra
  5-225U config, not the pinned AMD 21QN005XUS — KNOWN_BAD; the
  remaining Macy's row is $1,979.99 on a different URL, config
  unverified, so the pair now reads +$236.79 on URL churn).
- Feed corrections, not real moves (all KNOWN_BAD): Keychron K3 Max
  Keychron $23.99 is the Folio Case for Slim Keyboard (accessory);
  Echo Time Empirepro $328.24 is titled "ETC SL-2W" (wrong product);
  Echo Dot Max Dell $119.99 is the Amethyst colorway (URL slug),
  not the pinned Graphite; Forerunner 570 Fleet Feet $449.99 is
  the 42mm variant (URL), not the pinned 47mm Slate Gray
  (010-02971-00); G16 Nemixram $149.99/$289.99 are RAM modules
  ("Memory Compatible with Dell G16 7630"), not the laptop; NFM
  Studio Display $1,529 is stale — the live NFM page (SKU
  69943215) shows $1,484.01 InStock; Smart Soundbar 600 Best Buy
  $849 is a bundle with Bass Module 500 + mount, not the
  standalone 873973-1100; HT-A5000 Walmart $598 / ListenUp $698
  are SA-RS5 rear speakers, not the soundbar; Nest Hub
  Superherodiy $8.09 / Mountgenie $21.99 are wall mounts
  (Mountgenie: "FOR GEN 1 ONLY"); Switch 2 carrying case Jsaux
  $9.99 is a Jsaux case, not Nintendo's BEEADECAA; HSTN T-Mobile
  $479.99 is "Clear to Amethyst Transitions" lenses, not the
  pinned Clear lenses (0OW8002 800207).
- Not page-confirmed (feed-reported only): INZONE H9 ListenUp $178
  → $328 (Uniquephoto also $328 — likely a correction of a bad
  $178, not a rise); INZONE H9 II ListenUp $258 → $348 (Focus
  Camera $258, Nordstrom/WorldWideStereo $293 — ListenUp is the
  high outlier); Garmin Fleet Feet cuts (Venu 4 $549.99 → $449.99,
  Forerunner 970 $749.99 → $649.99, Venu 3S $449.99 → $299.99 on
  store.fleetfeet.com — broad running-retailer sale pattern, five
  merchants at $449.99 for Venu 4); Edge 850 Landrys $599.99 →
  $479.99; BlackWidow V4 Pro Staples $267.93 → $182.49 (matches
  Razer/B&H $179.99); Skyler Scheels $284.25 → $344.25; Switch
  OLED Best Buy $394.13 → $388.35; Xbox Series S Macy's $632.99
  → $626.99 (yesterday's $588.99 → $632.99 was also feed noise).
  SoundLink Micro 2nd Gen HSN $129 → $79.99 is corroborated by
  Best Buy / Electronic Express / Abt all at $79. HyperX sale
  pattern corroborated across streams (see identified moves).
- Identified-stream matched moves: Haste 2 Pro HyperX $119.99 →
  $59.99 (-$60, agrees with the Meta feed), QuadCast 2 S HyperX
  $199.99 → $149.99 (-$50, agrees with the Meta feed), Edge 1050
  6ave $649.95 → $599.99 (-$49.96), Alloy Rise 75 HyperX $84.99 →
  $99.99 (+$15, agrees with the Meta feed).
- Builder: +17 KNOWN_BAD (see above) and +1 CARRIED (Bass Module
  700 Macy's $699.00 — feed $961.95 overridden). The Dell Echo Hub
  $179.99 new quote is plausibly Dell's list price (MPN B0BCR7M9KX
  matches the catalog; the fetched Dell page text shows no price,
  so it stays feed-reported, not page-confirmed).
- Rotation: small-brands patrol (Anker) — Prime 100W (A2688) @
  anker.com $45.99 PreOrder, $24 off (was $69.99 InStock); the
  Meta feed still shows $69.99, so the feed is stale on this one
  and the page is the authority. MX Master 4 retailer hunt stays
  PAUSED (user-nodded 2026-11-18). M6 UPC 195951080291 already
  three-way confirmed (2026-11-07); catalog entry still pending
  user confirmation. DualSense White: no new evidence.
- Watch items: Keychron K2 Max has no rows in either current
  snapshot (Meta or identified); the $78.74 vs $86.24 disagreement
  lives only in the site union from older identified files —
  standing. ULT Field 7 Crutchfield still carries two rows ($348
  tracking-URL + $498) — duplicate-row watch item, standing;
  PlayStation Portal ShopMyExchange $74.95 (login-gated,
  unverified); Bose Lifestyle Ultra $1,099 Bose row (config
  unresolved, standing); Switch 2 carrying case (sold out,
  restock wait); MacBook Neo now has zero offers (its only feed
  row was the $42.99 spoof); ZenWiFi BT8 ASUS-direct rows span
  $329.99–$849.99 (pack-size conflation, standing); Silarius
  Buds3 FE $195.99 stale row persists in the site union
  (identified stream has no expiry); NFM Studio Display carries
  two SKUs ($1,484.01 live for 69943215 vs $1,839.99 for
  69943249, config of the latter unverified).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 150 — 2026-11-23: Daily refresh — 125 moves, 11 page-confirmed cuts, ranking unchanged (194)

- Meta sweep: 600/600 calls OK, 0 failed (11,985 raw listings).
  Two interruptions, both recovered by resume-from-raw-files: the
  Sonos Era 100 CLI call hit the 180 s subprocess timeout and the
  uncaught TimeoutExpired crashed sweep.py at 504/600 (0-byte raw
  file removed); a runtime restart then killed the resumed run at
  576/600 (1 invalid partial raw file removed). Final pass: 24 new
  + 576 already present. sweep.py still has no TimeoutExpired
  handling — a slow CLI call can crash a run the same way again.
  Identified collection: 82 offers, 71 models, 3 skips (same as
  yesterday: Silarius Buds3 FE bundle title, Heart Rate Monitors
  USA 404, Datavision 404). Snapshot: 2,510 offers, 511 models
  with quotes (prev 2,547 / 511). Corrected diff: 125 moves, 256
  new quotes, 282 disappeared. Identified: 4 moves, 0 new, 0
  disappeared. Site rebuilt (603 pages): 2,702 offers, 211
  matched, 194 ranked, 535 models with offers. Tests 57 pass.
  Eval CLI still reports identifier matches 0 (same quirk as
  2026-11-22; real matching is in build_site_snapshot).
- Page-confirmed (11 valid moves): OMEN 32X HP $839.99 -> $362.99
  (list, Save $477, In Stock), OMEN 27qs G2 HP $499.99 -> $236.99
  (list, Save $263, In Stock), Mac Studio M5 Max B&H $2,499 ->
  $2,299 (Holiday Savings $200, In Stock), Mac mini M6 B&H $779 ->
  $949 (list $1,099, Holiday Savings $150, In Stock), HyperX
  Alloy Rise HP $199.99 -> $99.99 (Save $100, In Stock), Samsung
  Smart Monitor M70F 43" B&H $499.99 -> $399.99 (Black Friday
  Savings $100, In Stock), Corsair K65 Pro Mini Best Buy $149.99
  -> $79.99 (Save $70, Add to Cart). Identified-stream matched
  moves: Alloy Rise 75 HyperX $99.99 -> $84.99 (live list
  $169.99, not the feed's $99.99 "was"), QC Ultra 2 Beach Camera
  $399 -> $388 (regular $449, not the feed's $399 "was"), INZONE
  H5 Datavision $128 -> $118 and Focus Camera $128 -> $118 (list
  $178). Unverified: Oura Ring 5 Target $299 and Echo Show 8
  Target $99.99 (Target "Quick verification" bot check, no
  workaround attempted).
- Falsified / excluded: ULT Field 7 BuyDig $996 is a "(Pair)"
  2-pack bundle (page Package Contents: "2x Sony ULT Field 7"),
  not the single unit; ZenWiFi BT8 ASUS $170 is the price step
  from the 1-pack ($279.99) to the 2-pack ($449.99), not a pack
  price — live 2-pack $449.99, Add to Cart disabled; ULT Tower
  Max Macy's $1,499.99 — page says "This item is unavailable"
  with no price (the $998 row was already falsified as OOS on
  2026-11-22).
- Builder: +3 KNOWN_BAD (ULT Field 7 BuyDig $996 pair; BT8
  2-pack ASUS $170; ULT Tower Max Macy's $1,499.99), 0 CARRIED.
- Rotation: Apple patrol — MacBook Pro 14 M6 from $1,999,
  AirPods Pro 3 $249.00, Mac mini M6 from $899, Mac Studio M5
  Max from $2,499, all listed at apple.com (configurator
  available, no out-of-stock notice). iPhone 17 Pro Max 256GB
  Cosmic Orange and Apple Watch Ultra 3 are NO LONGER LISTED at
  apple.com — the iPhone 17 Pro URL redirects to Shop iPhone
  (iPhone 18 Pro / 18 Pro Max from $1,199; iPhone 17 from $899)
  and the Ultra URL now shows Watch Ultra 4 from $799. List-only
  finding; no catalog change made. MX Master 4 retailer hunt
  stays PAUSED (user-nodded 2026-11-18). M6 UPC 195951080291
  already three-way confirmed (2026-11-07); catalog entry still
  pending user confirmation. DualSense White: no new evidence.
- Watch items: Keychron K2 Max still has no rows in the Meta
  snapshot; the $78.74 vs $86.24 disagreement lives only in the
  site union from older identified files. ULT Field 7 Crutchfield
  $348 + BuyDig $498 standing (BuyDig $996 pair now excluded).
  PlayStation Portal has no rows (ShopMyExchange $74.95 login-
  gated row gone). Bose Lifestyle Ultra Bose $899 + $1,099 rows
  standing (config unresolved). Switch 2 carrying case no rows
  (sold out). MacBook Neo zero offers. ZenWiFi BT8: live ASUS
  page lists 1-pack $279.99 (Out of stock), 2-pack $449.99,
  3-pack $699.99 — the feed's ASUS $329.99 row (SKU page
  90ig0930-ma1b0t) disagrees with the live 2-pack $449.99 and
  needs a SKU-page check. Silarius Buds3 FE $195.99 stale row
  persists in the site union (identified stream has no expiry).
  NFM Studio Display feed now $1,679 (was $1,839.99); Apple /
  MelroseMac $1,599; the two-SKU confusion ($1,484.01 live for
  69943215 vs feed rows) stands.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 151 — 2026-11-24: Daily refresh — 74 moves, 13 page-confirmed cuts, ranking unchanged (194)

- Meta sweep: 600/600 calls OK, 0 failed (11,997 raw listings).
  Interrupted once by a runtime restart at 478/600 (1 invalid
  0-byte raw file removed); resumed from raw files, final pass 122
  new + 478 already present. Five CLI calls hit the 180 s
  subprocess timeout (Surface Laptop 13 Ocean, Apple 140W, Apple
  35W, Fenix 8 Solar Sapphire 47mm, Signature Slim K950) — the new
  TimeoutExpired handler in sweep.py (added this run) logged them
  as failures instead of crashing, and all five succeeded on
  retry. Identified collection: 82 offers, 71 models, 3 skips
  (same as yesterday: Silarius Buds3 FE bundle title, Heart Rate
  Monitors USA 404, Datavision 404). Snapshot: 2,599 offers, 514
  models with quotes (prev 2,510 / 511). Corrected diff: 74 moves,
  417 new quotes, 343 disappeared. Identified: 1 move, 0 new, 0
  disappeared. Site rebuilt (603 pages): 2,792 offers, 211
  matched, 194 ranked, 534 models with offers. Tests 57 pass.
  Eval CLI still reports identifier matches 0 (same quirk as
  2026-11-22/23; real matching is in build_site_snapshot: 211
  matched).
- Page-confirmed (13 valid moves): ULT Tower MAX Focus Camera
  $1,498 -> $998 (in stock), Zenbook A14 ASUS $1,599.99 ->
  $1,199.99 (starting price for the UX3407 family; PS76 not named
  on the page), Mac mini M6 B&H $949 -> $779 (MHQK4LL/A 16GB/256GB,
  page was-price $899, not $949), ULT FIELD 7 Focus Camera $498 ->
  $348 and RC Willey $499.99 -> $348, OMEN 27qs G2 HyperX $236.99
  -> $167.99 (list $499.99), Beats Solo 4 NFM $199.99 -> $99.95
  (comp $199.95, Omaha), Wolverine V3 Pro Best Buy $122.99 ->
  $236.95 (pinned RZ06-05200100-R3U1, not the 8K variant), ULT
  Tower 5 Focus Camera $448 -> $298, ULT Tower 7 Focus Camera
  $648 -> $448, ULT Tower 9 Focus Camera $748 -> $648, PULSE
  Explore Best Buy $159.99 -> $129.99, AW2725Q Cybermoa $1,600 ->
  $1,200 (list $1,570.14). Identified-stream move: Samsung Buds4
  Pro Datavision $199 -> $189.99 (merchant JSON re-read: variant
  42651401519191, SKU SM-R640NZWAXAR, UPC 198957273582, qty 64).
- Falsified / excluded: NFM ULT Tower 7 $649.99 is the comp value
  (live $448, carried); Macy's PartyBox 720 $1,099.95 is the
  was-price and the live $899.95 is marketplace World Wide Stereo;
  Macy's Xbox Series S $562.99 and $625.99 both wrong vs live
  $619.99 marketplace Velztorm (same product ID 28848994, two feed
  prices); Best Buy INZONE H3 $58 is sold & shipped by marketplace
  Focus Camera; Walmart Technics AZ100 $149.99 is sold & shipped
  by marketplace Panasonic USA; Uncharted Instinct 3 $399.99 is
  the 50mm AMOLED Tactical Edition (pinned 45mm AMOLED Black SKU
  010-02936-00 is $249.99, carried); B&H ThinkPad E16 $1,329
  matches no B&H config (live $1,319.95 AMD 21ST0004US Special
  Order, $1,349 Intel 21SSS2LW00 in stock); HyperX Alloy Rise
  $29.99 is titled "HyperX Badge Packs" (accessory, not the
  keyboard); Abt Kindle $169.99 is titled "Kindle Colorsoft
  (2024) 7-Inch 16GB"; ASUS BT8 $279.99/$329.99 are the 1-pack
  SKU page ma1b0t (live 1-pack $279.99 OOS, 2-pack $449.99 on
  ma1b2t) — the diff's BT8 $329.99 -> $449.99 is that exclusion,
  not a rise.
- Builder: +12 KNOWN_BAD (4 title-proven + 8 page-proven, see
  build_snapshot.py 2026-11-24 blocks) and +2 CARRIED (NFM ULT
  Tower 7 $448.00; Uncharted Instinct 3 $249.99). BT8 SKU-page
  check from 2026-11-23 now resolved: ma1b0t is the 1-pack.
- Rotation: Sony patrol — all 55 catalog models checked at
  electronics.sony.com / PlayStation Direct; Black Friday sale
  live (WH-1000XM5 $198, WH-1000XM6 $348, WF-1000XM6 $248, ULT
  FIELD 7 $349.99, ULT FIELD 3 $129.99, ULT FIELD 5 $189.99,
  BRAVIA Bar 9 $1,399.99 sale). PS5 Pro $899, PS5 Slim Digital
  825GB $599 and PS5 Slim 1TB $649 all Currently Unavailable at
  PlayStation Direct; PULSE Elite Currently Unavailable;
  WF-C700N out of stock at Sony direct (Black PDP no Add to
  Cart); XM6 list prices up (WH $459.99 vs $449.99, WF $329.99
  vs $299.99). DualSense White $54 sale at PlayStation Direct,
  in stock — price signal only, no new UPC evidence. MX Master 4
  retailer hunt stays PAUSED (user-nodded 2026-11-18). M6 UPC
  195951080291 already three-way confirmed (2026-11-07); catalog
  entry still pending user confirmation.
- Watch items: Cybermoa cluster all exactly -25% (AW2524HF
  $748 -> $561, S3225QS $620 -> $465, S2725QC $580 -> $435,
  S2725QS $510 -> $382.50, AW2725DM $438 -> $328.50) — sitewide
  sale pattern, only AW2725Q page-checked. Dell Instinct 3
  $399.99 (new today, title says pinned 45mm AMOLED Black)
  vs Uncharted $249.99 for the same variant — $150 spread
  unresolved, no page check done. ThinkPad E16 B&H $1,199 ->
  $1,349 is config churn (no pinned MPN; $1,349 is a real
  in-stock Intel config). Keychron K2 Max still has no rows in
  the Meta snapshot. ULT Field 7 Crutchfield $348 + BuyDig $498
  standing. Bose Lifestyle Ultra Bose $899 + $1,099 rows
  standing (config unresolved). Switch 2 carrying case no rows
  (sold out). MacBook Neo zero offers. Silarius Buds3 FE $195.99
  stale row persists in the site union (identified stream has no
  expiry). NFM Studio Display feed now $1,679 (was $1,839.99);
  Apple / MelroseMac $1,599; the two-SKU confusion ($1,484.01
  live for 69943215 vs feed rows) stands.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 152 — 2026-11-25: Daily refresh — 71 moves, 8 page-confirmed cuts, ranking unchanged (194)

- Meta sweep: 600/600 calls OK, 0 failed (11,975 raw listings).
  Interrupted twice by runtime restarts (first at 69/600, second
  at 544/600); resumed from raw files each time, final pass 56
  new + 544 already present. Seventeen CLI calls hit the 180 s
  subprocess timeout across the passes (ThinkPad E16, ROG Strix
  XG27UCG, Yoga Slim 7x, ThinkPad T14, Osmo 360, Smart Monitor
  M70F 32, IdeaPad 5, OpenDots 2, Solo 4, Crusher ANC 2, Headphone
  1 Pro, Echo Dot Max, SoundSticks 5, Onyx Studio 9, Venu X1,
  Oura Ring 5, Whoop 5.0) — all succeeded on retry; the
  TimeoutExpired guard kept the run alive. One raw file came back
  0 bytes (Echo Time, rc=0 with empty output) — deleted and
  re-fetched cleanly (42 KB). Identified collection: 82 offers, 71
  models, 3 skips (same as yesterday: Silarius Buds3 FE bundle
  title, Heart Rate Monitors USA 404, Datavision 404). Snapshot:
  2,548 offers, 520 models with quotes (prev 2,599 / 514).
  Corrected diff: 71 moves, 288 new quotes, 327 disappeared.
  Identified: 6 moves, 0 new, 0 disappeared. Site rebuilt (603
  pages): 2,742 offers, 211 matched, 194 ranked, 539 models with
  offers. Tests 57 pass. Eval CLI still reports identifier
  matches 0 (same quirk as 2026-11-22/23/24; real matching is in
  build_site_snapshot: 211 matched).
- Page-confirmed (8 valid moves): Music Frame P.C. Richard
  $397.99 -> $297.99 (JSON-LD, InStock), ProArt PA279CRV ASUS $429
  -> $349 (page price), Access Controller Best Buy $99.99 ->
  $59.99 (Black Friday Deal, Save $30, comp $89.99, Sold by Best
  Buy, Add to Cart available), WH-CH720N Focus Camera $178 ->
  $124.60 (30% OFF, SAVE $53.40), Echo Time NFM $149.99 -> $99.99
  (JSON-LD InStock), Echo Dot Max NFM $84.99 -> $49.99 (JSON-LD
  InStock), MDR-MV1 Focus Camera $328 -> $286.20 (31% OFF, SAVE
  $131.80), K70 Pro TKL Corsair $129.99 -> $79.99 (OG price $79.99
  InStock; page text also shows a "Sold out" label — stock state
  ambiguous, price confirmed). Identified-stream moves (all
  merchant-JSON re-reads, pinned variant_id + UPC): QC Ultra 2
  Beach Camera $388 -> $369 (UPC 017817859585), SoundLink Flex
  2nd Gen Beach Camera $159 -> $149 (UPC 017817852470), SoundLink
  Max Beach Camera $339 -> $319 (UPC 017817848817), Edge 850
  Incycle $599.99 -> $499.99 (UPC 753759356644; Contender Bicycles
  also $499.99 same UPC), Tab A11+ Datavision $249.99 -> $209
  (UPC 198957270390), Tab S10 FE Datavision $429 -> $399 (UPC
  887276992266).
- Falsified / excluded: Bose Micro 2nd Gen $19.99 is the
  Replacement Strap accessory, not the speaker; Kaystore Tab A11+
  $335 URL pins attribute_storage-memory=256GB/8Ram (catalog pins
  128GB); Best Buy Wolverine V3 Pro $122.99 URL is SKU 6689395,
  the 8K PC variant RZ06-05540100-R3U1 (catalog pins
  RZ06-05200100-R3U1; the pinned row dropped from the feed today);
  Pelacase Pixel 10a $75 is the "London Fog Apres Ski" phone
  CASE, not the phone (builder gap: bare "Case" not in the
  title-exclude list); Altezzagameshop SN30 Pro $49.95 URL is a
  Nintendo 64 OEM controller page; Sweetwater PartyBox 720 $999.90
  is the speaker + wireless mics bundle (speaker $899.95
  separately, mics $99.95 separately — standalone carried at
  $899.95, so the diff's $1,799.90 -> $899.95 is that exclusion,
  not a cut); Macy's ULT Tower 7 $548 is wrong vs live page
  JSON-LD $448.00 InStock; Nordstrom ULT Tower 7 $448 is wrong vs
  live page $548.00, sold & shipped by marketplace World Wide
  Stereo; PGA Approach S70 $699.99 is wrong vs live page JSON-LD
  $599.99 InStock (Style 010-02746-02, carried); Carolinasports-
  manoutfitters Descent Mk3 $1,499.99 variant is the 51mm
  (variant table: 43mm variants sit at $1,099.99); T-Mobile
  iPhone 17 Pro $1,499.99 is the 1TB tier price, not the pinned
  256GB ($1,099). Unverified: Walmart Series X $1,199.99 (bot
  wall on browser.open — stopped, not worked around); Dolby Bar
  1000 MK2 $899.95 (dolby.com feed URL 404s).
- Builder: +11 KNOWN_BAD (5 title/URL-proven + 6 page-proven, see
  build_snapshot.py 2026-11-25 blocks) and +2 CARRIED (Sweetwater
  PartyBox 720 $899.95; PGA Approach S70 $599.99). Builder gap
  noted: bare "Case" in a title (phone case for a phone model)
  is not caught by TITLE_EXCLUDE_WORDS.
- Rotation: Nintendo patrol — Nintendo-direct rows 13 -> 13, all
  unchanged (Switch 2 $499.99, OLED Neon/White $399.99, Switch
  Neon $339.99, Pro Controller $79.99, Switch 2 Pro Controller
  $89.99, Joy-Con 2 pair $99.99, Alarmo $109.99, N64 controller
  $54.99, Dock Set $124.99, Charging Grip $39.99, Wheel set
  $24.99, Joy-Con pair $89.99). Switch 2 $499.99 confirmed at
  nintendo.com; Mario Kart World bundle $499.99 through Dec 5
  (Black Friday) and Zelda 40th Anniversary Edition $519.99 are
  separate editions — list-only, nothing added. No new Nintendo
  model outside the catalog. MX Master 4 retailer hunt stays
  PAUSED (user-nodded 2026-11-18). M6 UPC 195951080291 already
  three-way confirmed (2026-11-07); catalog entry still pending
  user confirmation. DualSense White: no new evidence.
- Watch items: ThinkPad E16 Best Buy $1,299.99 is an "Upgraded"
  (third-party upgrader) config, not the pinned one — config
  churn, no pinned MPN; Legion Pro 7 Lenovo $3,230.13 is a
  configurator price ("Up to RTX 5080"), not the pinned
  83RU0006US $2,899.99; HSTN Lensabl $399 / Oakleysi $479 swapped
  again vs yesterday ($479 / $399) — feed churn, list is $399;
  HW-Q990H Crutchfield $1,497.99 is back to list (promo ended);
  Edge 840 Kohl's $449.99 is back to list; PULSE Explore Sam's
  Club $199 is back to list; Shokz OpenRun $129.95 is back to
  list (promo ended); Quest 3S 256GB Prosimhq $381.99 is an
  unverified Shopify storefront — suspected-only; Cybermoa -25%
  cluster ended (no Cybermoa moves today); Silarius Buds3 FE
  $195.99 stale row persists in the site union (identified
  stream has no expiry); NFM Studio Display two-SKU confusion
  ($1,484.01 live for 69943215 vs feed rows) stands; Bose
  Lifestyle Ultra $899 / $1,099 rows standing (config unresolved);
  Switch 2 carrying case no rows (sold out); MacBook Neo zero
  offers; Keychron K2 Max still no rows in the Meta snapshot.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 153 — 2026-11-26: Daily refresh — 58 moves, 13 page-confirmed cuts, ranking unchanged (194)

- Meta sweep: 600/600 calls OK, 0 failed (11,897 raw listings).
  Pass 1 hit 27 CLI 180 s timeouts, then stalled on a run of
  consecutive timeouts (13 in ~30 min, zero successes) — killed
  the sweep, probed one CLI call (Samsung U7900H 75, ~3 s, clean)
  to confirm the service had recovered, then resumed: the resume
  pass retried all 26 remaining failures plus 77 unattempted
  models, and was itself cut short by a runtime restart one model
  short (Forza Horizon 6 controller); a final pass fetched it.
  Two raw files came back 0 bytes (Samsung S84H 65, 8BitDo SN30
  Pro) — deleted and re-fetched cleanly. Identified collection:
  82 offers, 71 models, 3 skips (same as yesterday: Silarius
  Buds3 FE bundle title, Heart Rate Monitors USA 404, Datavision
  404). Snapshot: 2,569 offers, 520 models with quotes (prev
  2,548 / 520). Corrected diff: 58 moves, 361 new quotes, 341
  disappeared. Identified: 2 moves, 0 new, 0 disappeared. Site
  rebuilt (603 pages): 2,764 offers, 211 matched, 194 ranked, 536
  models with offers. Tests 57 pass. Eval CLI still reports
  identifier matches 0 (same quirk as 2026-11-22/23/24/25; real
  matching is in build_site_snapshot: 211 matched).
- Page-confirmed (13 valid moves): Moto G Stylus Best Buy $472.60
  -> $199.99 (SKU 6617940, Model PB6V0014US, Thanksgiving 24-hour
  flash sale, Save $200, comp $399.99, JSON-LD InStock), Pixel 10
  Pro Best Buy $749.99 -> $699.99 (Verizon activation, Save $300,
  full price $999.99, Sold by Best Buy, JSON-LD InStock), OpenRun
  Shokz $129.95 -> $77.95 (Grey Standard variant 41378978398408,
  -40%; other colors $89.95), Pixel Buds 2a B&H $129 -> $99
  (Black Friday $30 off, UPC 840353930506, JSON-LD InStock),
  SoundSticks 5 Sweetwater $349.95 -> $279.95 (OG metadata,
  instock), Quest 3S 128GB RC Willey $349.99 -> $299.99 (JSON-LD
  InStock), Edge 840 Kohl's $449.99 -> $399.99 (JSON-LD InStock;
  promo back on after ending yesterday), Technics AZ100 ListenUp
  $299.95 -> $150 (Black and Silver both $150, in stock), Music
  Frame BrandsMart $399.99 -> $299.99 (member deal, JSON-LD
  InStock), MX Mechanical B&H $149.99 -> $142.99 (Black Friday $37
  off, Tactile Quiet, UPC 097855174659, JSON-LD InStock), Pro X3
  Abt $219.99 -> $209.99 (manufacturer rebate ends 11/30, JSON-LD
  InStock), PULSE Elite RC Willey $149.99 -> $109.99 (JSON-LD
  InStock), Huntsman V3 Pro Best Buy $189.99 -> $184.99 (Model
  RZ03-05530200-R3U1, Black Friday, Save $65, Sold by Best Buy,
  JSON-LD InStock). Identified-stream moves (all merchant-JSON
  re-reads, pinned variant_id + UPC): Tab S10 FE Datavision $399
  -> $429 (UPC 887276992266; yesterday's cut reversed, back to
  list), Tab A11+ Datavision $209 -> $234.99 (UPC 198957270390;
  partial reversal of yesterday's $249.99 -> $209 cut).
- Falsified / excluded: Best Buy Xbox Wireless Headset $174.37
  URL is a SteelSeries Arctis Nova 5X page and $202.65 is a
  SteelSeries Arctis Nova 7X Gen 2 page, not the Xbox headset;
  Macy's S90H 65 $1,849.99 live page JSON-LD $0.00 OutOfStock and
  the listing bundles the HW-LS60D picture-frame speaker, not the
  standalone TV; Sonos Arc Ultra $1,207 is the Arc Ultra + Era 100
  pair surround set (standalone Arc Ultra $849 on the same page);
  B&H Studio Display $1,799 is MFEW4LL/A tilt-and-height
  (UPC 195950528794), not the pinned MFEX4LL/A tilt-only
  (UPC 195950529173; the tilt-only option on the page is $1,499 —
  MPN unconfirmed, not carried); ASUS ROG Azoth $178.99 is
  90MP031B-BKAA11 Moonlight White, not black; Scheels tactix 8
  $1,149.99 is the 51mm variant, not the pinned 47mm AMOLED;
  B&H ZenWiFi BT8 $599.99 URL is the 3-pack product, not the
  2-pack; Corsair Scimitar Elite $69.99 title is the White
  colorway, not Gun Metal (lowest Corsair row is now the $139.99
  gun-metal checkout row); T-Mobile iPad Pro M5 13 $1,699.99 is
  the business-channel page, not the consumer price ($1,899.99).
  Unverified: all Walmart moves (bot wall on Series X $948 —
  stopped, not worked around); Bose Smart Ultra $629 (no price in
  page text; Bose pages do not expose price); MDR-MV1 Crutchfield
  $298.62 (66-day-old crawl shows $418); Forerunner 965 Fleetfeet
  $449.99 (13-day-old crawl shows $599.99); BJ's Crusher ANC 2
  $99.99 (no price in 2-day-old crawl); DualSense Edge RC Willey
  $169.99 (no price in page text). Stock change: Anker MagGo
  Power Bank (10K, Slim) $79.99 price confirmed at Anker but the
  variant is Sold out. Feed staleness: Logitech Lift feed $54.14
  vs live Logitech price $52.24 (Special Pricing, 34% off $79.99,
  InStock; pinned MPN 910-006466).
- Builder: +10 KNOWN_BAD (5 title/URL-proven + 5 page-proven, see
  build_snapshot.py 2026-11-26 blocks). No CARRIED additions:
  the B&H Studio Display tilt-only $1,499 option sits on the
  MFEW4LL/A page and its MPN is unconfirmed, so it is not carried
  as the pinned MFEX4LL/A price.
- Rotation: Logitech patrol — Logitech-direct rows 11 -> 11, no
  price moves (MX Master 4 Graphite $109.99 unchanged at
  logitech.com; Brio 500 $129.99, G Yeti GX $89.99 and MX Anywhere
  3S $69.99 rotated out of the feed; Ergo K860 $110.99, G Pro X
  Superlight 2 $159.99 and Lift $54.14 rotated in). MX Master 4
  retailer hunt stays PAUSED (user-nodded 2026-11-18). M6 UPC
  195951080291 already three-way confirmed (2026-11-07); catalog
  entry still pending user confirmation. DualSense White: no new
  evidence.
- Watch items: Alienware 16 Area-51 Dell $34.99 -> $5,049.99 is
  config churn (no pinned MPN; $5,049.99 is the RTX 5090/32GB/1TB
  config's estimated value, not the pinned 5070 Ti/2TB config;
  page also shows Sold Out on the hero config); ThinkPad E16 Best
  Buy $1,299.99 -> $1,199.99 is config churn (Ryzen 7 250, 16GB,
  512GB, Win11 Pro — no pinned MPN); HSTN Lensabl $399 -> $479 /
  Oakleysi $479 -> $449 swapped again — feed churn, list $399;
  Silarius Buds3 FE $195.99 stale row persists in the site union
  (identified stream has no expiry); NFM Studio Display two-SKU
  confusion stands; Bose Lifestyle Ultra $899 / $1,099 rows
  standing (config unresolved); Switch 2 carrying case no rows
  (sold out); MacBook Neo zero offers; Keychron K2 Max still no
  rows in the Meta snapshot; Quest 3S 256GB Prosimhq $381.99 is an
  unverified Shopify storefront — suspected-only; Cybermoa rows
  8 -> 9, no price moves (one new row: Anker 555 hub $75).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 154 — 2026-11-27: Daily refresh — 61 moves, 16 page-confirmed, ranking unchanged (194)

- Meta sweep: 600/600 calls OK, 0 failed (11,730 raw listings).
  Pass 1 was cut short by a runtime restart at 412/600 (one CLI
  call failed rc=1 with a privsep worker transient disconnect on
  Dell Pro 32 Plus 4K — retried OK in the resume pass); resume
  pass fetched the remaining 188, 0 failed. Two raw files were
  never 0 bytes. Identified collection: first attempt crashed on
  an uncaught http.client.RemoteDisconnected from a merchant —
  collect_entry catches URLError/TimeoutError/JSONDecodeError but
  not RemoteDisconnected, so one dropped connection kills the
  whole run (no snapshot was written; re-ran cleanly). Second
  attempt: 81 offers, 70 models, 4 skips (HyperX OMEN OLED 27Q
  HTTP 429 — new; Silarius Buds3 FE bundle title, Heart Rate
  Monitors USA 404, Datavision Tab S10 FE Plus 404 — same as
  yesterday). Snapshot: 2,454 offers, 508 models with quotes
  (prev 2,569 / 520). Corrected diff: 61 moves, 322 new quotes,
  434 disappeared. Identified: 0 moves, 0 new, 1 disappeared
  (HyperX OMEN OLED 27Q $399.99, the 429 skip). Site rebuilt
  (603 pages): 2,649 offers, 211 matched, 194 ranked, 531 models
  with offers. Tests 57 pass. Eval CLI still reports identifier
  matches 0 (same quirk as 2026-11-22/23/24/25/26; real matching
  is in build_site_snapshot: 211 matched).
- Page-confirmed (11 cuts): ULT Wear P.C. Richard $249.95 ->
  $148 (JSON-LD InStock), WF-1000XM6 P.C. Richard $329.95 ->
  $248 (MPN WF1000XM6/B, JSON-LD InStock), Ergo K860 B&H $198.28
  -> $113.99 (Black Friday $36 off $149.99, UPC 097855151667,
  InStock), PartyBox 720 Sonicelectronix $1,099.95 -> $899.95
  (OG LimitedAvailability), PartyBox Club 120 Sonicelectronix
  $349.95 -> $279.95 (OG InStock), ROG Pelta ASUS $129.99 ->
  $79.99 (ASUS Store Price, JSON-LD InStock), MX Brio Logitech
  $169.99 -> $162.89 (Special Pricing $37.10 off $199.99,
  Graphite InStock), Fire TV Stick 4K Max Home Depot $84.99 ->
  $44.99 (JSON-LD), MX Keys S Staples $109.99 -> $104.99 (Pale
  Gray 920-011559, Product Offer $104.99), Elite Series 2 Core
  Beach Camera $149.99 -> $144.99 (OG InStock), MX Mechanical
  Ultimate Ears $142.99 -> $136.89 (Special Pricing $136.89–
  $142.99, was $179.99). Page-confirmed rises (5): Magic
  Keyboard Touch ID numeric Best Buy $161.99 -> $179.99 (sold by
  Best Buy, back to list, MJM64LL/A), WH-CH720N Focus Camera
  $124.60 -> $178 (OG, above $149.99 list), MDR-MV1 Focus Camera
  $286.20 -> $328 (was $418, 21% off), MDR-M1 Focus Camera
  $171.20 -> $198 (was $268, 26% off), ZenWiFi BT10 2-pack
  Silarius $441.99 -> $749.99 (OG InStock, UPC 197105429895 —
  but ASUS direct has the 2-pack at $449.99, so Silarius is not
  the deal).
- Falsified / excluded: B&H Mac Studio $3,499 is the 64GB RAM /
  40-core GPU config, not the pinned 36GB/512GB 32-core ($2,499
  list; the 36GB option shows "—" on the configurator today, and
  the pair-lowest is now $3,699, another higher config); B&H Mac
  mini $949 is the 24GB config, not the pinned 16GB MHQK4LL/A
  ($779 — carried, see below); Microsoft $29.99 URL is the Xbox
  Adaptive Joystick, a $29.99 companion accessory, not the
  Adaptive Controller; Razer BlackShark V3 $79.99 URL is the V3 X
  HyperSpeed (RZ04-05420100-R3U1), not the V3; Anker MagGo $67 is
  the "Customizable" bulk variant (min 100 pieces, sold out), not
  the standard (10K, Slim) at $79.99; Best Buy G335 $95.69 is sold
  & shipped by marketplace IPC-STORE and TUF M4 Air $44.99 by
  marketplace Velztorm, not Best Buy; Macy's Bose Smart Ultra
  $712.59 vs live JSON-LD $679.00; Macy's Xbox Series S $564.99
  vs live JSON-LD $619.99 (marketplace Velztorm); QVC GoPro
  $229.98 is the camera + tripod bundle, not the standalone LIT
  HERO 4K; ASUS BT10 $359.99 is the 1-pack BT10(W-1-PK), not the
  pinned 2-pack (ASUS direct 2-pack $449.99; the ASUS pair-lowest
  is now $689.99, the 3-pack). Unverified: AZ100 Crutchfield
  $149.99 (21-day-old crawl shows $299.99); NFM Mac Studio
  $2,298 (no price in page text); Dell Watch8 40/44mm $319.99
  (Dell URL redirects to a generic accessories page; both rows
  share the 40mm SM-L320 URL); ShopMyExchange Buds3 FE $299 /
  BlackShark V3 $299 (pages return no price in text); all Walmart
  moves (bot wall, not re-attempted today); Target Kindle
  Colorsoft $289.99 / ULT Wear $149.99 (Target bot-check on prior
  days, not re-attempted); NFM Z Flip8 $934.99 / OpenDots Air
  $69.99 (no price in page text); Crutchfield MDR-MV1 $314.34
  (stale crawl).
- Builder: +11 KNOWN_BAD (see build_snapshot.py 2026-11-27
  blocks). +1 CARRIED: Mac mini M6 B&H $779.00 (pinned 16GB/256GB
  MHQK4LL/A; configurator today still lists 16GB at $949 − $170;
  browser-verified 2026-11-26, was-price $899).
- Rotation: small-brands patrol (Keychron) — Keychron-direct rows
  22 -> 23. K2 Max live $78.74 at keychron.com (was $104.99, SKU
  K2M-O3Z, InStock): correction to BUILD_LOG 153 — the $78.74 row
  WAS in the 2026-11-26 Meta snapshot; the $78.74 (Meta, variant
  42421751742553) vs $86.24 (identified, variant 41767535870041,
  EAN 4895248880271) "disagreement" is two different K2 Max
  variants, both in stock. K8 hot-swappable red variant $69.99 ->
  $76.99; Q6 HE gained a $219.99 variant row; K8 Max Brown and V6
  Max still no rows anywhere. MX Master 4 retailer hunt stays
  PAUSED (user-nodded 2026-11-18). M6 UPC 195951080291 already
  three-way confirmed (2026-11-07); catalog entry still pending
  user confirmation. DualSense White: no new evidence.
- Watch items: Alienware 16 Area-51 Dell $34.99 -> $5,049.99 is
  config churn (no pinned MPN; $5,049.99 is the RTX 5090/32GB/1TB
  config's estimated value, not the pinned 5070 Ti/2TB config;
  page also shows Sold Out on the hero config); Alienware 16
  Aurora Dell $2,649.99 -> $1,749.99 is config churn (two Dell
  URLs, different configs); ThinkPad E16 Best Buy $1,299.99 ->
  $1,199.99 -> $1,631.75 is config churn (configurator, no pinned
  MPN); Legion Pro 7 Lenovo $3,230.13 -> $3,099.99 is config churn
  (two model numbers: 83ru0002us vs 83ructo1wwus1); Pixel 10 Pro
  Best Buy $699.99 -> $749.99 is carrier churn (AT&T activation
  vs yesterday's Verizon; unlocked $869.99); Switch 2 Walmart
  $499 -> $675 is a bundle listing ("With Super Mario Odyssey")
  and the standalone $499 row disappeared from the feed; HSTN
  Lensabl $399 -> $479 / Oakleysi $479 -> $449 swapped again —
  feed churn, list $399; Silarius Buds3 FE $195.99 stale row
  persists in the site union (identified stream has no expiry);
  NFM Studio Display two-SKU confusion stands; Bose Lifestyle
  Ultra $899 / $1,099 rows standing (config unresolved); Switch 2
  carrying case no rows (sold out); MacBook Neo zero offers;
  Quest 3S 256GB Prosimhq $381.99 is an unverified Shopify
  storefront — suspected-only; Drtechpr rows (Boombox 4 $397.37,
  Beats Solo 4 $176.12, AirPods 5 $132.74) are unverified
  Shopify-storefront rows — suspected-only; Logitech Lift feed
  $54.14 -> $52.24 now matches live Logitech $52.24 (yesterday's
  staleness resolved); OpenRun Shokz $77.95 -> $89.95 is color
  rotation (Grey Standard still $77.95).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 155 — 2026-11-28: Daily refresh — 41 moves, 11 page-confirmed, ranking unchanged (194)

- Meta sweep: the scheduled 10:52 PT cron run was killed mid-way
  by a runtime restart (SIGTERM) with 314/600 raw files fetched;
  resume pass fetched the remaining 286, 600/600 OK, 0 failed
  (11,977 raw listings). Identified collection: full clean run,
  82 offers, 71 models, 3 skips (Silarius Buds3 FE bundle title,
  Heart Rate Monitors USA 404, Datavision Tab S10 FE Plus 404 —
  same as yesterday; HyperX 429 resolved, OMEN OLED 27Q row back).
  Snapshot: 2,508 offers, 517 models with quotes (prev 2,454 /
  508). Corrected diff (after KNOWN_BAD rebuild): 41 moves, 392
  new quotes, 332 disappeared. Identified: 2 moves (QuadCast 2 S
  HyperX $149.99 -> $145.00; Tab A11+ Datavision $234.99 ->
  $219.99), 1 new pair (HyperX OMEN OLED 27Q $399.99, back after
  the 429), 0 gone; offers 80 -> 81. Site rebuilt (603 pages):
  2,702 offers, 211 matched, 194 ranked, 538 models with offers.
  Tests 57 pass.
- Page-confirmed (7 cuts): Edge 1050 Dannyscycles $699.99 ->
  $559.99 (JSON-LD InStock), Pixel 10 Pro Best Buy $749.99 ->
  $699.99 (JSON-LD $699.99 InStock, Verizon activation price),
  PartyBox 520 BrandsMart $699.95 -> $649.99 (JSON-LD InStock),
  Bose TV Speaker Sweetwater $299 -> $259 ($40 off through
  2027-01-03), Zone Vibe 100 Logitech $99.99 -> $75.99 (Special
  Pricing, Graphite InStock), Shokz OpenRun $89.95 -> $77.95
  (Grey Standard variant, OG $77.95), Xbox Wireless Headset
  Microsoft $107.99 -> $90.61 (JSON-LD $90.61 — a cut, not the
  rise the feed order suggested).
- Page-confirmed (4 rises): PA279CRV ASUS $349 -> $469 (OG $469
  InStock, promo ended), LinkBuds Open Crutchfield $205.77 ->
  $228 (JSON-LD $228 InStock; $205.77 was Scratch & Dent),
  35W adapter Adorama $69 -> $89 (JSON-LD InStock, UPC
  194253299738, promo ended), MDR-MV1 Crutchfield $314.34 ->
  $328 (JSON-LD $328 InStock; $418 minus $90).
- Feed rows proven wrong: Focus Camera MDR-M1 $268 (live OG
  $198.00 — feed picked up the struck-through was-price); Kohl's
  Echo Show 8 $199.99 (live JSON-LD $99.99, OutOfStock; $199.99
  is list price); Fleet Feet Forerunner 265 $449.99 (live OG
  $299.99; $449.99 is list price); Silarius BT10 $441.99 (URL /
  title is the 1-pack BT10W-1-PK, not the pinned 2-pack; the
  $749.99 2-pack row stays); House of Scuba Descent $1,099.99
  (title is the Descent Mk3i, a different model); JCPenney Dell
  Pro 32 $639.00 (bundle with cables, not the standalone
  monitor); Macy's PS5 Pro $1,941.99 (live JSON-LD $1,975.99,
  marketplace-fulfilled — "Orders will not ship in Macy's
  packaging"); Macy's Portal $299.99 (live JSON-LD $249.99);
  Macy's Pulse Elite $199.00 (live JSON-LD $0.00, OutOfStock).
  Comandato PartyBox 330 $572.09: comandato.com added to
  BLOCKED_HOSTS (Ecuador, Spanish-language store; live JSON-LD
  $573.09). Unverified: Alienware 16 Aurora Dell $1,749.99 ->
  $2,649.99 is config churn (two Dell URLs, different configs —
  the $900 swing flipped back from yesterday); Watch7 Tecisoft
  $271.21 -> $455.16 (obscure merchant); all 5 Walmart moves
  (bot wall, not re-attempted); Drtechpr rows x3 (Boombox 4
  $449.00, Beats Solo 4 $199.00, AirPods 5 $149.99 — unverified
  Shopify storefront, suspected-only); Fenix 9
  Outdoorsportsexpress $949.99 -> $899.99 (obscure merchant);
  Switch 2 Pro Controller ShopMyExchange $89.95 -> $39.95
  (page returns no price in text; far below the $84.99 list);
  WF-1000XM6 BuyDig $298 -> $248 (no price in page text);
  Buds4 Pro Target $259.99 -> $219.99 (Target bot-check, not
  re-attempted); Z Flip8 NFM $934.99 -> $974.99 (no price in
  page text); HSTN Oakleysi $449 -> $479 (feed churn, $399/$479
  rotation); Space A40 Soundcore $99.99 -> $79.99 (page shows
  $99.99; $79.99 not in page text); Space Q45 Soundcore $149.99
  -> $139.99 (page now redirects to the new Space 2 at $129.99 —
  Q45 superseded, row likely stale); Pop Keys Dell $89.99 ->
  $99.99 (Dell URL redirects to a generic accessories page).
- Builder: +9 KNOWN_BAD (see build_snapshot.py 2026-11-28
  block). +1 BLOCKED_HOSTS: comandato.com (Ecuador). No
  CARRIED additions.
- Rotation: Apple patrol — Apple-direct rows 19 -> 18.
  Confirmed delistings at apple.com: iPhone 17 Pro Max (URL
  redirects to the iPhone 18 Pro page; first noted 2026-11-21)
  and AirPods 4 ANC (MXP93LL/A redirects to the AirPods 5 page
  — superseded by AirPods 5 at $129). Pencil Pro still listed
  at $129.00 InStock at apple.com — the feed drop is churn. New
  Apple rows in the feed: iMac M6 24" Blue $1,499, Studio
  Display XDR $3,299. MX Master 4 retailer hunt stays PAUSED
  (user-nodded 2026-11-18). MacBook Pro 14 M6 UPC 195951080291
  already verified in the catalog (2026-11-07, commit 2577c605)
  — resolved, not pending.
- Watch items: Macy's PS5 Pro page lists UPC 711719024538 for
  the PS5 Pro — a second source for the pending PS5 Pro UPC
  candidate (decision still awaits user nod; no catalog change
  made). Silarius Buds3 FE $195.99 stale row persists in the
  site union (identified stream has no expiry); NFM Studio
  Display two-SKU confusion stands; Bose Lifestyle Ultra $899 /
  $1,099 rows standing (config unresolved); Switch 2 carrying
  case no rows (sold out); MacBook Neo zero offers; Quest 3S
  256GB Prosimhq $381.99 is an unverified Shopify storefront —
  suspected-only.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 156 — 2026-11-29: Daily refresh — 50 moves, 34 page-confirmed (26 cuts, 8 rises), ranking unchanged (194)

- Meta sweep: first pass stalled at 520/600 — 8 consecutive
  180 s CLI timeouts (indices 520–527), child processes blocked
  in unix_stream_read_generic on unnamed Unix sockets; direct
  CLI calls for the same queries in fresh sessions finished in
  ~2–3 s. Killed the sweep (SIGTERM), deleted the one 0-byte raw
  file (gopro-lit-hero-4k60-black), re-ran sweep.py in a fresh
  session: 80 new, 520 already present, 0 failed, 600/600 OK
  (11,995 raw listings). Lesson: if the sweep stalls again, kill
  and re-run in a fresh session, deleting 0-byte raw files first
  (the sweep skips existing files, so a 0-byte file would poison
  the snapshot). Identified collection: full clean run, 82
  offers, 71 models, 3 skips — identical counts to 2026-11-28.
  Snapshot: 2,491 offers, 518 models with quotes (prev 2,508 /
  517). Excluded: title-mismatch 6,310; non-US/blocked 2,422;
  known-bad 142; marketplace 258; prev-median-sanity 56.
  Corrected diff (after three KNOWN_BAD rebuilds): 50 moves, 317
  new quotes, 340 disappeared. Identified: 4 moves (HyperX OMEN
  OLED 27Q $399.99 -> $499.99; Tab A11+ Datavision $219.99 ->
  $234.99; Ultra Open Earbuds 2nd Gen Beach Camera $289 ->
  $279; Xtreme 4 Rock & Soul $279.95 -> $269.95), 0 new, 0 gone;
  offers 82, models 71. Site rebuilt (603 pages): 2,685 offers,
  211 matched, 194 ranked, 536 models with offers. Tests 57
  pass.
- Page-confirmed cuts (26 rows): HP OMEN Transcend 32
  $1,299.99 -> $599.99 at HP and at HyperX (JSON-LD InStock,
  two-source confirmation); JBL Authentics 300 $499.95 ->
  $279.95 (Urban Outfitters, OG InStock); Bose QC Headphones
  2nd Gen $359 -> $219 (Crutchfield, Save $140); Kindle
  Colorsoft $289.99 -> $169.99 (Target, JSON-LD InStock); GoPro
  LIT Hero $269.99 -> $169.99 (BrandsMart, JSON-LD InStock,
  CHDHF-132-AT); Oura Ring 5 Size 8 Silver $399 -> $299
  (Target, JSON-LD InStock); Sony WH-CH720N $178 -> $99.99
  (Focus Camera, 43% off); Sony ULT Tower 10 $799.99 -> $749.99
  (Best Buy, Cyber Deal, JSON-LD InStock); JBL Vibe Beam 2
  $64.95 -> $39.95 (Nordstrom, JSON-LD InStock); Oakley Meta
  HSTN Clear $479 -> $399 (Lensabl, variants table: Clear $399
  / Transitions $479 — feed variant rotation); Sony ULT FIELD 3
  $144.95 -> $129.99 (Sony direct, carried, patrol-verified);
  JBL PartyBox Encore Essential 2 $329.99 -> $199.99 (T-Mobile,
  live browser); Sony WH1000XM4C $248 -> $198 (BuyDig, live
  browser); Logitech G502 X $99.99 -> $49.99 (Electronic
  Express, live browser, In Stock); Bose Sport Open Earbuds
  $199 -> $189 at Beach Camera and at BuyDig (OG InStock);
  JBL Xtreme 4 $279.95 -> $269.95 (Rock & Soul); Logitech G Pro
  X Superlight 2C $161.49 -> $153.99 (Best Buy, Model
  910-007518, JSON-LD InStock); HP OMEN 27QS G2 $229.99 ->
  $224.00 (Best Buy, JSON-LD InStock); HyperX Cloud III
  Black-Red $67.11 -> $57.99 (HyperX variants table: Black-Red
  $57.99 is the correct variant price); HyperX QuadCast 2 S
  $149.99 -> $145.00 (HP, Cyber Monday DOORBUSTER, JSON-LD
  InStock). Price confirmed with stock caveats: DJI Osmo Pocket
  3 $439 -> $373 (Samy's, live browser, Temporarily Out of
  Stock, $66 rebate expires 11/30/2026); Logitech Pro X3
  $249.99 -> $209.99 (NFM, JSON-LD OutOfStock); Razer Viper V3
  Pro $119.99 -> $99.99 (P.C. Richard, JSON-LD OutOfStock);
  Sony WH-CH520 $69.95 -> $57.98 (P.C. Richard, JSON-LD
  OutOfStock).
- Page-confirmed rises (8): Razer Leviathan V2 $99.99 ->
  $249.99 (NFM, back to list; "In Stock in Omaha Store Only 3
  Left!" but also "Not Currently Available (PB001)"); iPhone 17
  Pro Max $1,099.99 -> $1,149.99 (Best Buy, carrier-activation
  price — activation discount shrank $100 -> $50 off the
  $1,199.99 comp; unlocked "connect later" $1,049.99);
  Soundcore Space A40 $79.99 -> $99.99 (page shows $99.99 "Sale
  Sold out" — back to list AND sold out); Shokz OpenDots Air
  $69.99 -> $89.99 (NFM, JSON-LD InStock); Razer Basilisk V3 X
  $40.99 -> $59.98 (NFM, JSON-LD InStock); ASUS ROG Strix Scope
  II 96 Wireless $113.99 -> $129.99 feed, $131.99 live (black
  and white, rog.asus.com JSON-LD InStock); Razer Kraken V4
  $149.99 -> $159.99 (Best Buy, Sold by Best Buy, Save $20 off
  $179.99). Lenovo Legion Pro 7 $3,099.99 -> $3,230.13 (Lenovo
  page confirms $3,230.13, JSON-LD InStock — configurator price,
  config churn, not a clean move). HyperX Cloud III Black
  $67.11 -> $69.99 (variants table confirms $69.99 is the Black
  price; the $57.99 feed row was Black-Red).
- Feed rows proven wrong (+37 KNOWN_BAD, see
  build_snapshot.py 2026-11-29 blocks; known-bad exclusions 104
  -> 142): Walt's JBL Bar 1300X MK2 $1,349.90 and Bar 1000 MK2
  $1,239.99 (3-yr Amber warranty bundles, not standalone —
  live standalone $1,199.95 / $939.99, so the Bar 1300X
  "$1,349.90 -> $1,199.95" and Bar 500 "$449.95 -> $399.95"
  diff moves are feed artifacts, not real cuts); Walt's Bar 500
  $449.95 (BAR-500-MK2 page, different model); Abt BlackShark
  V3 Pro $219.99 (Xbox variant RZ04-05400300-R3U1; catalog pins
  PC RZ04-05400100-R3U1; live page $249.99 anyway); Macy's
  Lifestyle Ultra $1,998.00, Smart Ultra $999.00, TV Speaker
  $299.00 (marketplace — "Orders will not ship in Macy's
  packaging"; live JSON-LD $1,798 / $679 / $259); Macy's QC
  Ultra Earbuds 2nd Gen $299.00 (Plum colorway, Adorama
  marketplace; live JSON-LD $253.09); Summit Racing Fenix 8
  Solar $1,071.99 (51mm case, part 010-02907-21, not the pinned
  47mm Carbon Gray); Best Buy Moto G Stylus $472.60 (PANTONE
  Surf the Web colorway, marketplace seller SpaceBound, Inc.)
  and $512.37 (marketplace seller antonline; Best Buy's own
  price on the page is $199.99); ASUS ZenWiFi BT8 $699.99 and
  $849.99 (same ma1b4t 3-pack BT8(W-3-PK) page, not the pinned
  2-pack); B&H Mac Studio M5 Max $3,799.00 (64GB/1TB config;
  catalog pins 36GB/512GB); Best Buy Huntsman V3 Pro $249.99
  (marketplace seller SPA LLC); Logitech Zone Vibe 100 $99.99
  (list price; live "Special Pricing" $75.99); Bloomingdale's
  LinkBuds Fit $228.00 (third-party seller); Best Buy Galaxy
  Buds3 Pro $179.97 (marketplace seller Reliant Cellular Inc.);
  Shokz OpenRun $89.95 (Blue variant; Grey Standard still
  $77.95); BrandsMart OmniBook 3 $799.99 (different config
  D3MZ5UA#ABA, Ryzen 3, 8GB/512GB); ASUS ROG Strix Scope II 96
  RX $179.99 (live OG $113.99, Out of Stock); P.C. Richard
  BlackWidow V4 X $89.99 (Minecraft Edition URL, not the
  standard Green Switch); Corsair K70 CORE TKL $69.99 (K70 CORE
  TKL WIRELESS Revival Series CH-914901E-NA-RV, not the pinned
  wired CH-911911E-NA); B&H OmniBook 3 $429.00 / $519.00 /
  $699.00 (hz0488nr / hz0588nr / hz0288nr configs, not the
  pinned hz0788dx); HyperX Cloud III Black $57.99 (Black-Red
  variant — variants table: Black $69.99, Black-Red $57.99);
  Best Buy Superlight 2 $153.99 (URL is the Superlight 2C
  product page, Model 910-007518); Crutchfield Bose Smart Ultra
  $679.00 (live browser: $749.00, was $999.00, save $250.00);
  Crutchfield Garmin Edge 850 $599.99 (live browser: $499.99,
  was $599.99, sale $100 off); Crutchfield HW-Q990H $1,423.09
  (live browser: Open Box price; new stock $1,497.99); Dell Pop
  Keys Cosmos $89.99 (live browser: $99.99, MPN 920-011233
  confirmed); Walmart Xbox Series X $1,249.00 (live browser:
  marketplace seller BTP Beauty), $1,298.00 (PrimeGear Tech;
  the listing is the Digital Edition, white, not the pinned
  black disc version), $1,348.00 (VoltHeavenAMZ) — no Walmart
  itself among the seller options on any of the three listings;
  Walmart Momentum TW4 $249.95 (live browser: marketplace
  seller Buy Top Tech); Walmart HyperX QuadCast 2 $118.49 (live
  browser: marketplace seller IOT Warehouse, Fulfilled by
  Walmart; Walmart's own $109.99 offer is Not Available / OOS).
  CARRIED: Sony ULT FIELD 3 $129.99 (feed $144.95 row points at
  a Sony blog URL; live Sony page SRSULT30/B $129.99 sale, list
  $209.99, InStock).
- Unverified: Oura Ring 5 Walmart $299 -> $399 (marketplace
  churn suspected — every other Walmart row checked today
  proved marketplace; seller not checked); HP OmniBook 3 @ HP
  $519.99 -> $499.99 (config churn — HP rows include $879.99 /
  $1,179.99 configs); Surface Laptop 13 2025 @ Walmart
  $1,149.99 -> $1,129.99 (Walmart bot wall for text fetch; not
  in the live-browser batch); sub-$5 moves (TUF M3 Gen II
  $24.99 -> $29.99, Elite Series 2 Core White $149.99 ->
  $144.99, Cloud III S $94.99 -> $99.69, 8BitDo SN30 Pro $34.99
  -> $32.99, Edge 840 $358 -> $359, TUF VG27AQ3A $166 ->
  $166.91, Xbox Stereo Headset Macy's $87.11 -> $87.47, Alarmo
  $86.19 -> $86.21, Fire TV Stick 4K Max $65.72 -> $65.71).
  New quote Ballersclubkickz Xbox Series X $790.00 — unverified
  Shopify storefront, suspected-only.
- Rotation: Sony patrol (live browser, 10:59–11:09 PT) — all 55
  Sony catalog models checked at electronics.sony.com /
  PlayStation Direct; 49 in stock, 6 not (DualSense White, PS5
  Pro, PS5 Slim Digital 825GB, PS5 Slim 1TB, PULSE Elite,
  WF-C700N). No delistings/redirects, no blocks. Changes vs the
  2026-11-24 patrol: DualSense White $54 sale ended -> $74.00
  and now Currently Unavailable at PlayStation Direct (no new
  UPC evidence — price/stock signal only); ULT FIELD 5 $189.99
  -> $179.99 sale (list $349.99); ULT FIELD 3 live $129.99 sale
  (list $209.99), unchanged vs 2026-11-24, but Meta feed still
  $144.95 (stale); PULSE Elite now shows $109 sale (list $149)
  but still Currently Unavailable. Unchanged: WH-1000XM5 $198,
  WH-1000XM6 $348, WF-1000XM6 $248, ULT FIELD 7 $349.99, BRAVIA
  Bar 9 $1,399.99 sale; PS5 Pro $899 / PS5 Slim Digital $599 /
  PS5 Slim 1TB $649 still Currently Unavailable; WF-C700N
  $119.99 still out of stock. Sony Electronics "Cyber Monday
  Sale — up to 55% off" (no end date shown); PlayStation Direct
  deal end dates — DualSense controllers 12/07/2026, DualSense
  Edge 12/14/2026, PULSE headsets + Access Controller
  11/15–12/21/2026, 27" Gaming Monitor 12/31/2026. PS Direct
  repeatedly showed a "session timed out, sign in again" dialog;
  it did not block verification and no sign-in was used. Next
  patrol: Nintendo. MX Master 4 retailer hunt stays PAUSED
  (user-nodded 2026-11-18). MacBook Pro 14 M6 UPC 195951080291
  already verified in the catalog (2026-11-07, commit 2577c605)
  — resolved, not pending.
- Watch items: Macy's PS5 Pro page lists UPC 711719024538 for
  the PS5 Pro — a second source for the pending PS5 Pro UPC
  candidate (decision still awaits user nod; no catalog change
  made). Silarius Buds3 FE $195.99 stale row persists in the
  site union (identified stream has no expiry); NFM Studio
  Display two-SKU confusion stands; Bose Lifestyle Ultra $899 /
  $1,099 rows standing (config unresolved); Switch 2 carrying
  case no rows (sold out); MacBook Neo zero offers; Quest 3S
  256GB Prosimhq $381.99 is an unverified Shopify storefront —
  suspected-only. Xbox Series X now has no seller-direct Walmart
  row at all (all four Walmart rows proved marketplace);
  Ballersclubkickz $790.00 is a new unverified storefront row.
  Samy's Pocket 3 $373 is Temporarily Out of Stock (rebate
  expires 11/30/2026).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 157 — 2026-11-30: Three Cyber Monday hand rows added (user-nodded), matched 211 → 214, ranking stays 194

- User approved "三行都加" 2026-11-30 06:26 PT. Add-time live
  re-verification 06:26–06:28 PT: Focus Camera WH-CH720N Shopify
  JSON re-fetched ($99.99, available true, barcode matches);
  Sony pages live-browser verified (text fetch 403s on both).
- Rows: ULT FIELD 3 Sony direct $129.99 (list $209.99, Add to
  Cart enabled; real URL /p/srsult30-b — unhyphenated slug 404s;
  feed row's blog URL already KNOWN_BAD); ULT FIELD 5 Sony direct
  $189.99 (list $349.99 — patrol said $179.99, live price $10
  higher, live price written per add-time rule); WH-CH720N Focus
  Camera $99.99 (variant 42152086634544, SKU WHCH720NB).
- Correction delivered first: the 2026-11-29 week-ahead message
  wrongly said all Cyber Monday drops were on unverified models.
  A queued draft claiming ranking 194 → 196 was also wrong and
  was not delivered — all three models were already ranked, so
  ranking stays 194; matched 211 → 214, total 2,685 → 2,686.
- Hand file 139 → 140 entries (40 insertions, 0 deletions).
  Snapshot rebuilt, site rebuilt (603 pages), tests 57 passed.
  DECISIONS 092. No catalog identifier changes, no models added,
  no Amazon touch, no spending.

## 158 — 2026-11-30: Daily refresh — 53 moves, 33 page-confirmed (11 cuts, 22 rises), ranking unchanged (194)

- Meta sweep: first pass SIGTERM'd at 363/600 after ~21 min
  (runtime kill, no CLI failures, no FAIL lines); deleted the
  one 0-byte raw file (logitech-g515-lightspeed-tkl-tactile),
  re-ran sweep.py in a fresh session: 237 new, 363 already
  present, 0 failed, 600/600 OK (11,995 raw listings). Lesson
  (same as 2026-11-28): a long sweep can be killed by the
  runtime around 21 min — the resume pass is the recovery, and
  0-byte raw files must be deleted first. Identified collection:
  full clean run, 81 offers, 70 models, 4 skips (new: Razer
  Kraken V4 Pro @ Beach Camera product JSON 404s; the other 3
  are the same as 2026-11-29). Snapshot: 2,441 offers, 512
  models with offers (prev 2,491 / 518). Excluded:
  title-mismatch 6,372; non-US/blocked 2,432; known-bad 164;
  marketplace 254; prev-median-sanity 52; price-sanity 2.
  Corrected diff (after three KNOWN_BAD rebuilds): 53 moves, 345
  new quotes, 374 disappeared. Identified: 0 moves, 0 new, 1
  gone (Kraken V4 Pro Beach Camera); offers 81, models 70. Site
  rebuilt (603 pages): 2,638 offers, 214 matched, 194 ranked,
  534 models with offers. Tests 57 pass.
- Page-confirmed cuts (11): Sony WF-1000XM5 $329.95 -> $178.99
  (P.C. Richard, JSON-LD OutOfStock); Samsung Smart Monitor
  M70F 43 $514.99 -> $411.99 (Target, JSON-LD InStock) and
  $499.99 -> $399.99 (Beach Camera, sold by Beach Camera);
  Garmin Venu 4 $549.99 -> $449.99 (Fleet Feet, catalog
  $449.99 sale / $549.99 list, exact variant 42473188589627);
  iPhone 17 Pro Max $1,149.99 -> $1,099.99 (Best Buy, unlocked
  "connect later"; carrier-activated $999.99); HP 920 mouse
  $114.99 -> $64.99 (HP direct, InStock); Soundcore Liberty 4
  NC $99.99 -> $69.99 (carried black variant 42843160608958,
  was $99.99, InStock — the feed's $79.99 row is Clear White);
  Razer Kraken V4 $149.99 -> $129.00 (NFM, JSON-LD InStock);
  Bose SoundLink Micro 2nd Gen $99.99 -> $79.99 (HSN, price
  confirmed but sold out); Anker Nano Charger 70W $39.99 ->
  $25.99 (Anker, price confirmed, "Sale Sold out" text);
  GoPro Hero13 $666.41 -> $626.84 (Tecisoft, in stock; part
  CHDHX-131-TH — the -TH suffix is unchecked, watch item).
- Page-confirmed rises (22): JBL PartyBox Club 120 $279.95 ->
  $449.99 (Downey Camera, Club 120 variant, InStock);
  Technics AZ100 $150.00 -> $299.95 (ListenUp, in stock);
  GoPro LIT Hero $169.99 -> $269.99 (BrandsMart, back to list,
  InStock, CHDHF-132-AT) and $169.99 -> $197.00 (B&H, Holiday
  Savings $72.99, was $269.99); Samsung Smart Monitor M70F 32
  $299.99 -> $399.99 (Samsung, JSON-LD InStock); Sony BRAVIA
  Bar 9 $1,398 -> $1,498 (Audio Advice, JSON-LD InStock); Sony
  ULT Tower 9 $648 -> $748 (Crutchfield, InStock, ships free);
  Oakley Meta HSTN $359.20 -> $449.00 (Bigdogtackle, PRIZM
  BLACK / DEEP WATER variant); Razer BlackWidow V4 75 $129.99
  -> $199.99 (Abt, JSON-LD InStock); HyperX Cloud Alpha
  Wireless $44.99 -> $108.99 (HyperX, Black-Red variant
  42135502422173 — yesterday's $44.99 was not this variant);
  Anker Prime Power Bank 20K $119.99 -> $179.99 (Anker, price
  confirmed; page text "Sold out" vs OG InStock conflict);
  Shokz OpenDots 2 $139.95 -> $199.95 (Confluence Running);
  Pixel 10 Pro $699.99 -> $749.99 (Best Buy, AT&T Activate
  Today; $20.83/mo x 36 is financing, full price $1,049.99;
  unlocked "connect later" not shown on this SKU); Samsung
  Buds4 Pro $219.99 -> $259.99 (Target, JSON-LD InStock);
  Razer Huntsman V3 Pro $149.99 -> $184.99 (NFM, JSON-LD
  InStock); Logitech G309 $59.99 -> $89.99 (Logitech direct,
  InStock — Abt still shows $59.99 rebate price); Shokz
  OpenRun Air 2 $99.95 -> $129.95 (Confluence Running);
  Corsair K65 Pro Mini $79.99 -> $99.99 (Best Buy, Sold by
  Best Buy, InStock); Sony MDR-7506 $99.99 -> $114.99
  (Glazer's Camera, InStock); Sony LinkBuds Open $228.00 ->
  $239.99 (Beach Camera, sold by Beach Camera); Soundcore
  Space Q45 $139.99 -> $149.99 (Soundcore, price confirmed,
  SOLD OUT); Logitech MX Mechanical $136.89 -> $142.99
  (Ultimate Ears, special pricing, was $179.99, InStock).
- Unverified (2, sign-in gates, no workaround attempted):
  Razer Wolverine V3 Pro $179 -> $299 (ShopMyExchange, "Log in
  for Exchange pricing"); Oakley Meta HSTN $479 -> $449
  (Oakley SI, members-only pricing, no price for signed-out
  visitors). Sub-$5 moves (Z Flip8 $974.99 -> $969.99 at NFM,
  MX Vertical $90.12 -> $93.99 at Walmart, Cloud III Black
  $69.99 -> $67.11 at HyperX, Venu 4 $601.17 -> $598.50 at
  Gemsjewellers, Joy-Con 2 Charging Grip $39.88 -> $37.50 at
  Walmart, MDR-MV1 $458 -> $456 at Kmraudio, Stealth Pro II
  $244.99 -> $246.99 at NFM, MDR-MV1 $329.99 -> $328 at B&H,
  WH-CH720N $179.95 -> $178 at P.C. Richard, Kraken V4 X $48.99
  -> $48 at NFM, Switch 2 Pro Controller $74.12 -> $73.70,
  Alarmo $86.21 -> $85.82 and Switch Pro Controller $57.99 ->
  $57.66 at Playpeak, WF-C710N $80.34 -> $80.59 at Target,
  QuadCast 2 $119 -> $118.87 at HP, Echo Show 8 $156.55 ->
  $156.63 and Fitbit Inspire 3 $94.40 -> $94.36 and WH-1000XM4C
  $230.79 -> $230.75 at Best Buy).
- Feed rows proven wrong (+36 KNOWN_BAD, see
  build_snapshot.py 2026-11-30 blocks; known-bad exclusions 124
  -> 164): all five Walmart rows are marketplace sellers (HP
  920 sold by HP; Surface Laptop 13 by antonline, Platinum not
  Ocean; Alarmo by Gamechest, Multicolor; Legion Go 2 by
  GreatDeals Electronics; Xbox Stereo Headset by TechEase, 20th
  Anniversary SE); Lenovo Legion Pro 7 $4,419.99 (configurator,
  live starting price $3,139.96); Sonos Era 100 $358.00
  (2-speaker pair); Walt's Bar 500 $474.99 (BNDL warranty
  bundle); Technics AZ100 $299.99 (live $149.99 OOS); Focus
  Camera XM5 $328.00 (Silver variant); MusicArts MDR-MV1
  $399.99 (live $329.99); Target Anker Docking Station $299.99
  (live $239.99 sale); Keychron K2 HE $159.99 (Resin Edition
  K2H-F1R); Abt G309 $89.99 (live $59.99 rebate); Macy's
  Colorsoft $279.99 (live $259.99) and $289.99 (second listing,
  marketplace-fulfillment note); HyperX Cloud III Black-Red
  $67.11 (White variant); Adorama Bose TV Speaker $264.99
  (wall-mount kit) and $299.99 (universal-mounts bundle); HP
  OmniBook 3 $519.99 (hz0188nr), $879.99 (hz0388nr), $1,179.99
  (hz0688nr) and B&H $399.00 (hz0488nr); Corsair Scimitar
  $59.99 (Revival Series -RV); Target Xbox controller $56.27
  (Beach Camera via Target Plus); Westenditstore Pro X TKL
  $226.56 (White variant); T-Mobile Clip 5 $49.99 (live $79.99);
  ASUS Scope II 96 $96.00 (live $131.99, both colors); Crutchfield
  MDR-MV1 $298.62 (live new $328.00); Samy's Pocket 3 $439.00
  (live payable $373.00, rebate expires 11/30/2026 — the carry
  and this KNOWN_BAD entry must be removed 2026-12-01);
  Soundcore Liberty 4 NC $79.99 (Clear White variant); NFM Tab
  S10 Lite $394.99 (live $294.99); NFM Wolverine V3 Pro $166.99
  (live $132.99); Kits HSTN $449.00 (black-polarized, not
  clear); Electronics Expo Tour One M3 $199.95 (Blue variant).
  CARRIED: Soundcore Liberty 4 NC black $69.99; Electronics
  Expo Tour One M3 black $149.95 (was $199.95 Blue row); Samy's
  Pocket 3 $373.00 (rebate still active today).
- Rotation: Nintendo patrol (live browser, 10:58–11:09 PT) —
  all 18 Nintendo catalog models checked at nintendo.com/us/
  store; no price changes vs the 2026-11-29 feed (all 12 feed
  prices match). 14 in stock (OLED White/Neon $399.99, Switch
  Lite Turquoise $229.99, Switch 2 $499.99, Switch 2 Pro
  Controller $89.99, Joy-Con 2 pair $99.99, Joy-Con pair $89.99,
  Switch Neon $339.99, Switch Pro Controller $79.99, Switch 2
  Camera $54.99, Switch 2 Dock Set $124.99, Joy-Con 2 Charging
  Grip $39.99, Alarmo $109.99, Joy-Con 2 Wheel Set $24.99);
  N64 Controller $54.99 and Switch 2 GameCube Controller $69.99
  listed but NSO sign-in gated (stock unverifiable without
  sign-in); Switch 2 Carrying Case has no live plain listing
  (only the Zelda 40th Anniversary Edition, $39.99, SOLD OUT)
  and All-in-One Carrying Case has no listing at all; Alarmo
  lists red only, no black variant found. Promos: no Cyber
  Monday banner; Switch 2 + Mario Kart World Bundle $499.99
  (was $549.99) "on sale for Black Friday!", no end date;
  Adventure Awaits Sale ends 12/2 11:59 p.m. PT (digital games
  only). Next patrol: Apple. MX Master 4 retailer hunt stays
  PAUSED (user-nodded 2026-11-18). MacBook Pro 14 M6 UPC
  195951080291 already verified in the catalog (2026-11-07) —
  resolved, not pending.
- Watch items: REMOVE the Samy's Pocket 3 $373.00 carry and the
  Samys $439.00 KNOWN_BAD entry on 2026-12-01 (rebate ends
  11/30); Macy's Colorsoft rows carry the "will not ship in
  Macy's packaging" note — seller determination still pending
  if the feed returns a Macy's Colorsoft row; Best Buy OmniBook
  3 $851.49 (Snapdragon X1 config) still unverified as a config;
  Apple Watch Ultra 3 $9.99 at Thinlinesanctuary is a junk row
  (suspected-only); Silarius Buds3 FE $195.99 stale row persists
  in the site union (identified stream has no expiry); NFM
  Studio Display two-SKU confusion stands; Bose Lifestyle Ultra
  $899 / $1,099 rows standing (config unresolved); Switch 2
  carrying cases no rows (sold out / delisted); MacBook Neo zero
  offers; Quest 3S 256GB Prosimhq $381.99 is an unverified
  Shopify storefront — suspected-only; Ballersclubkickz Xbox
  Series X $790.00 is a new unverified storefront row; Kraken
  V4 Pro Beach Camera product JSON 404s (delisted or renamed —
  identified stream lost the row); Tecisoft Hero13 part
  CHDHX-131-TH (-TH suffix unchecked for US-market fit).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 159 — 2026-11-30: M70F B&H row added (matched 214 → 215); Liberty 4 NC held — $69.99 promo ended

- User approved "两行都加" 2026-11-30 18:59 PT. Add-time
  re-check 19:00 PT: B&H M70F 43" confirmed live ($399.99,
  In Stock, UPC on page, Add to Cart) — row written.
- Liberty 4 NC $69.99 did NOT survive re-check: rendered page
  now $99.99 with "Sale Sold out", Shopify JSON also $99.99 —
  promo ended between the 13:15 PT probe and add time. Row held
  per the Bose Smart Ultra precedent (promo ended → do not add
  at list price); model stays unranked, re-probe later.
- Snapshot rebuilt: matched 214 → 215, ranking 194, total
  2,638. Site rebuilt (603 pages), tests 57 passed.
  DECISIONS 093. No catalog identifier changes, no models added,
  no Amazon touch, no spending.

## 160 — 2026-12-01: Daily refresh — 192 moves, Cyber Monday promo wave ends, ranking unchanged (194)

- Meta sweep: 600/600 calls OK, 0 failed (11,987 raw listings).
  Interrupted by a runtime restart at 428/600 (8 CLI timeouts,
  180 s each); the resume pass fetched the remaining 171, 0
  failed. One raw file (logitech-brio-500-graphite) was empty —
  the restart killed its CLI call mid-write while the file
  already existed, so the resume skipped it; re-fetched by hand
  (20 listings). Identified stream: 70 models, 81 offers,
  4 skipped (Beach Camera Kraken V4 Pro product JSON 404s —
  same as 11-30 watch item; Silarius Buds3 FE title is a "Pack
  of 10" bundle; Heart Rate Monitors USA Vivoactive 6 404;
  Datavision Tab S10 FE+ 404).
- Snapshot: 2,469 offers, 512 models with quotes (prev 2,441 /
  512). 192 price moves: 29 cuts, 163 rises; 358 new quotes,
  338 disappeared. Exclusions: title-mismatch 6,286, known-bad
  144, non-us/blocked 2,504, marketplace 257, prev-median-sanity
  51, price-sanity 0 (after rebuild). The rises are the Cyber
  Monday promo wave ending (biggest: ROG Strix G16 Walmart
  $2,109.97 → $2,519.97, LG C6 RC Willey $1,399.99 → $1,699.99,
  Sonos Arc Ultra Bloomingdale's $849 → $1,099, S90H Abt /
  Thebigscreenstore $1,397.99–$1,399 → $1,597.99–$1,599, Bose
  Lifestyle Ultra QVC $899.98 → $1,099, PS5 Pro Macy's
  $1,790.99 → $1,984.99, Legion 5a Lenovo $1,559.96 →
  $1,749.99).
- Page-confirmed cuts: JBL Xtreme 4 $379.95 → $269.95
  (Electronics Expo, Black $269.95 in stock; the feed URL's
  variant ID is Blue, Black is 43797157609647, same price),
  Logitech G309 $89.99 → $59.99 (Logitech direct, Black, in
  stock), Bose Smart Soundbar 600 $399 → $369 (Beach Camera,
  in stock; BuyDig also $369, not page-checked). Page-confirmed
  rises: Mac Studio M5 Max 36GB/512GB $2,299 → $2,449 (B&H,
  MHL64LL/A, list $2,499 less $50 holiday coupon, in stock),
  Technics AZ100 $149.99 → $299.99 (Best Buy, EAH-AZ100-K,
  in stock). Bose Smart Ultra $629 → $599 NOT confirmed —
  bose.com text fetch carries no price; feed-reported only.
- Falsified by page checks (+18 KNOWN_BAD, two rebuilds):
  B&H Studio Display $1,999 is MFEW4LL/A tilt-and-height
  (UPC 195950528794; configurator: tilt-only $1,599) — the
  "+$500 rise" was the wrong config at a new price (was
  $1,799, already KNOWN_BAD); NFM Beats Solo 4 page JSON-LD
  $199.95, not $99.95; BuyDig U4025QW page $1,599.00, not
  $1,549; RC Willey S90H 65 page JSON-LD $1,599.99, not
  $1,899.99 (real move $1,399.99 → $1,599.99, but the feed
  never returned the $1,599.99 row); HyperX Cloud Alpha
  Wireless $59.99 sits on the WIRED Cloud Alpha page (variant
  41031691239581; wireless Black-Red is $108.99 live); Bose
  Smart Ultra $899 row points at the Lifestyle Ultra page
  (LSULT-SOUNDBAR); Walmart ULT Tower Max $1,498 is
  marketplace seller Datavision Computer Video, not Walmart;
  Walmart Pixel 10a $399.99 is a Restored unit from
  marketplace seller YYWireless, New out of stock; Best Buy
  Pixel 10a $549 row is titled Fog, not pinned Obsidian; Best
  Buy OmniBook 3 $799.99 is sold & shipped by HP Inc
  (marketplace) and shows no 14-hz0xxx model number; B&H
  OmniBook 3 $499 is config 14-hz0288nr and ThinkEdu $599.99
  is 14-hz0188nr, neither the pinned 14-hz0788dx.
- Poisoned prev-median anchors (+7 KNOWN_BAD, first rebuild):
  the 11-30 snapshot held ONLY junk rows for three models,
  whose median dropped every real row today — Watch Ultra 3
  (sole row Thinlinesanctuary $9.99), Cobra Pro (sole row
  Zeroedincontroller $14.99 thumbsticks), Pixel 10a (all five
  rows were phone cases, $18.99–$65.00). Excluding the junk
  rows from the anchor restored: Ultra 3 Mikestechshop $799
  (Apple's own $799 rows never reach the snapshot — the
  /go/product/ URLs carry no title for the builder's check;
  pre-existing gap), Cobra Pro Razer-direct $129.99 Black
  (RZ01-04660100-R3U1), Pixel 10a Walmart $399.99 / Total
  Wireless $449.99 / Best Buy $549 — of which Walmart was
  then falsified (refurb) and Best Buy was Fog, leaving
  Total Wireless $449.99 prepaid as the model's only row.
  Builder gaps noted: (1) dedupe on (merchant, price) keeps
  the shortest URL and collapses colorways at equal price —
  the real Obsidian $549 row lost to the Fog URL; (2) the
  config check does not parse hz-numbers, so wrong-config
  OmniBook 3 rows (hz0288nr/hz0188nr) slipped through; (3)
  the bundle-word filter misses bundle SKUs whose titles say
  "Includes ..." — Quest 3S Best Buy $498 → $379 is a bundle
  SKU switch (Batman bundle → GOLF+ bundle), same bundle as
  Target's standing $297.49 row, not a standalone cut; the
  model's real story is the $296.99 Cyber Monday standalone
  prices at B&H/Meta/Beach Camera ending (rows disappeared,
  now $349+). Pixel 10 Pro Best Buy $749.99 → $699.99 is a
  new Verizon carrier-activated row (AT&T $749.99 unchanged);
  no unlocked row exists in either snapshot.
- Rotation: Apple patrol (live browser, 11:04 PT) — 15 of 18
  Apple-direct rows live at feed prices, all in stock (AirPods
  Pro 3 $249, AirPods 5 $129, MBP M6 $1,999, iPad Air 11 $749,
  AirPods Max 2 $549, Watch S12 42mm $399, Watch Ultra 4 $799,
  Studio Display $1,599, Studio Display XDR $3,299, Pencil Pro
  $129, Pencil USB-C $79, Watch SE3 44mm $279, TV 4K $299,
  HomePod mini 2 $149, HomePod 2 $349, iPhone Air $1,099).
  Delisted: AirPods 4 ANC (MXP93LL/A → "no longer available",
  superseded by AirPods 5), iPhone 17 Pro 256GB (buy page
  redirects to generic buy-iphone, absent from model list;
  NEW since the 11-28 patrol), iPhone 17 Pro Max (404 today,
  not the 11-28 redirect). Successors iPhone 18 Pro / Pro Max
  from $1,199. Next patrol: Sony. MX Master 4 retailer hunt
  stays PAUSED (user-nodded 2026-11-18). MacBook Pro 14 M6 UPC
  resolved (2026-11-07) — not pending.
- Samy's Pocket 3: the -$66 rebate was EXTENDED — live page
  2026-12-01 says "Rebate Expires 12/09/2026", payable still
  $373.00. The planned removal of the $373 carry and the Samys
  $439 KNOWN_BAD entry did NOT happen today; both stay, removal
  moves to 2026-12-10. build_snapshot.py comments and the carry
  title updated to the 12/09 expiry.
- Watch items: Macy's Colorsoft rows carry the "will not ship
  in Macy's packaging" note — seller determination still pending
  if the feed returns a Macy's Colorsoft row; Best Buy OmniBook
  3 $851.49 (Snapdragon X1 config) still unverified as a config
  (no 14-hz0xxx on the page); Apple Watch Ultra 3 $9.99 junk row
  gone from the feed but its $799 Mikestechshop row is an
  unverified Shopify storefront — suspected-only; Silarius
  Buds3 FE $195.99 stale row persists in the site union
  (identified stream has no expiry); NFM Studio Display two-SKU
  confusion stands; Bose Lifestyle Ultra $899 / $1,099 rows
  standing (config unresolved); Switch 2 carrying cases no rows
  (sold out / delisted); MacBook Neo zero offers; Quest 3S
  256GB Prosimhq $381.99 → $499.99 is an unverified Shopify
  storefront row — suspected-only; Ballersclubkickz Xbox
  Series X $790.00 is a new unverified storefront row; Kraken
  V4 Pro Beach Camera product JSON 404s (identified stream lost
  the row); Tecisoft Hero13 part CHDHX-131-TH (-TH suffix
  unchecked for US-market fit); Bose Smart Ultra $629 → $599
  feed-reported only (bose.com text fetch has no price);
  Macy's ULT Tower Max $1,498 row stands (page said
  unavailable 11-22; not re-checked today).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.
## 161 — 2026-12-02: Price history page built (DECISIONS 069/094)

- Built `site/history.html` + 194 per-model history pages
  (SVG chart + per-day table), linked from nav, home, and
  ranked product pages. Coverage 2026-11-07–2026-12-01
  (25 days, 3,656 points), verified rows only; gaps are gaps,
  never zero. Black Friday / Cyber Monday window
  (2026-11-24–2026-12-01) shaded; promo labels only on a dip
  that later returns to its pre-window low (1 pair: Tab S10 FE
  $429 → $399 → $429, Nov 25–26) or a still-open window low
  (42 notes).
- Reconstruction uses the merge rules verbatim (identified
  stream only; Meta rows can never match — 0 of 215 matched
  are meta-catalog) with per-day identifiers from a new git
  timeline (`price_agent/identifier_history.py` +
  `data/identifier_history.json`; regenerate it whenever
  catalog.py gains a verification or a batch — tests fail if
  it goes stale). Without the as-of gate, 104 of 195 models
  would have been backfilled to Nov 7.
- Hand-checked vs raw files: WF-1000XM5 flat Best Buy $199.99
  from Nov 10 (the P.C. Richard $329.95 → $178.99 move is
  Meta-only and correctly absent); ULT FIELD 5 $349.99
  Nov 16–29 → $189.99 Nov 30, no $179.99 point anywhere;
  M70F 43" $499.99 Nov 22–29 → $399.99 Nov 30. Dec 1
  reconstruction equals the merged snapshot exactly (194
  models, 215 offers, 0 diffs).
- Snapshot rebuilt: numbers unchanged (600 models, 2,667
  offers, 215 matched, ranking 194; only `generated_at`
  moved). Site rebuilt 603 → 798 pages. Tests 57 → 66, all
  passing. DECISIONS 094. No catalog changes, no models
  added, no Amazon touch, no spending. Not pushed, not
  deployed — local commit only, for user review.

## 162 — 2026-12-02: Daily refresh — 120 moves, Cyber Monday tail, ranking unchanged (194)

- Meta sweep: 600/600 calls OK, 0 failed (11,993 raw listings).
  Interrupted by a runtime restart at 467/600 (2 CLI timeouts,
  180 s each: razer-blackshark-v3-black, razer-cobra-black);
  the resume pass fetched the remaining 133, 0 failed. One raw
  file (razer-huntsman-v3-pro-mini-black) was empty — the
  restart killed its CLI call mid-write while the file already
  existed, so the resume skipped it; deleted and re-fetched by
  the resume pass. Identified stream: 70 models, 81 offers,
  4 skipped (same 4 as 12-01: Beach Camera Kraken V4 Pro
  product JSON 404s; Silarius Buds3 FE title is a "Pack of
  10" bundle; Heart Rate Monitors USA Vivoactive 6 404;
  Datavision Tab S10 FE+ 404).
- Snapshot: 2,462 offers, 513 models with quotes (prev 2,469 /
  512). 120 price moves: 43 cuts, 77 rises; 428 new quotes,
  435 disappeared; quote pairs 2,295 -> 2,288. Exclusions:
  title-mismatch 6,388, known-bad 160 (+15 today), non-us/
  blocked 2,405, marketplace 262, prev-median-sanity 63
  (after rebuild). The rises are the Cyber Monday promo wave
  ending (biggest confirmed: NFM ULT Tower Max $998 ->
  $1,499.99, Sonos Arc Ultra $849 -> $1,099, Samsung S90H
  $1,399.99 -> $1,599.99, HyperX OMEN 27Q $299.99 -> $499.99
  while out of stock).
- Page-confirmed cuts: Focus Camera WH-1000XM5 $398.00 ->
  $248.00 (identified stream, in stock), Skullcandy Crusher
  ANC 2 $259.99 -> $149.99 (Skullcandy direct, pinned True
  Black variant in stock; the $259.99 was a limited-edition
  colorway price), Logitech G Pro X Superlight 2 DEX $159.99
  -> $149.99 (Logitech direct, in stock), Logitech G Pro X3
  $249.99 -> $209.99 (Best Buy, sold by Best Buy), Razer
  BlackWidow V4 75% $199.99 -> $129.99 (Abt, manufacturer
  rebate ends 12/05/2026), LG C6 65 $1,699.99 -> $1,399.99
  (RC Willey, in stock), NFM Surface Laptop 13 $1,579.00 ->
  $1,198.99 (comp $1,699.99, save $501). Page-confirmed
  rises: HyperX OMEN OLED 27Q $299.99 -> $499.99 (HyperX
  direct; out of stock both days — the $299.99 was a sale
  price on an OOS unit), Sonos Arc Ultra $849 -> $1,099
  (Sonos direct), NFM ULT Tower Max $998 -> $1,499.99,
  Samsung S90H 65 $1,399.99 -> $1,599.99 (Samsung direct, in
  stock), Best Buy WHOOP 5.0 Peak $199 -> $239 (sold by Best
  Buy), Target Turtle Beach Stealth Pro II $249.99 -> $349.99,
  Home Depot Echo Time $99.99 -> $199.99 (list price; the
  $99.99 was the Black Friday deal, comp $199.99).
- Falsified by page checks (+15 KNOWN_BAD, one rebuild):
  Dell XPS 13 $2,199.99 is the configurator's top config
  (Sky, Ultra 7 355/32GB/1TB); the pinned 5960 config is in
  the ~$999-1,249 range — the feed's default config switched,
  not a price move (page header says Sold Out for that
  config, JSON-LD says InStock — availability ambiguous);
  Sonos Era 100 $189 sits on the Era 100 SL page (no-mic
  variant); the real Era 100 is $219, so the "$149 -> $189"
  move is a wrong-variant URL and the real $149 -> $219 move
  never reached the snapshot (feed never returned the real
  page); Best Buy ThinkPad E16 $1,199.99 and $1,299.99 are
  IST Computers marketplace rows (professionally upgraded,
  resealed, seller warranty, not Lenovo's); $1,299.99 is also
  the 1TB config, not the pinned 512GB (catalog pins Ryzen 7
  250 / 512GB / Multi-Touch only); Best Buy Quest 3S $549 is
  EZ Tech marketplace; Best Buy Ray-Ban Skyler $349.99 is
  Fulfillio marketplace; Macy's Music Frame $297.99 is Walts
  TV marketplace ("will not ship in Macy's packaging");
  Macy's PS5 Pro page says $1,820.99, not $1,912.99 (feed
  stale or intraday move — page is authoritative); Fleetfeet
  Garmin rows are wrong across the board (Venu 3S page
  $299.99, Forerunner 965 page $449.99, Venu 4 page shows
  $549.99 struck through with a $449.99 sale price — the feed
  took the list price); Abt S90H $1,397.99 is the 55" price
  on the 65" page (65" is $1,597.99); B&H G515 $79.99 is the
  White GL Linear variant (MPN 920-012537), not the pinned
  Tactile Black (feed title carries no color/switch words —
  builder gap); Fleetfeet Fenix 9 $1,049.99 URL is the Fenix
  13 product; CSO Descent Mk3 $1,299.99 is the 51mm variant
  (per the .js payload: 53758882087222 is 51mm Carbon Gray;
  the pinned 43mm Steel/Fog Gray, 53758882054454, is $899.99
  — builder gap: the feed title carries no size word).
  Voltivaa Xbox Series X $799.99 and Cartsnap04 M70F 43"
  $1,453.64 show their prices on the page but are unverified
  Shopify storefronts (Voltivaa's own listing says "confirm
  disc or all-digital before ordering"; Cartsnap04 says
  "Sale Sold out" while JSON-LD says InStock) — left in the
  snapshot as suspected-only, not counted as confirmed moves,
  per the Ballersclubkickz/Mikestechshop precedent.
- Unverified (page blocked or no price): three Walmart rows
  hit the "Robot or human?" bot check (ROG Strix G16 $2,297,
  Oura Ring 5 $299, Quest 3 512GB $749.99) — left
  feed-reported, no workaround attempted; CDW ThinkPad E16
  $1,153.99 (pinned Ryzen 7/512GB config, but the CDW page
  text carries no price) and NFM HW-Q600F $397.99 (no price
  on the NFM page) are feed-reported only; Fleetfeet Fenix 9
  $999.99 could not be verified — the only page copy is 24
  days stale (crawled 2026-11-08). The long tail of smaller
  >$5 moves (ASUS direct, Anker at Target, Garmin at other
  merchants) was not page-checked and stays feed-reported.
- Rotation: Sony patrol (live browser, 10:54–10:59 PT) — all
  55 Sony catalog models checked at electronics.sony.com /
  PlayStation Direct; no page blocked. Changes vs the
  2026-11-24 patrol: ULT FIELD 7 $349.99 -> $449.99 sale
  (list $499.99), in stock; ULT FIELD 5 $179.99 -> $189.99
  sale (list $349.99), matching the 11-30 hand row;
  WF-C700N $119.99 -> $78.00 sale, still Out Of Stock;
  DualSense White back in stock at $54.00 sale (list $74.00,
  deal 11/15–12/07/2026) on a second PlayStation Direct
  listing — the older plain listing still shows $74.00
  Currently Unavailable; no UPC on the product page, so
  still no new UPC evidence. WH-CH720N $179.99 in stock in
  Black (White out of stock). Unchanged: WH-1000XM5 $198,
  WH-1000XM6 $348, WF-1000XM6 $248, BRAVIA Theatre Bar 9
  $1,399.99 sale, ULT FIELD 3 $129.99 sale, PULSE Elite $109
  sale but Currently Unavailable, PS5 Pro $899 / PS5 Slim
  Digital $599 / PS5 Slim 1TB $649 all Currently
  Unavailable. PlayStation Portal stock not verifiable
  without sign-in ("Sign In to Buy", no stock label). PS
  Direct deal end dates confirmed as before (DualSense
  12/07, Edge 12/14, PULSE/Access 12/21, 27" monitor
  12/31/2026). Next patrol: Nintendo. MX Master 4 retailer
  hunt stays PAUSED (user-nodded 2026-11-18). MacBook Pro 14
  M6 UPC resolved (2026-11-07) — not pending.
- Price history: rebuild added Dec 2 (26 days, 3,850
  points). The Dec 2 reconstruction equals the merged
  snapshot exactly (194 models, 215 offers, 0 diffs). The
  three history tests pinned Dec 1 counts, so they were
  re-pinned to Dec 2 (coverage_end, days 25 -> 26, xm5
  days_with_data 22 -> 23, history_points 3,656 -> 3,850);
  the pinned-day design means each refresh advances them.
  Tests 66 passed.
- Watch items: Samy's Pocket 3 rebate expires 12/09/2026 —
  the $373 carry and the $439 KNOWN_BAD entry stay, removal
  moves to 2026-12-10. Macy's PS5 Pro page still lists UPC
  711719024538 in its features text (second source
  re-confirmed today); the PS5 Pro UPC decision still awaits
  the user nod. Macy's has a second PS5 Pro listing at
  $1,969.99 (ID 29725551), unchecked. NFM Studio Display
  two-SKU confusion stands; Bose Lifestyle Ultra $899 /
  $1,099 rows standing (config unresolved); Switch 2
  carrying cases no rows (sold out / delisted); MacBook Neo
  zero offers. Builder gaps noted: (1) feed titles often
  carry no size/switch/color words, so wrong-variant rows
  slip past the title check (G515 Linear, Descent Mk3 51mm);
  (2) the (merchant, price) dedupe still collapses
  colorways at equal price (pre-existing); (3) the config
  check does not parse hz-numbers (pre-existing).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 163 — 2026-12-03: Daily refresh — 90 moves, 12 page-confirmed, 6 falsified + 1 non-US host blocked, ranking unchanged (194)

- Meta sweep: 600/600 calls OK, 0 failed (11,990 raw listings).
  Interrupted by a runtime restart at 495/600 (5 CLI timeouts,
  180 s each: asus-zenwifi-bt8-2-pack-white,
  asus-zenwifi-bt10-2-pack-white, hyperx-cloud-iii-wireless-black,
  hyperx-alloy-origins-60-black, corsair-k65-pro-mini-black);
  the resume pass fetched the remaining 105, 0 failed. One raw
  file (asus-tuf-gaming-m4-air-black) was empty — deleted and
  re-fetched by hand (20 products). Identified stream: 70 models,
  81 offers, 4 skipped (same 4 as 12-02: Beach Camera Kraken V4
  Pro product JSON 404s; Silarius Buds3 FE title is a "Pack of
  10" bundle; Heart Rate Monitors USA Vivoactive 6 404;
  Datavision Tab S10 FE+ 404).
- Snapshot: 2,485 offers, 517 models with quotes (prev 2,462 /
  513). 90 price moves: 40 cuts, 50 rises; 241 new quotes, 207
  disappeared; quote pairs 2,288 -> 2,322. Exclusions:
  title-mismatch 6,379, known-bad 155 (+6 today), non-us/
  blocked 2,403, marketplace 253, prev-median-sanity 62
  (after rebuild).
- Page-confirmed cuts: QVC Bose Lifestyle Ultra $1,099.00 ->
  $899.98, B&H Mac Studio M5 Max $2,399.00 -> $2,299.00
  (MHL64LL/A, in stock), B&H Beats Solo 4 $199.95 -> $130.00
  (Holiday Savings $70), Best Buy PS5 Slim 1TB $1,349.00 ->
  $1,199.00 (standalone console, Model 1000049888, Best Buy
  itself). Page-confirmed rises: ASUS Zenbook A14 $1,199.99 ->
  $1,599.99 (ASUS direct, pinned UX3407QA-PS76), NFM Mac Studio
  M5 Max $2,298.00 -> $2,498.00 (pre-order, est. arrival Fri
  12/11/26), NFM Mac mini M6 $778.00 -> $898.00 (pre-order),
  Merlin's TV Samsung S90H 65 $1,399.99 -> $1,599.99, NFM Galaxy
  Z Flip8 $969.99 -> $1,129.99, Corsair VIRTUOSO MAX $189.99 ->
  $299.99 (Corsair direct), NFM Studio Display $1,385.01 ->
  $1,484.01 (MFEX4LL/A, Only 3 Left). Identified stream move:
  Bose Ultra Open Earbuds 2nd Gen $279.00 -> $269.00 (Beach
  Camera, page-confirmed: $269.00, in stock, ships & sold by
  Beach Camera).
- Falsified by page checks (+6 KNOWN_BAD, one rebuild):
  Walmart IdeaPad 5 2-in-1 $1,089.99 (marketplace Hubitx, Cosmic
  Blue 14AGP11 bundle, not Luna Grey 83GH000AUS); Scheels
  tactix 8 $1,599.99 (AB Elite 51mm page, sale $1,349.99, not
  standard 47mm 010-03405-00); Athletic Annex Fenix 9 $999.99
  (URL variant is 43mm Fog Gray; the 47mm Pebble Gray exists at
  $999.99 under a different variant id — feed may return it
  correctly later, not hand-added); Macy's PS5 $1,240.99
  (marketplace Velztorm, 3-controller bundle, page $1,221.99);
  Best Buy ThinkPad E16 $1,631.75 (marketplace Merchant Expo
  LLC, seller changed from IST Computers); Corsair K70 PRO TKL
  $169.99 (page sells CH-911951G-NA, not pinned CH-911911G-NA).
  Almacenesjapon is Almacenes Japón, ECUADOR — host added to
  BLOCKED_HOSTS, its ULT Tower Max rows removed from both days'
  scope. Unverified: ShopMyExchange PULSE Explore $299.00
  (price behind sign-in); Target MX Brio $175.99 (bot check;
  page showed marketplace antonline first). Long tail of
  smaller >$5 moves stays feed-reported.
- Rotation: Nintendo patrol (live browser, 10:54-10:59 PT), all
  18 models, no blocks. NO price changes on any of the 16
  priced items. Only change: Switch Lite (Turquoise) In Stock
  -> OUT OF STOCK at Nintendo ($229.99). Switch 2 + Mario Kart
  World Bundle still $499.99 (regular $549.99), offer ends
  12/5/26; "Adventure Awaits" sale is gone. N64 / GameCube
  controllers still NSO sign-in gated (stock unverifiable).
  Alarmo Black still does not exist (only red $109.99); both
  Switch 2 carrying cases still have no live listing. Next
  patrol: Logitech. MX Master 4 retailer hunt stays PAUSED
  (user-nodded 2026-11-18). M6 UPC resolved 2026-11-07.
- Price history: rebuild added Dec 3 (27 days, 4,044 points).
  The Dec 3 reconstruction equals the merged snapshot exactly
  (194 models, 215 offers, 0 diffs). The three history tests
  pinned Dec 2 counts, so they were re-pinned to Dec 3
  (coverage_end, days 26 -> 27, xm5 days_with_data 23 -> 24,
  history_points 3,850 -> 4,044); the pinned-day design means
  each refresh advances them. Tests 66 passed.
- Watch items: Samy's Pocket 3 rebate expires 12/09/2026 —
  the $373 carry and the $439 KNOWN_BAD entry stay, removal
  moves to 2026-12-10. Macy's PS5 Pro page still lists UPC
  711719024538 (second source re-confirmed); UPC decision
  still awaits user nod. Second Macy's PS5 Pro listing
  $1,969.99 (ID 29725551) unchecked. NFM Studio Display
  two-SKU confusion; Bose Lifestyle Ultra $899 / $1,099
  standing; Switch 2 carrying cases no rows; MacBook Neo zero
  offers. Walmart IdeaPad 5 2-in-1: neither Walmart row was
  page-checked against pinned 83GH000AUS ($1,779.99 64GB/2TB
  row unchecked). Builder gaps: feed titles often carry no
  size / switch / color words (G515 Linear, Descent Mk3 51mm
  slip past the title check); (merchant, price) dedupe
  collapses colorways; config check does not parse hz-numbers.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 164 — 2026-12-04: Daily refresh — 52 moves, 7 page-confirmed, 26 falsified + identified stream 429-hit, ranking unchanged (194)

- Meta sweep: 600/600 calls OK, 11,991 raw listings. Interrupted
  by a runtime restart at 517 OK + 29 CLI timeouts (180 s each:
  motorola-edge-2026, iphone-17-pro, airtag-2nd-gen-4-pack,
  hisense-m7sr-75, samsung-u7900h-75, samsung-s84h-65, tcl-q6ch,
  samsung-hw-b650f, samsung-music-studio-5, harman-kardon-onyx-
  studio-8, dji-osmo-action-4, gopro-lit-hero-4k60, dji-osmo-
  action-6, dji-osmo-pocket-3-creator-combo, insta360-ace-pro-2,
  lenovo-yoga-7i-2-in-1-16, lenovo-legion-5a-15-3, asus-zenbook-
  a14, hp-omnibook-3-14, msi-mag-321up, logitech-g-yeti-gx,
  amazon-echo-show-8-2025, amazon-echo-hub, sony-ult-tower-10,
  asus-rog-strix-g16, samsung-galaxy-watch7-40mm, lenovo-
  thinkpad-e16, asus-rog-strix-xg27ucg); one raw file
  (lenovo-yoga-slim-7x-14-cosmic-blue) was empty — deleted; the
  resume pass fetched the remaining 83, 0 failed. Identified
  stream DEGRADED: 12 models, 12 offers, 73 skipped — near-total
  HTTP 429 wave from Shopify storefronts (Expercom 10, Datavision
  10, Beach Camera 10, Keychron 6, JustPressPlay 5, Heart Rate
  Monitors USA 5, Focus Camera 4, HyperX 3, others 1-2 each),
  interleaved with the 12 OKs. First 429 day (12-03: only 4
  skips, all 404/bundle). Likely cause: the concurrent Meta sweep
  (600 CLI calls) sharing the same egress IP tripped Shopify edge
  rate-limiting. Per task rule: logged, NOT retried, no
  workaround. The site snapshot unions identified rows with no
  expiry, so yesterday's 81 offers persist — ranking impact nil,
  only today's identified prices stale for the 73 skipped rows.
  The 12 collected rows are byte-identical to 12-03 (0
  identified-stream moves). The MelroseMac XDR $2,899 row carries
  identifier 'MFEN4LL\x01A' (control char in the SKU as stored) —
  pre-existing, identical to 12-03; that catalog model has no
  pinned identifiers, so the row cannot match into the ranking.
- Snapshot (after two rebuilds): 2,493 offers, 517 models with
  quotes (prev 2,485 / 517). 52 price moves: 20 cuts, 32 rises;
  421 new quotes, 395 disappeared; quote pairs 2,322 -> 2,347.
  Exclusions: title-mismatch 6,369, known-bad 166 (+27 vs the
  pre-verification build), non-us/blocked 2,363, marketplace 265,
  prev-median-sanity 56.
- Page-confirmed cuts: Garmin Forerunner 970 $749.99 -> $649.99
  (Portland Running, Carbon Gray DLC Titanium, SKU 010-02969-00,
  1 available), Logitech Astro A50 Gen 5 $299.99 -> $229.99 (B&H
  Photo, 939-002217, in stock), Keychron K8 HE Special $199.99
  -> $139.99 (Keychron direct, Lime switch in stock; Gateron
  version sold out), Sonos Era 100 $189.00 -> $179.00 (Best Buy,
  E10G1US1BLK — not the mic-less SL). Page-confirmed rises:
  Sony WF-1000XM5 $178.99 -> $329.95 (P.C. Richard, WF1000XM5/B,
  in stock), Xbox Elite Series 2 $159.99 -> $199.99 (Best Buy,
  FST-00001, Best Buy itself), Google TV Streamer 4K $140.00 ->
  $149.99 (Walmart itself, Porcelain).
- Falsified by title/URL evidence (+10 KNOWN_BAD, +3 BLOCKED_
  HOSTS, +1 locale segment): JBL Bar 1300X MK2 Walmart
  $1,299.90 (Amber warranty bundles); Adorama Soundbar 600
  $948.00 (surround/bass bundles); B&H 140W $54.95 (Rocstor,
  wrong brand); Best Buy Pixel Buds 2a $110.99 (Berry, Hazel is
  $129.00); Bose Flex 2nd Gen $89.00 (Twilight Blue URL TWBL-WW,
  Black is $99.00); HyperX Cloud III Wireless $57.99 (Black-Red
  variant); Walmart Switch Lite $229.99 (Japan Version import);
  Walmart Series X $1,058.00 (Digital Edition); Target MX Brio
  $249.00 (MPN 960-001558, the Black variant; pinned Graphite is
  960-001545); ASUS ROG Pelta $104.99 (rog.asus.com/ca-en Canada
  pages). Blocked hosts: flowcartplugin.myshopify.com,
  voltivaastore.myshopify.com (Series X $499 rows),
  sendoso-marketplace.myshopify.com (AirPods 4 $200, corporate-
  gifting marketplace). "ca-en" added to NON_US_LOCALE_SEGMENTS
  (ROG uses ca-en; the builder only had en-ca).
- Falsified by page checks (+13 KNOWN_BAD, one rebuild): B&H Mac
  Studio $2,499.00 is the 36GB/1TB model (MFR Z1U4000E5), not
  the pinned MHL64LL/A 36GB/512GB; Logitech + B&H MX Anywhere 3S
  $69.99 rows are the BLACK variant (910-006928) — Graphite is
  910-006925 at $89.99 (patrol-verified today); Apple AirPods 5
  page shows $129.00, not $100.00; Dell Alienware $4,649.99 is
  the 290HX Plus / RTX 5080 / 1TB config, not the pinned 275HX /
  5070 Ti / 2TB; Macy's ThinkPad T16 $2,179.00 is marketplace
  PCOnline US; Roadrunner Forerunner 965 $449.99 is Amp
  Yellow/Black, not Black; Walmart Surface Laptop 13 $1,049.99
  is Platinum (not Ocean) sold by antonline; Macy's Technics
  AZ100 $149.99 is sold by Panasonic; CDW Watch Ultra 4 $899.00
  is the Milanese Loop – S (MJA84LS/A), not the pinned Sand Trail
  Loop M/L (MJAQ4LS/A); Best Buy G309 live price is $49.99, not
  $59.99 (the $49.99 row is NOT hand-added — feed may return it
  later, 2026-12-03 Fenix 9 precedent); Walmart Lift $52.20 is
  marketplace Incodes Distributor (Walmart's own offer is
  $59.99, not hand-added); Walmart QuadCast 2 $118.87 is
  marketplace IOT Warehouse (Walmart's own $150.00).
- Second pass, after rebuild (+3 KNOWN_BAD, second rebuild):
  the rebuild surfaced three new >$5 moves that were also wrong:
  B&H Mac Studio $3,099.00 (ms_m5m_05, Z1U400050) is the 48GB /
  40-core GPU config (page-verified via text fetch, Temporarily
  Out of Stock), not the pinned 36GB/512GB; Adorama Soundbar 600
  $1,197.00 title is the Bass Module 500 + Surround Pair + TV
  Mount bundle; HyperX Cloud III Wireless $109.99 title is the
  Cloud III S Wireless, a different model. After the second
  rebuild the B&H Mac Studio pair has no rows left (the pinned
  512GB $2,299 sale row dropped from the feed; only higher
  configs remain: 1TB $2,499, 48GB $3,099, 64GB $3,499).
- Unverified: NFM Tab S10 Lite $294.99 (page loaded blank white
  on two observations; stopped, not worked around); ASUS ROG
  Delta II $185.99 (eShop page shows no price, Add to Cart
  disabled; spec lists Color: Black, not pinned White).
  ShopMyExchange PULSE Explore $199.00 and Switch 2 Pro
  Controller $69.95 (prices behind sign-in, not attempted).
  Long tail of smaller >$5 moves stays feed-reported.
- CATALOG FLAG (user decision needed — NOT changed): the MX
  Anywhere 3S Graphite pinned MPN 910-006928 is the BLACK
  variant on both Logitech and B&H; Graphite is 910-006925
  ($89.99 at logitech.com, patrol-verified today). The feed will
  keep returning $69.99 Black rows for this model; they are
  blocked per-price in KNOWN_BAD. Correcting the catalog
  identifier needs the user's approval (hard limit: no
  catalog.py identifier changes in this run).
- Rotation: Logitech patrol (live browser, 10:58–11:19 AM PST),
  all 42 models, no blocks. MX Master 4 Graphite $109.99 ->
  $119.99 (sale ended), Lift Graphite $52.24 -> $59.99 (25% off
  $79.99), both in stock. 4 out of stock at logitech.com: G502 X
  wired, G515 LIGHTSPEED TKL Tactile Black, G733, G435. K380
  Dark Grey: NO live listing on logitech.com US (only Pebble
  Keys 2 K380s) — possible retirement, watch item, no catalog
  change. MX Anywhere 3S: site shows Graphite as 910-006925
  (see catalog flag above). G502 X PLUS page now describes a
  HERO 44K sensor (pinned variant says HERO 25K) — possible
  silent revision, watch item. Zone Vibe 125 stock not stated
  (business-series page, no Add to Cart). POP Keys Cosmos and
  G Yeti GX low stock. 36 in stock. Next patrol: Apple. MX
  Master 4 retailer hunt stays PAUSED (user-nodded 2026-11-18).
  M6 UPC resolved 2026-11-07.
- Price history: rebuild added Dec 4 (28 days, 4,238 points).
  The Dec 4 reconstruction equals the merged snapshot exactly
  (194 models, 215 offers, 0 diffs). The three history tests
  re-pinned to Dec 4 (coverage_end, days 27 -> 28, xm5
  days_with_data 24 -> 25, history_points 4,044 -> 4,238);
  the pinned-day design means each refresh advances them.
  Tests 66 passed.
- Watch items: Samy's Pocket 3 rebate expires 12/09/2026 —
  the $373 carry and the $439 KNOWN_BAD entry stay, removal
  moves to 2026-12-10. Macy's PS5 Pro page still lists UPC
  711719024538 (second source re-confirmed); UPC decision
  still awaits user nod. Second Macy's PS5 Pro listing
  $1,969.99 (ID 29725551) unchecked. NFM Studio Display
  two-SKU confusion; Bose Lifestyle Ultra $899 / $1,099
  standing; Switch 2 carrying cases no rows; MacBook Neo zero
  offers. Walmart IdeaPad 5 2-in-1: $1,779.99 64GB/2TB row
  unchecked vs pinned 83GH000AUS. B&H Mac Studio pinned 512GB
  row dropped from the feed (sale ended); only higher configs
  remain. Logitech K380 Dark Grey possibly retired from the US
  consumer catalog. Builder gaps: feed titles often carry no
  size / switch / color words (G515 Linear, Descent Mk3 51mm
  slip past the title check); (merchant, price) dedupe
  collapses colorways (Buds 2a Berry/Hazel, Bose TWBL/Black);
  color check misses URL-only color (Bose TWBL-WW); config
  check does not parse hz-numbers.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 165 — 2026-12-04: MX Anywhere 3S Graphite identifier correction (DECISIONS 095)

- User approved "改 MPN 为 910-006925，UPC 一起补核" (2026-12-04 13:47 PT). Logitech's own specs page confirms Graphite = 910-006925, Black = 910-006928, $89.99 in stock; mizex + Amazon B0BPY4ZQXG agree. UPC check failed cleanly: old UPC 097855184030 is Black's (Micro Center + Ridibi list it under 910-006928 Black); Logitech page shows no UPC, B&H has no 910-006925 listing, two web searches found none — so the UPC was removed, not guessed, and status retracted to pending (PS5 Digital Slim precedent).
- Catalog edit only: variant + MPN + identifier_sources + notes + status for `logitech-mx-anywhere-3s-graphite`. Identifier timeline regenerated. Snapshot + site rebuilt, pytest 66 passed.
- Result (re-pulled from rebuilt data/site_snapshot.json): 600 models, 256 verified / 344 pending, ranking 194 → 193, matched 215 → 214 — the B&H $89.99 row that had matched under the wrong UPC (Black's) dropped out with the correction; total offers 2,697 (unchanged). Model still 0 rows — stays unranked until a UPC source appears. Correction note: the 12-04 refresh log said "421 new quotes" — the rebuilt final diff has 420 new-quote lines (one was a falsified row removed in rebuild).

## 166 — 2026-12-05: Daily refresh — 20 moves, 14 page-confirmed, 11 falsified, ranking unchanged (193)

- Meta sweep 600/600 OK (11,991 raw listings); interrupted by a
  runtime restart at 513/600 (3 CLI timeouts, 180 s each); resume
  fetched the remaining 87, 0 failed. Empty raw file
  motorola-moto-g-stylus-2025-256gb-gibraltar-sea re-fetched by
  hand (20 products). Snapshot 2,450 offers / 515 models (prev
  2,493 / 517); 20 moves (13 cuts, 7 rises), 449 new / 492
  disappeared quotes; pairs 2,493 -> 2,461. Exclusions (final
  rebuild): title-mismatch 6,397, known-bad 175, non-us/blocked
  2,378, marketplace 257, prev-median-sanity 51.
- Identified stream ran BEFORE the Meta sweep (sequencing change
  after 12-04's 429 wave): 56 models, 58 offers, 27 skipped
  (429s at Audio46 WH-1000XM6, Keychron K8 HE, others; Datavision
  Tab S10 FE+ 404). 14 models missing vs the 12-03 full file
  (iPad mini A20, Magic Trackpad, both Dell monitors, Forerunner
  570, Keychron B39, K8 HE, Quest 3 512GB, Joy-Con 2, Switch 2,
  Inzone H5, LinkBuds Fit, WH-1000XM6, Series X); the site
  snapshot unions identified rows with no expiry, so all persist.
  2 moves, both page-confirmed: Bose QC Ultra 2 Beach Camera
  $369 -> $349, Sony LinkBuds Clip Datavision $198 -> $228.
  LinkBuds Open showed no move — the two Beach Camera rows carry
  different UPCs ($239.99 / $228.00), both unchanged.
- Browser verification batch (27 rows, live browser 12:02–12:06
  PM PST): 14 CONFIRMED, 11 FALSIFIED (+11 KNOWN_BAD, one
  rebuild), 2 UNVERIFIED. Confirmed cuts: Mac mini M6 NFM $898
  -> $778 (pre-order), Venu 3 Vital Outdoors $449.99 -> $359.99,
  Pro X2 Superstrike $179.99 -> $149.99 (Abt) and $159.99 ->
  $149.99 (NFM + Electronic Express), MX Keys S Staples $129.99
  -> $109.99, DeathAdder V4 Pro $149.99 -> $129.99, RT-BE86U
  B&H $248.99 -> $233.99. Confirmed rises: Motorola Edge 2026
  $399.99 -> $599.99 (sale ended), ULT Field 7 RC Willey $348
  -> $499.99, Astro A50 X Abt $299.99 -> $399.99, Viper V3 Pro
  $119.99 -> $159.99. Falsified: Macy's S90H $1,709.95
  (marketplace Walts TV, live $1,397.99); Walmart Series X
  $1,328 (Ozeal, live $1,119.99) and $1,299 (25 Trading, live
  $1,249.99); Walmart Beats Studio Buds+ $89.95 (Clear variant,
  Ivory $149); Macy's Series S $796.99 + PS5 $1,506.99
  (marketplace Velztorm, live $795.99 / $1,506.99); Walmart G733
  $79.96 (marketplace Cowboy Joe's); Walmart Buds3 FE $149.99
  (marketplace DealClock, live main $140.16); Walmart TV Streamer
  $141.99 (live $149.99 direct); Macy's Viper V3 HyperSpeed
  $42.99 (marketplace Offer Express); Walmart QuadCast 2 $129
  (marketplace Twine). Unverified: Target Pulse Explore $119.99
  (human-verification block), Bose Sport Open Earbuds $159
  (CloudFront 403) — blocks not worked around, rows stay
  feed-reported. Pro X2 Superstrike note: Abt page shows a
  manufacturer rebate ending 12/06/2026.
- Rotation: Apple patrol (live browser, 10:57–11:07 AM PST), all
  44 models, no blocks. NO price changes. Stock changes: Watch
  SE 3 40mm Midnight exact SKU unavailable; iPhone 17 Pro Silver
  and 17 Pro Max Cosmic Orange unavailable (17 Pro replaced by
  iPhone 18 Pro on the shop page). MacBook Neo newly listed at
  apple.com $699 (was zero offers anywhere). 21 new apple.com
  rows at list price (Series 12 46mm $449, Magic Mouse $79,
  Trackpad $129, Keyboard $99, Touch ID + Numpad $179, Air 13
  $1,299, Air 15 $1,499, Pro 14 PROLED XDR $2,899, Mac mini
  $899, Mac Studio $2,499, iMac $1,499, iPad A16 $449, iPad Air
  13 $949, iPad Pro 11 $1,199, 13 $1,499, iPad mini A20 $699,
  AirTag $29 / 4-pack $99, 140W $99, 35W $59). Unavailable:
  AirPods 4 ANC, Watch Ultra 3, Magic Keyboard Touch ID (no
  numpad), iPad mini A17 Pro. HomePod 2nd gen: direct product
  URL redirects to "no longer available" but the Buy page sells
  Midnight at $349 — counted in stock. Next patrol: Sony. MX
  Master 4 retailer hunt stays PAUSED (user-nodded 2026-11-18).
  M6 UPC resolved 2026-11-07. DualSense White UPC: no new
  evidence, not re-searched.
- Price history: rebuild added Dec 5 (29 days, 4,430 points).
  The Dec 5 reconstruction equals the merged snapshot exactly
  (193 models, 214 offers). The three history tests re-pinned to
  Dec 5 (coverage_end, days 28 -> 29, xm5 days_with_data 25 ->
  26, history_points 4,238 -> 4,430); the pinned-day design means
  each refresh advances them. Tests 66 passed.
- Watch items: Samy's Pocket 3 rebate expires 12/09/2026 — the
  $373 carry and the $439 KNOWN_BAD entry stay, removal moves to
  2026-12-10. Macy's PS5 Pro page still lists UPC 711719024538
  (second source re-confirmed); UPC decision still awaits user
  nod. Second Macy's PS5 Pro listing $1,969.99 (ID 29725551)
  unchecked. NFM Studio Display two-SKU confusion; Bose
  Lifestyle Ultra $899 / $1,099 standing; Switch 2 carrying
  cases no rows; MacBook Neo now has an apple.com row ($699) —
  still zero Meta-feed rows. Walmart IdeaPad 5 2-in-1: $1,779.99
  64GB/2TB row unchecked vs pinned 83GH000AUS. B&H Mac Studio
  pinned 512GB row dropped from the feed (sale ended); only
  higher configs remain. Logitech K380 Dark Grey possibly retired
  from the US consumer catalog. G502 X PLUS page now describes a
  HERO 44K sensor (pinned variant says HERO 25K) — possible
  silent revision, watch item. Builder gaps: feed titles often
  carry no size / switch / color words; (merchant, price) dedupe
  collapses colorways; color check misses URL-only color; config
  check does not parse hz-numbers.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 167 — 2026-12-06: Daily refresh — 106 moves, 20 page-confirmed, 8 falsified, ranking unchanged (193)

- Meta sweep 600/600 OK (11,993 raw listings); interrupted by a
  runtime restart at 544/600 (8 CLI timeouts, 180 s each); resume
  fetched the remaining 56, 0 failed. Empty raw file
  skullcandy-crusher-anc-2-black-tan deleted before the resume so
  the driver would re-fetch it (the driver skips any existing
  file, even an empty one). Snapshot 2,521 offers / 519 models
  (prev 2,450 / 515); 106 moves (33 cuts, 73 rises), 343 new /
  275 disappeared quotes; pairs 2,307 -> 2,375. Exclusions (final
  rebuild): title-mismatch 6,185, known-bad 156, non-us/blocked
  2,514, marketplace 268, prev-median-sanity 62.
- Identified stream ran BEFORE the Meta sweep (sequencing change
  after 12-04's 429 wave): 70 models, 81 offers, 4 skipped (same
  404/bundle set as 12-03: Beach Camera Kraken V4 Pro, Silarius
  Buds3 FE pack-of-10, Heart Rate Monitors USA Vivoactive 6,
  Datavision Tab S10 FE+). Full recovery from 12-05's
  429-degraded 56/58; the 23 "new" identified quotes are the
  12-05-skipped rows returning, not new offers. 5 moves, all
  page-confirmed: HyperX OMEN OLED 27Q $499.99 -> $399.99, HyperX
  Cloud III S Wireless $109.99 -> $179.99, JBL Flip 7 Datavision
  $99.95 -> $149.95, JBL Xtreme 4 Rock & Soul $269.95 -> $289.95,
  HyperX QuadCast 2 S $139.99 -> $149.99.
- Browser verification batch (29 rows, live browser 12:14–12:20
  PM PST): 20 CONFIRMED, 8 FALSIFIED (+8 KNOWN_BAD, one rebuild),
  1 UNVERIFIED. Confirmed cuts: Ray-Ban Meta Gen 2 Wayfarer
  Lensabl $459 -> $379 (Shiny Black), Echo Time Graphite $199.99
  -> $99.99 (NFM, Lowes), Echo Dot Max Graphite $119.99 -> $49.99
  (NFM). Confirmed rises: JBL Bar 1300XMK2 $1,199.95 -> $1,349.95
  (RC Willey, Crutchfield), JBL PartyBox 330 $499.95 -> $549.95
  (Sweetwater, B&H, Abt) and $629.99 (Downeycamera, 330 variant),
  JBL PartyBox 130 $319.99 -> $449.99 (Target, only 4 left) and
  $449.95 (Abt), Razer Kraken V4 Pro Best Buy $299.99 -> $399.99,
  Oakley Meta HSTN Clear Lensabl $399 -> $479, JBL Tour Pro 3 B&H
  $169.95 -> $229.95. Falsified: Dell AW2725D $549.99 (page Dell
  Price $349.99; $549.99 is the "Estimated Value"); Walt's S90H
  65 $1,689.99 (TV + HDMI cable bundle); Walmart Bar 1300XMK2
  $1,719.90 (Amber plan bundle, marketplace Walts TV); Best Buy
  Echo Time $99.99 (Cosmic Lime variant, not pinned Graphite);
  Ulta Oura Ring 5 $399.00 (Stealth, not pinned Silver size 8);
  BrandsMart HT-A5000 $348.00 (SA-RS3S rear speakers, not the
  soundbar); Oakleysi HSTN $479.00 (Transitions Amethyst variant,
  members-only pricing, sign-in gate); Walmart Wolverine V3 Pro
  $197.99 (marketplace Schwarz Partners Packaging). Unverified:
  Nintendo Switch 2 Boolchand $788.00 (Cloudflare block) — block
  not worked around, row stays feed-reported. The remaining 68
  moves over $5 (of 97 pre-rebuild) were not page-checked; they
  stay feed-reported. Pattern note: most of today's rises are
  Cyber Monday sale prices ending (JBL, HyperX, Razer lines all
  returning to list across many merchants at once).
- Rotation: Sony patrol (live browser, 10:56–11:02 AM PST), all
  55 models, no blocks. One change: DualSense White $54.00 sale
  ended a day early — back to $74.00 and Currently Unavailable
  (deal baseline end was 12/07/2026). All other 54 Sony models
  unchanged (WF-C700N still Out Of Stock at $78.00 sale).
  PlayStation Portal still unverifiable without sign-in ("Sign In
  to Buy"). Side observation: INZONE Mouse-A Orange is $99.99 /
  $149.99 while Black stays $79.99 / $149.99 — color-variant
  pricing. Next patrol: small brands. MX Master 4 retailer hunt
  stays PAUSED (user-nodded 2026-11-18). M6 UPC resolved
  2026-11-07. DualSense White UPC: no new evidence, not
  re-searched.
- Price history: rebuild added Dec 6 (30 days, 4,623 points).
  The Dec 6 reconstruction equals the merged snapshot exactly
  (193 models, 214 offers). The three history tests re-pinned to
  Dec 6 (coverage_end, days 29 -> 30, xm5 days_with_data 26 ->
  27, history_points 4,430 -> 4,623); the pinned-day design means
  each refresh advances them. Tests 66 passed.
- Watch items: Samy's Pocket 3 rebate expires 12/09/2026 — the
  $373 carry and the $439 KNOWN_BAD entry stay, removal moves to
  2026-12-10. Macy's PS5 Pro page still lists UPC 711719024538
  (second source re-confirmed); UPC decision still awaits user
  nod. Second Macy's PS5 Pro listing $1,969.99 (ID 29725551)
  unchecked. NFM Studio Display two-SKU confusion; Bose
  Lifestyle Ultra $899 / $1,099 standing; Switch 2 carrying
  cases no rows; MacBook Neo now has an apple.com row ($699) —
  still zero Meta-feed rows. Walmart IdeaPad 5 2-in-1: $1,779.99
  64GB/2TB row unchecked vs pinned 83GH000AUS. B&H Mac Studio
  pinned 512GB row dropped from the feed (sale ended); only
  higher configs remain. Logitech K380 Dark Grey possibly retired
  from the US consumer catalog. G502 X PLUS page now describes a
  HERO 44K sensor (pinned variant says HERO 25K) — possible
  silent revision, watch item. Builder gaps: feed titles often
  carry no size / switch / color words; (merchant, price) dedupe
  collapses colorways; color check misses URL-only color; config
  check does not parse hz-numbers.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 169 — 2026-12-08: Daily refresh — 77 moves, 19 page-confirmed, 8 falsified, ranking unchanged (193)

- Meta sweep 600/600 OK (11,992 raw listings); the first run
  stalled at 478/600 (process showed pending_user_confirmation,
  log frozen ~8 min) on microsoft-surface-laptop-13-2025-ocean-512gb.
  Killed the stalled process; one empty raw file deleted before the
  resume so the driver would re-fetch it (same pattern as
  2026-12-06/07). Resume fetched the remaining 122, 0 failed.
  Snapshot 2,521 offers / 516 models (prev 2,468 / 516); 77
  moves (38 cuts, 21 rises over $5; 59 over $5), 416 new / 363
  disappeared quotes; pairs 2,312 -> 2,365. Exclusions (final
  rebuild): title-mismatch 6,340, known-bad 166, non-us/blocked
  2,350, marketplace 287, prev-median-sanity 56.
- Identified stream: 70 models, 81 offers, 4 skipped (same
  404/bundle set as 12-03: Beach Camera Kraken V4 Pro, Silarius
  Buds3 FE pack-of-10, Heart Rate Monitors USA Vivoactive 6,
  Datavision Tab S10 FE+). No 429s in the completed run. The first
  two attempts both crashed on http.client.RemoteDisconnected
  (remote end closed the connection without a response) — an
  HTTPException/OSError, not a URLError, so it escaped the
  per-entry catch in _fetch_product_json and killed the whole
  sweep. Fixed in collect_identified.py: HTTPException and OSError
  are now caught as per-entry CollectError (a dropped connection is
  a per-entry failure like any other fetch failure). A third attempt
  was cut short by a runtime restart at 54/85 entries (no file
  written; the fix proved itself there — an Expercom connection
  refusal was logged as a SKIP, not a crash). The fourth attempt
  completed 81 OK / 4 skipped, 0 failures. 1 move: HyperX QuadCast
  2 S HyperX $149.99 -> $119.00 (UPC 197961186741) — but the barcode
  does not match the catalog's verified identifier for that model,
  so the row stays suspected and out of the verified ranking (the
  Meta $119.00 rows at HP/HyperX/Walmart are suspected too).
- Browser verification batch (30 rows: 29 live browser 11:48–11:53
  AM PST + the Walmart Xbox row via the Walmart connector):
  19 CONFIRMED, 8 FALSIFIED (+8 KNOWN_BAD, 1 stale KNOWN_BAD
  removed), 3 UNVERIFIED. The browser task's own summary line said
  "18 CONFIRMED, 8 FALSIFIED" for its 29 rows, which contradicts
  its itemized verdicts (19 confirmed, 7 falsified); the itemized
  list is authoritative. Confirmed cuts: Sony WF-1000XM5 Sony
  $329.99 -> $198.00, Garmin Forerunner 265 RRS $449.99 -> $299.99,
  Sony ULT Field 5 ShopMyExchange $299 -> $179.00 (new verified
  low — the history test's "no $179.99 point" is about $179.99),
  Garmin Forerunner 570 Scheels $549.99 -> $449.99, Garmin
  Forerunner 970 RRS $749.99 -> $649.99, Oura Ring 5 Scheels $499
  -> $399.00, Technics EAH-AZ100 Best Buy $299.99 -> $199.99,
  Sony INZONE H9 Sweetwater $138.00 (new quote, only 1 left).
  Confirmed rises: Samsung Odyssey G9 NFM $649.99 -> $999.99,
  Samsung HW-Q600F NFM $397.99 -> $699.99, Garmin Forerunner 965
  Huckberry $450 -> $600, Sony Pulse Elite Ar Lb $120 -> $199,
  Corsair VOID v2 Carbon Corsair $59.99 -> $129.99 (the $59.99
  "Revival Series" staging row is gone; standard Carbon $129.99).
  Confirmed new-low quotes: Garmin Forerunner 965 Pollysgallery
  $114.68 and Nintendo Switch 2 Lumea $376.00 — both real
  standalone prices at obscure Shopify storefronts, in stock per
  their own catalogs. Falsified:
  Nycmbeshop Quest 3S $821.97 (256GB Batman variant; 128GB is
  $523.50); ShopMyExchange ULT Tower 9 $548.00 (Exchange Plus
  Partner third-party, not the Exchange); NFM Tab S10 Lite $398.99
  (live $394.99 — the old $394.99 KNOWN_BAD entry was removed since
  that is now the live price, and $398.99 added); AcousticSoundDesign
  Charge 6 $139.95 (Red variant; Black is also $139.95 in stock);
  Marathon Sports OpenDots 2 $199.95 (Grey variant; a separate Black
  listing is $199.95); Bluesky Forerunner 165 $299.99 (Turquoise
  variant); Scheels tactix 8 $1,399.99 (51mm at $1,149.99, not the
  pinned 47mm); Walmart Xbox Series X $1,119.88 (marketplace
  Hooray Store, via the Walmart connector — the surviving Walmart
  low is now $1,162.02, unchecked). Unverified: Urban Outfitters
  Authentics 200 (DataDome CAPTCHA), QVC Echo Time (URL 404s),
  Moneysavingpro Pixel 10a (Cloudflare block) — blocks not worked
  around, rows stay feed-reported. Rebuild after the batch removed
  the 7 falsified moves from the diff (84 -> 77) and the Xbox move
  repriced to $1,162.02. The other 41 moves over $5 in the final
  diff were not page-checked; they stay feed-reported.
- Lowest-price analysis (final snapshot): 131 models changed
  lowest price. 9 models lost all Meta quotes:
  apple-ipad-mini-a20-128gb-wifi-starlight, apple-ipad-pro-m5-13,
  asus-proart-display-pa279crv, razer-cobra-pro-black,
  hyperx-cloud-alpha-black-red,
  google-pixel-watch-4-41mm-matte-black,
  samsung-galaxy-ring-size-9-titanium-black,
  apple-ipad-mini-a17-pro-128gb-wifi-space-gray,
  lenovo-legion-go-2-32gb-1tb-eclipse-black. 9 models gained quotes:
  sony-ps5-1tb, apple-imac-m6-24-10core-blue,
  logitech-g915-x-lightspeed-tactile-black,
  apple-macbook-pro-14-proled-xdr, sony-pulse-headset-white,
  nintendo-switch-2-gamecube-controller,
  keychron-v6-max-carbon-black-brown, jbl-vibe-flex-2-black,
  dell-g16-7630-gray.
- Rotation: Apple patrol (subagent, page fetches, no blocks, no
  live browser needed), 44 models, no Apple.com price changed. 10
  feed-gap models are actually in stock on apple.com: Watch SE 3
  40mm $249, MacBook Air 13 M5 $1,299, Air 15 M5 $1,499, iPad A16
  $449, iPad Pro M5 11 $1,199, MacBook Neo $699, iMac M6 $1,499,
  MBP PROLED XDR $2,899, Watch Series 12 46mm $449, iPad Pro M5 13
  $1,499. Plus 11 more no-Apple-row models in stock: Magic Mouse
  $79, Mac mini M6 $899, iPad mini A20 $699, Mac Studio $2,499,
  Magic Trackpad $129, Magic Keyboard numeric $179, Magic Keyboard
  USB-C $99, AirTag $29, AirTag 4-pack $99, 140W adapter $99, 35W
  adapter $59. 3 models no longer sold new on apple.com: iPad mini
  A17 Pro (Dec 7 Apple row $599 was stale feed data — only
  Certified Refurbished remains; replaced by A20 mini $699),
  AirPods 4 ANC (replaced by AirPods 5; buy page redirects),
  Watch Ultra 3 (replaced by Ultra 4; only refurbished + bands
  remain). Catalog flag (list-only, no change): Magic Keyboard
  with Touch ID (USB-C) pinned MXCK3LL/A returns 404, but the
  matching variant is sold at $149.00 under live part MJLY4LL/A —
  needs identifier re-check before it can enter the matched
  ranking. iPhone 17 Pro Max buy page 404s (both URL forms); price
  $1,199 corroborated via Apple's /buy-iphone configurator data
  and Best Buy/Abt/T-Mobile $1,199.99 — treat as
  unverified-on-apple.com, not changed. No out-of-stock state found
  for any live model. Next patrol: Sony (rotation Apple / Sony /
  Nintendo / Logitech / small brands; 2026-12-07 was small brands).
  MX Master 4 retailer hunt stays PAUSED (user-nodded 2026-11-18).
  M6 UPC resolved 2026-11-07. DualSense White UPC: no new evidence,
  not re-searched.
- Price history: rebuild added Dec 8 (32 days, 5,009 points).
  The Dec 8 reconstruction equals the merged snapshot exactly
  (193 models, 214 offers). The three history tests re-pinned to
  Dec 8 (coverage_end, days 31 -> 32, xm5 days_with_data 28 -> 29,
  history_points 4,816 -> 5,009); the pinned-day design means
  each refresh advances them. History index copy fixed: the "25
  days of verified history, just short of the ~30 days this page
  was held for" launch note was stale at 32 days of coverage
  (it contradicted the coverage line directly above it) — replaced
  with "Coverage grows one day at a time." Tests 66 passed.
- Watch items: Samy's Pocket 3 rebate expires 12/09/2026 — the
  $373 carry and the $439 KNOWN_BAD entry stay, removal moves to
  2026-12-10. Macy's PS5 Pro page still lists UPC 711719024538
  (second source re-confirmed); UPC decision still awaits user
  nod. Second Macy's PS5 Pro listing $1,969.99 (ID 29725551)
  unchecked. NFM Studio Display two-SKU confusion; Bose
  Lifestyle Ultra $899 / $1,099 standing; Switch 2 carrying
  cases no rows; MacBook Neo has an apple.com row ($699) — still
  zero Meta-feed rows. Walmart IdeaPad 5 2-in-1: $1,779.99
  64GB/2TB row unchecked vs pinned 83GH000AUS. B&H Mac Studio
  pinned 512GB row dropped from the feed (sale ended); only
  higher configs remain. Logitech K380 Dark Grey possibly retired
  from the US consumer catalog. G502 X PLUS page now describes a
  HERO 44K sensor (pinned variant says HERO 25K) — possible
  silent revision, watch item. Builder gaps: feed titles often
  carry no size / switch / color words; (merchant, price) dedupe
  collapses colorways; color check misses URL-only color; config
  check does not parse hz-numbers. NEW builder gap: same-price
  variant conflation — Charge 6 and OpenDots 2 Black variants are
  genuinely in stock at the same price, but the feed row pins the
  wrong color, so KNOWN_BAD drops the genuine price too.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 168 — 2026-12-07: Daily refresh — 165 moves, 18 page-confirmed, 13 falsified, ranking unchanged (193)

- Meta sweep 600/600 OK (11,989 raw listings); the first run
  stalled at 530/600 (process showed pending_user_confirmation,
  log frozen ~8 min) with 2 CLI timeouts, 180 s each
  (dji-osmo-pocket-3-creator-combo-black,
  insta360-ace-pro-2-xplorer-bundle-costco-black). Killed the
  stalled process; one empty raw file
  (lenovo-yoga-7i-2-in-1-16-gen-10-luna-grey) deleted before the
  resume so the driver would re-fetch it (same pattern as
  2026-12-06). Resume fetched the remaining 70, 0 failed.
  Snapshot 2,468 offers / 516 models (prev 2,521 / 519); 165
  moves (56 cuts, 109 rises), 354 new / 417 disappeared quotes;
  pairs 2,375 -> 2,312. Exclusions (final rebuild):
  title-mismatch 6,333, known-bad 180, non-us/blocked 2,384,
  marketplace 281, prev-median-sanity 61.
- Identified stream: 70 models, 81 offers, 4 skipped (same
  404/bundle set as 12-03: Beach Camera Kraken V4 Pro, Silarius
  Buds3 FE pack-of-10, Heart Rate Monitors USA Vivoactive 6,
  Datavision Tab S10 FE+). No 429s. 2 moves: JBL Flip 7
  Datavision $149.95 -> $99.95 (page-confirmed) and Sony
  LinkBuds Clip Datavision $228 -> $198 (FALSIFIED — the $198
  row is the WFLC900/B-CPS27 bundle with a 27-month Axiom Device
  Care Program, not the standalone earbuds; added to
  EXCLUDED_IDENTIFIED in build_site_snapshot.py, keyed on the
  UPC 810141665729, so the exclusion also covers the unioned
  older identified files).
- Browser verification batch (30 rows, live browser 11:36–11:46
  AM PST): 18 CONFIRMED, 13 FALSIFIED (+7 KNOWN_BAD, +1
  EXCLUDED_IDENTIFIED, one rebuild), 1 UNVERIFIED. Confirmed
  cuts: Sony ULT FIELD 7 Best Buy $448 -> $348, Sony ULT TOWER 9
  Abt $648 -> $548, Google Pixel Buds Pro 2 B&H $229.99 ->
  $179.99, Sony ULT TOWER 7 Sony $499.99 -> $449.99, JBL Flip 7
  Datavision $149.95 -> $99.95. Confirmed rises: JBL Bar
  1300XMK2 JBL $1,199.95 -> $1,349.95, Razer Kraken V4 Pro Razer
  $299.99 -> $399.99, Samsung Odyssey G9 G91F B&H $649.99 ->
  $999.99, Samsung HW-Q600F Lowes $399.99 -> $699.99, Logitech
  G502 X Best Buy $99.99 -> $159.99, Samsung M70F B&H $399.99 ->
  $499.99, Shokz OpenRun Air 2 Thefeed $99.95 -> $129.95, Razer
  BlackShark V3 Pro Razer $199.99 -> $249.99. Confirmed flat:
  JBL PartyBox 330 Wandertrinket $420.00, Meta Quest 3S Myshopify
  $699.99, Oura Ring 5 Silver size 8 Walmart $399.00, Anker
  soundcore Liberty 5 $129.99, Corsair VOID v2 $129.99.
  Falsified: Dell AW2725D $269.99 (page is the AW2725DM
  variant); Handandhide Kindle Scribe $284.00 (leather tablet
  CASE, not the e-reader); Macy's PS5 1TB $1,504.99 (marketplace
  Velztorm + extra-controller bundle); Grays WH-1000XM5 $130.00
  (auction listing, no fixed price); Walmart Xbox Wireless
  Headset $60.19 (Blast Off HC-S2036, marketplace UnbeatableSale
  Local); Nemixram Legion Pro 5 $1,218.99 (64GB RAM kit, not the
  laptop; $618.99 is the different 32GB kit); Walmart DualSense
  White $84.00 (live White $67.61/$84.88; $84.00 is Icon Blue,
  out of stock); Fleetfeet Forerunner 965 $449.99 (pinned variant
  is Amp Yellow, not Black); Dell Switch 2 $449.99 (live
  $499.99); Walmart Quest 3 512GB $599.00 (GOLF+ bundle) and
  $749.99 (marketplace SquarElectronix); NFM Superlight 2
  $119.99 (page is the Superlight 2c); Datavision LinkBuds Clip
  $198.00 (care-plan bundle, see above). Unverified: Corsair
  VOID v2 "Revival Series" $59.99 (stage-checkout.corsair.com
  redirects to a staging page that loads blank) — block not
  worked around, row stays feed-reported. Lesson: a mid-batch
  status-check message to the browser task caused it to stop
  after row 5 and report early; the continuation was sent with
  instructions to report only when all rows had verdicts. Do not
  send progress-check messages mid-batch again. The other 124
  moves over $5 in the final diff were not page-checked; they
  stay feed-reported. Pattern note: most rises are still Cyber
  Monday sale prices ending (JBL, HyperX, Razer lines returning
  to list across many merchants at once).
- Lowest-price analysis (final snapshot): 124 models changed
  lowest price. 9 models lost all Meta quotes: apple-macbook-pro-14-proled-xdr
  (was NFM $2,754), apple-watch-se3-40mm (was Apple $249),
  apple-watch-series-12-46mm-gps-dark-bronze (was CDW rows),
  dell-g16-7630-gray (was Walmart $31.99, plainly bogus),
  logitech-g915-x-lightspeed-tactile-black (was B&H $129.99),
  samsung-galaxy-tab-s10-fe-128gb-gray (survives via identified
  Datavision $429), plus three whose only row was falsified in
  this batch: alienware-aw2725d (Dell $269.99 was the DM variant),
  lenovo-legion-pro-5-gen-10-eclipse-black (Nemixram $1,218.99
  was a RAM kit), sony-ps5-1tb (Macy's $1,504.99 was marketplace
  + bundle). 6 models gained quotes: alienware-aw2524hf,
  apple-ipad-air-m4-11, apple-ipad-pro-m5-13,
  hp-960-ergonomic-wireless-keyboard-black,
  hyperx-alloy-origins-60-black,
  samsung-galaxy-ring-size-9-titanium-black.
- Rotation: small-brands patrol (subagent, page fetches, no
  blocks, no live browser needed), 38 models across 21 brands,
  13 changes: Shokz OpenRun Gray Standard $77.95 -> $129.95
  (sale ended); Shokz OpenFit 2 SE Costco $149.99 now
  OutOfStock; Marshall Monitor III ANC Cream $199.99 -> $379.99;
  OnePlus 15 12GB/256GB Infinite Black DELISTED from the US
  store (oneplus.com/us/15 is support-only per the July 16,
  2026 announcement); TCL Q6CH Costco $199.99 -> $299.99 (note:
  Q6CH is a 5.1ch soundbar, not a TV); Harman Kardon Onyx Studio
  9 $299.95 but OutOfStock; Harman Kardon Onyx Studio 8 $99.99
  (new verified official price); Beats Solo Buds Orange $69.99
  (Best Buy); Beats Studio Buds+ Ivory $169.99 (Apple.com);
  GoPro HERO13 Black $429.99 (gopro.com); Hisense M7 75"
  $499.99 (Best Buy; Hisense has no direct US store); Oura Ring
  5 Silver size 8 official $399 confirmed (ouraring.com pricing
  page: Silver/Black $399; Stealth/Brushed Silver $499 —
  resolves the earlier Ulta confusion); Insta360 Ace Pro 2
  Xplorer Bundle (Costco) $309.99 (stock not re-verified).
  Flags: Skullcandy Crusher ANC 2 pinned variant is "Realtree
  EDGE COLORS Drab" $161.99 — no variant literally named
  "Black/Tan" on the page, True Black is $149.99; Crusher Evo
  catalog "Matte Black" vs page "True Black" (same variant ID);
  Nothing Headphone (1) Pro page titled "CMF Headphone Pro"
  though body copy describes ear (1); LG C6 65" LG.com page live
  but no price/stock in fetch, Best Buy $1,399.99 anchor stands.
  Next patrol: Apple (rotation Apple / Sony / Nintendo /
  Logitech / small brands; 2026-12-06 was Sony). MX Master 4
  retailer hunt stays PAUSED (user-nodded 2026-11-18). M6 UPC
  resolved 2026-11-07. DualSense White UPC: no new evidence,
  not re-searched.
- Price history: rebuild added Dec 7 (31 days, 4,816 points).
  The Dec 7 reconstruction equals the merged snapshot exactly
  (193 models, 214 offers). The three history tests re-pinned to
  Dec 7 (coverage_end, days 30 -> 31, xm5 days_with_data 27 ->
  28, history_points 4,623 -> 4,816); the pinned-day design means
  each refresh advances them. Tests 66 passed.
- Watch items: Samy's Pocket 3 rebate expires 12/09/2026 — the
  $373 carry and the $439 KNOWN_BAD entry stay, removal moves to
  2026-12-10. Macy's PS5 Pro page still lists UPC 711719024538
  (second source re-confirmed); UPC decision still awaits user
  nod. Second Macy's PS5 Pro listing $1,969.99 (ID 29725551)
  unchecked. NFM Studio Display two-SKU confusion; Bose
  Lifestyle Ultra $899 / $1,099 standing; Switch 2 carrying
  cases no rows; MacBook Neo has an apple.com row ($699) — still
  zero Meta-feed rows. Walmart IdeaPad 5 2-in-1: $1,779.99
  64GB/2TB row unchecked vs pinned 83GH000AUS. B&H Mac Studio
  pinned 512GB row dropped from the feed (sale ended); only
  higher configs remain. Logitech K380 Dark Grey possibly retired
  from the US consumer catalog. G502 X PLUS page now describes a
  HERO 44K sensor (pinned variant says HERO 25K) — possible
  silent revision, watch item. Builder gaps: feed titles often
  carry no size / switch / color words; (merchant, price) dedupe
  collapses colorways; color check misses URL-only color; config
  check does not parse hz-numbers.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 170 — 2026-12-09: Daily refresh — 77 moves, 15 page-confirmed, 11 falsified, ranking unchanged (193)

- Meta sweep 600/600 OK (11,990 raw listings); the first run
  fetched 594, with 6 CLI timeouts (180 s each): ROG Strix Scope
  II 96 Wireless White, ZenWiFi BT8 3-pack White, ZenWiFi BT10
  1-pack White, TUF Gaming M3 Gen II, 8BitDo SN30 Pro Hall Effect
  G Classic, Xbox Forza Horizon 6 controller. Resume fetched all
  6, 0 failed. No empty raw files. Pre-rebuild snapshot 2,554
  offers / 516 models (prev 2,521 / 516); 84 moves (353 new / 325
  disappeared quotes); pairs 2,365 -> 2,393. Exclusions:
  title-mismatch 6,281, known-bad 156, non-us/blocked 2,363,
  marketplace 293, prev-median-sanity 54.
- Identified stream ran BEFORE the Meta sweep (sequencing from
  2026-12-05): 70 models, 81 offers, 4 skipped (same 404/bundle
  set as 12-03: Beach Camera Kraken V4 Pro, Silarius Buds3 FE
  pack-of-10, Heart Rate Monitors USA Vivoactive 6, Datavision
  Tab S10 FE+). 0 moves — all 80 (model, merchant) pairs
  byte-identical to 12-08.
- Browser verification batch (30 rows: 26 live browser 12:12–
  12:19 PM PST + 4 Walmart rows via the Walmart connector,
  get_product_details, ZIP 95829): 15 CONFIRMED, 11 FALSIFIED
  (+11 KNOWN_BAD, one rebuild), 5 UNVERIFIED. Confirmed cuts:
  Sony ULT Tower 10 Sony $1,199.99 -> $998.00 (confirmed by the
  Sony patrol, not re-checked in the batch), JBL PartyBox 130
  JBL $449.95 -> $349.95, Amazon Echo Time Home Depot $199.99 ->
  $99.99, DJI Osmo Pocket 3 Unique Photo $439.00 -> $373.00, JBL
  Bar 1000 MK2 Walt's $979.99 -> $899.95, Technics EAH-AZ100
  B&H Photo $197.99 -> $147.99, HP OmniBook 3 HP $499.99 ->
  $449.99. Confirmed rises: Samsung HW-Q800F BuyDig $897.99 ->
  $1,199.99, Samsung HW-Q600F Abt $397.99 -> $597.99, Samsung
  S90H 65 ThinkEdu $1,452.99 -> $1,538.99, Oakley Meta HSTN
  Lensabl $399.00 -> $479.00 (Clear/Clear variant; Black/Clear
  is $399.00), Corsair K65 Pro Mini Corsair $99.99 -> $149.99,
  Google Pixel 10 Pro Best Buy $699.99 -> $749.99, Samsung
  Odyssey G9 B&H Photo $950.38 -> $999.99, Razer DeathAdder V4
  Pro NFM $126.99 -> $169.00 (OOS at the shown Omaha store, est.
  arrival Sun 12/20/26). Falsified: Sonos Arc Ultra $1,457.00
  (Era 100 pair surround set; standalone is $1,099.00); Best Buy
  S90H 65 $1,597.99 (TV + 2-Year Amber Protection Plan bundle);
  Macy's Bose Smart Ultra $599.00 (shipped and sold by Beach
  Camera, marketplace); Pro Bike Supply Venu 3S $549.99 (French
  Grey, not Pebble Gray; no Pebble Gray in the store catalog);
  Bass Pro HSTN $399.00 (Prizm Dark Golf Mirror, not
  Clear/Black); ASUS Harpe Ace Extreme live $229.99 (not
  $289.99, Add to Cart disabled); ASUS Azoth X live $228.99
  White (not $213.99 Black). Walmart connector rows, all
  marketplace sellers: JBL PartyBox 130 $280.32 (Cowboy Joe's
  Discount City, "Sold Without Manufacturer Warranty"); JBL Bar
  1300X MK2 $1,449.90 (Walts TV, 2-Year Amber Protection Plan
  bundle); Sony ULT Tower 7 $448.00 (Datavision Computer Video);
  Xbox Series X $1,119.00 (Hooray Store, and the Digital Edition
  White with no disc drive, not the pinned 1TB disc console).
  Unverified: Boolchand PartyBox 520 $770.86 (Cloudflare
  "Attention Required"); Target Echo Time $99.99, PartyBox 130
  $349.99, Echo Dot Max $49.99, Buds4 Pro White $259.99 (all four
  hit Target's "Press & hold" bot check; the Echo Time URL also
  resolves to the Kids' Galactic Grape variant, but price/stock
  could not be verified) — blocks not worked around, rows stay
  feed-reported. Rebuild after the batch removed the 11
  falsified rows from the diff (84 -> 77 moves; 2,554 -> 2,543
  offers; 516 -> 515 models). The other 41 moves over $5 in the
  final diff were not page-checked; they stay feed-reported.
- Lowest-price analysis (final snapshot): 90 models changed
  lowest price. 8 models lost all Meta quotes:
  apple-imac-m6-24-10core-blue, apple-macbook-pro-14-proled-xdr,
  asus-rog-harpe-ace-extreme-black, asus-zenwifi-bt10-1-pack-white,
  dell-g16-7630-gray, keychron-k10-max-black-red,
  lenovo-idea-tab-luna-grey,
  samsung-galaxy-book5-360-15-np750qha-ka1us-gray. 7 models gained
  quotes: apple-ipad-mini-a20-128gb-wifi-starlight,
  apple-macbook-air-13-m5, asus-proart-display-pa279crv,
  google-pixel-watch-4-41mm-matte-black,
  lenovo-legion-go-2-32gb-1tb-eclipse-black,
  lenovo-legion-pro-5-gen-10-eclipse-black,
  microsoft-surface-pro-12-2025-platinum. Harpe Ace Extreme lost
  its only feed row to falsification; its live ASUS price is
  $229.99, not hand-added per standing practice.
- Rotation: Sony patrol (live browser, 10:55–11:00 AM PST), all
  55 models, no blocks. 8 changes, all Sony Electronics:
  WF-1000XM5 $329.99 -> $198.00 sale, ULT FIELD 7 $449.99 ->
  $349.99 sale, ULT TOWER 9 $799.99 -> $699.99 sale, ULT TOWER 7
  $499.99 -> $449.99 sale, ULT Tower 10 $1,199.99 -> $998.00
  sale, INZONE Mouse-A $79.99 -> $99.99 (+$20), INZONE KBD-H75
  $199.99 -> $219.99 (+$20), BRAVIA Theatre Bar 9 $1,399.99
  sale -> $1,499.99 list (sale ended). All else unchanged,
  including WF-C700N still Out Of Stock at $78.00 sale. All 11
  PlayStation Direct items unchanged; PlayStation Portal still
  not verifiable without sign-in (listed $249.00). Next patrol:
  Nintendo. MX Master 4 retailer hunt stays PAUSED (user-nodded
  2026-11-18). M6 UPC resolved 2026-11-07. DualSense White UPC:
  no new evidence, not re-searched.
- Price history: rebuild added Dec 9 (33 days, 5,202 points).
  Dec 9 reconstruction equals merged snapshot exactly (193
  models, 214 offers). Three history tests re-pinned to Dec 9.
  Tests 66 passed.
- Watch items: Samy's Pocket 3 rebate expires TODAY 12/09/2026
  — $373 carry and $439 KNOWN_BAD stay, removal moves to
  2026-12-10. (Unique Photo's confirmed $373 Pocket 3 row is a
  separate offer.) Macy's PS5 Pro page still lists UPC
  711719024538 (second source re-confirmed); UPC decision still
  awaits user nod. Second Macy's PS5 Pro listing $1,969.99 (ID
  29725551) unchecked. NFM Studio Display two-SKU confusion;
  Bose Lifestyle Ultra $899 / $1,099 standing; Switch 2 carrying
  cases no rows; MacBook Neo has an apple.com row ($699) — still
  zero Meta-feed rows. Walmart IdeaPad: $1,779.99 64GB/2TB row
  unchecked vs pinned 83GH000AUS. B&H Mac Studio pinned 512GB
  row dropped from feed (sale ended). Logitech K380 Dark Grey
  possibly retired from US consumer catalog. G502 X PLUS page
  now says HERO 44K (pinned HERO 25K). Builder gaps: feed titles
  often carry no size / switch / color words (G515 Linear,
  Descent Mk3 51mm slip past the title check); (merchant, price)
  dedupe collapses colorways; color check misses URL-only color;
  config check does not parse hz-numbers; same-price variant
  conflation (a genuine price can be dropped when the feed row
  pins the wrong color).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 171 — 2026-12-10: Daily refresh — 94 moves, 19 page-confirmed, 19 falsified, ranking unchanged (193)

- Meta sweep 600/600 OK (11,994 raw listings). The first pass fetched
  405, with 26 CLI timeouts (180 s each) — far above yesterday's 6 —
  before a runtime restart interrupted the run at ~1h50m; one partial
  raw file (google-tv-streamer-4k-porcelain, invalid JSON) was deleted
  and the resume pass fetched the remaining 195, 0 failed. Pre-rebuild
  snapshot 2,544 offers / 517 models (prev 2,543 / 515); 121 moves
  (363 new / 364 disappeared quotes); pairs 2,387 -> 2,386.
  Exclusions: title-mismatch 6,327, known-bad 162, non-us/blocked
  2,370, marketplace 278, prev-median-sanity 58.
- Identified stream ran BEFORE the Meta sweep (sequencing from
  2026-12-05): 70 models, 81 offers, 4 skipped (same 404/bundle set
  as 12-03: Beach Camera Kraken V4 Pro, Silarius Buds3 FE pack-of-10,
  Heart Rate Monitors USA Vivoactive 6, Datavision Tab S10 FE+).
  2 moves (all other 78 pairs identical): Bose SoundLink Max Beach
  Camera $309.00 -> $299.00 and Meta Quest 3S 128GB Beach Camera
  $349.99 -> $314.99 — both page-verified via browser.open (SoundLink
  Max page shows UPC 017817848817, in stock; Quest 3S page shows
  "Save $35", in stock). Note: the Quest 3S config merchant label
  "Meta Store Official" is the label for a Beach Camera store entry;
  left as-is, consistent across days.
- Samy's Pocket 3 scheduled removal (due today): the $373 CARRIED
  entry and the Samys $439.00 KNOWN_BAD entry were removed from the
  builder before the build — the -$66 rebate expired 12/09/2026, so
  $439.00 is the true live price again. The feed now shows $439.00
  at Samy's, Djinyc and Unique Photo; page-confirmed at Samy's and
  Unique Photo (both In Stock, no rebate shown).
- Title/URL triage before the browser batch (+12 KNOWN_BAD, one
  rebuild): Anypromo XB100 $334.24 is titled "4 Custom Sony
  SRS-XB100 Bluetooth Speaker" (4-unit bulk price); Itsworthmore
  MacBook Air 13 M5 $1,099.99 titles a 512GB config (catalog pins
  256GB MDHE4LL/A) on a buyback channel; Highohay Keris II Ace
  Black $207.99 titles/URLs the White variant; Highohay U2725QE
  $648.99 titles "REFURB"; all four Walt's Bar 1000 MK2 rows are
  Amber Protection Plan / HDMI-cable bundles ($924.99 / $979.99 /
  $1,014.99 / $1,019.99); Best Buy WF-1000XM6 $199.99 is the
  "with 3-in-1 Portable Accessory" bundle; Walmart Xbox Series X
  $1,089 is the Digital Edition; Best Buy Pixel 10 Pro carrier rows
  blocked (Verizon $699.99, AT&T $749.99 — the AT&T page shows MPN
  GA09885-US, not the pinned unlocked GA09887-US; carrier-variant
  rule, same as the 11-15 Pixel Watch 4 LTE exclusion). This corrects
  yesterday's reported Best Buy $749.99, which was the AT&T price;
  the lowest is now Victra $1,009.99. Host-block gap found: ar-lb.com
  (Lebanon, 11 rows) and jbl-ca.com (Canada, 2 rows) were missed by
  the non-US filter and are now in BLOCKED_HOSTS.
- Browser verification batch (30 rows live browser 1:29–1:36 PM PST
  + 8 Walmart rows via the Walmart connector, ZIP 95829): 17
  CONFIRMED, 11 FALSIFIED (+11 KNOWN_BAD, second rebuild), 2
  UNVERIFIED. Confirmed cuts: Quest 3S 256GB Beach Camera $449.99 ->
  $404.99, Quest 3S 128GB Abt $349.99 -> $314.99, WH-1000XM4C Sony
  $198.00 -> $178.00 (sale, orig. $299.99), Oakley Meta HSTN Meta
  $399.00 -> $299.25, Ray-Ban Skyler Gen 2 Meta $379.00 -> $284.25,
  Ray-Ban Wayfarer Gen 2 Meta $379.00 -> $306.75, Shokz OpenDots 2
  Shokz $199.95 -> $139.95, Shokz OpenDots Air Shokz $129.95 ->
  $89.95, Fitbit Charge 6 BrandsMart USA $159.95 -> $99.95,
  DualSense Edge RC Willey $199.99 -> $169.00, Echo Show 8 P.C.
  Richard $199.99 -> $99.99, G733 Best Buy $89.99 -> $79.99,
  Scimitar Elite SE Best Buy $139.99 -> $124.99, ThinkPad E16 Gen 3
  B&H Photo $1,249.00 -> $1,152.95 (MFR 21TF001HUS, pinned config),
  tactix 8 47mm AMOLED Cabela's $1,349.98 -> $1,049.98 (the $1,349.98
  was the 51mm variant; $1,049.98 is the correct 47mm price — Add to
  Cart was disabled, so online availability could not be confirmed).
  Confirmed rise: Boombox 4 Scheels $429.95 -> $549.95. Falsified:
  Macy's Lifestyle Ultra $1,698.00 (sold/shipped by Adorama,
  marketplace); Macy's ULT Tower 9 $960.95 (Offer Express,
  marketplace); Walt's Bar 1300X MK2 $1,399.95 (live $1,349.95
  standalone, not hand-added); CDW Echo Show 8 $245.99 (Graphite,
  not Glacier White); Abt Quest 3S 128GB $314.99 ("no longer
  available"); Shokz OpenRun Air 2 $99.95 (feed URL pins variant
  45152908312776, Ice Blue/Standard — the Black $99.95 price is real
  but the row's URL is the wrong color); Bose QC Ultra 2 $349.00
  (Bose sale URL 404s); Anker MagGo $79.99 (Aurora White variant in
  the URL; Black Stone is $79.86 live, not hand-added); Macy's Echo
  Time $169.99 (404); BrandsMart Inspire 3 $69.95 (Morning Glow,
  not Midnight Zen Black); Kohl's DualSense $54.99 (page $74.99,
  "Evolved two-tone design"). Walmart connector rows, all
  marketplace sellers: Xbox Series X $1,099.99 (Ozeal Electronics);
  Tour One M3 $399.00 (Abe's Electronics Center, Blue variant);
  Alarmo $84.99 (Gamechest); WH-1000XM4C $178.00 (Video & Audio
  Center); PartyBox 130 $349.95 (Walts TV); Lift $55.90 (Good Guys
  Electronics); Haste 2 $69.99 (HP via the marketplace, same as the
  11-30 HP 920 precedent); Charge 6 $99.95 (Heart Rate Monitors USA;
  connector price $109.95, not $99.95). Unverified: Target Echo Show
  8 $199.99 and Target WH-CH520 $113.99 (both hit Target's "Press &
  hold" bot check; the CH520 title confirms the listing is the
  headphones + Wood Headphone Display Stand bundle) — blocks not
  worked around, rows stay feed-reported. Rebuild after the batch
  removed the 19 falsified rows from the diff (112 -> 94 moves;
  2,544 -> 2,497 offers; 516 -> 515 models).
- Lowest-price analysis (final snapshot): 92 models changed lowest
  price. 6 models lost all Meta quotes: apple-macbook-air-13-m5
  (its only feed row was the blocked 512GB Itsworthmore row),
  google-pixel-watch-4-41mm-matte-black (its only row was a Spigen
  Parallax case, blocked in the third pass), lenovo-thinkpad-t14-gen-6-black
  (only B&H $1,499 row gone), microsoft-surface-pro-12-2025-platinum
  (only Microsoft $749.99 row gone), microsoft-xbox-wireless-controller-forza-horizon-6-limited-edition
  (only Dvgtcg $89.99 row gone), sony-ps5-1tb (only Macy's $1,462.99
  row gone). 6 models gained quotes: apple-ipad-mini-a17-pro-128gb-wifi-space-gray,
  apple-macbook-pro-14-proled-xdr, hyperx-cloud-alpha-black-red,
  jbl-live-beam-3-black, lenovo-idea-tab-luna-grey,
  samsung-galaxy-ring-size-9-titanium-black. Third-pass fixes: Spigen
  Pixel Watch 4 case blocked; secure.mdg.com (Canada) and sukasa.com
  (Ecuador, Spanish-language storefront) host-blocked — the builder's
  is_non_us matches hosts exactly, so the bare mdg.com entry did not
  catch secure.mdg.com and the exact host had to be added (builder
  gap noted). Best Buy Access Controller $59.99 page-verified (sold
  by Best Buy, "Save $30", comp $89.99, holiday deal ends Dec 10).
  The other 27 moves over $5 in the final diff were not page-checked;
  they stay feed-reported.
- Rotation: Nintendo patrol (live browser, 10:58–11:08 AM PST), all
  18 models, no blocks. 16 verified; 2 not found. Changes vs the
  prior Nintendo patrol: Switch Lite Turquoise back In Stock at
  Nintendo direct ($229.99); Switch Pro Controller now Sold Out at
  Nintendo direct ($79.99); Switch 2 Dock Set $124.99 in stock;
  Switch 2 Camera $54.99 in stock. N64 Controller ($54.99) and
  GameCube Controller ($69.99) still NSO-gated (sign-in required,
  stock not verifiable). Alarmo $109.99 on the Alarmo page, but the
  Black variant still cannot be confirmed (no Black selector, main
  image is the red Alarmo). Both Switch 2 carrying cases still not
  found on the US site (plain Carrying Case & Screen Protector and
  All-in-One Carrying Case BEEADECAA). All other 14 priced items
  unchanged, no sale wording. Next patrol: Logitech. MX Master 4
  retailer hunt stays PAUSED (user-nodded 2026-11-18). M6 UPC
  resolved 2026-11-07. DualSense White UPC: no new evidence, not
  re-searched.
- Price history: rebuild added Dec 10 (34 days, 5,395 points).
  Dec 10 reconstruction equals merged snapshot exactly (193 models,
  214 offers). Three history tests re-pinned to Dec 10. Tests 66
  passed.
- Watch items: Macy's Xbox Series X $966.99 unchecked (marketplace-prone
  merchant, now the model's lowest after the Mdg block); Macy's PS5
  Pro page still lists UPC 711719024538 (second source re-confirmed);
  UPC decision still awaits user nod. Second Macy's PS5 Pro listing
  $1,969.99 (ID 29725551) unchecked. NFM Studio Display two-SKU
  confusion; Bose Lifestyle Ultra $899 / $1,099 standing; Switch 2
  carrying cases no rows; MacBook Neo has an apple.com row ($699) —
  still zero Meta-feed rows. Walmart IdeaPad: $1,779.99 64GB/2TB row
  unchecked vs pinned 83GH000AUS. B&H Mac Studio pinned 512GB row
  dropped from feed (sale ended). Logitech K380 Dark Grey possibly
  retired from US consumer catalog. G502 X PLUS page now says HERO
  44K (pinned HERO 25K). iPhone 17 Pro entries: the 12-07 Apple
  patrol noted iPhone 17 Pro Silver / 17 Pro Max Cosmic Orange
  unavailable at apple.com ("replaced by iPhone 18 Pro") — catalog
  fate is a user decision, not taken here. Builder gaps: feed titles
  often carry no size / switch / color words (G515 Linear, Descent
  Mk3 51mm slip past the title check); (merchant, price) dedupe
  collapses colorways; color check misses URL-only color; config
  check does not parse hz-numbers; same-price variant conflation;
  is_non_us matches BLOCKED_HOSTS exactly, so subdomain hosts need
  their own entry.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 172 — 2026-12-11: Mac expansion (16 added) + all phones removed (10), user-approved

- User nod 2026-12-11 00:26 PT: all 16 Mac candidates from
  MAC_EXPANSION_CANDIDATES_2026-12-11.md added, all 10 phones
  removed. Catalog 600 → 606; verified 256 → 270; pending
  344 → 336. Commit 217437ba (catalog + test count pins), then
  identifier_history regenerated (631 models incl. retired,
  73 catalog commits), site snapshot + site rebuilt.
- Add-time live re-verification (2026-12-11 ~00:27 PT, read-only,
  seller-direct US pages only, no Amazon): 12 of 16 at candidate
  price and In Stock (B&H / Best Buy); Studio M5 Ultra $5,499
  B&H PreOrder (Best Buy $5,499 Sold by Best Buy, JSON-LD
  InStock, unattributed 'Sold Out' string noted); PROLED 14
  M5 Max $4,499 B&H Special Order 2-4 weeks. Four holiday
  prices had ended and notes record live prices instead: Air 13
  24GB/1TB Best Buy $1,499 → $1,699 (lowest live B&H $1,549);
  Air 15 24GB/1TB $1,749 → $1,999 (Best Buy and B&H); Neo
  Indigo $649 → $699; Neo Silver 512GB $749 → $799.
- Identifiers: all 16 UPCs dual-US-source verified. The 11
  single-source candidates gained second sources at add time
  (Micro Center, Adorama UPC Codes, Datavision, A5IT); the 2
  pending candidates resolved (Neo 512GB Silver UPC
  195950851335 B&H + Datavision; PROLED 14 M5 Max UPC
  195951196275 Adorama + Datavision). Neo Indigo second source
  is Datavision's authorized-dealer listing of the same bare
  UPC (open-box row; caveat recorded in identifier_sources).
  No identifiers invented or copied across colour/storage/
  region/bundle; AppleCare+ kit codes excluded throughout.
- Phones removed: Pixel 10a, Moto G Stylus/Power 2025, Edge
  2026, iPhone 17 Pro / 17 Pro Max / Air, Galaxy Z Flip8, Pixel
  10 Pro, OnePlus 15 (8 pending, 2 verified). Site snapshot
  meta after rebuild: 606 models, 270 verified / 336 pending,
  2,665 offers, 212 matched, 191 verified-ranking models
  (193 → 191, matched 214 → 212). New Macs have no identified
  quotes in the snapshot streams yet, so none is ranked until
  collection reaches them. Price history follows the current
  catalog: retired phone rows drop out (194 → 192 history
  models, 5,395 → 5,357 points, still 34 days). Identifier
  history keeps the retired phone timelines (631 models).
- Tests: count pins updated to the new catalog truth (606/270/
  336, pending set minus 8 phones, Dec 10 history 191/212,
  history pages 192/5,357/802, identifier timeline as-of
  2026-12-11); no assertion weakened. 66 passed.
- Kindle pin unchanged (B0CFPL6CFY). No DECISIONS.md changes,
  no Amazon touch, no spending, no registrations, no purchases.

## 173 — 2026-12-11: Daily refresh — 95 moves, 15 page-confirmed, 28 falsified, ranking unchanged (191)

- First refresh on the 606-model catalog (16 Macs in, 10 phones out,
  entry 172). Meta sweep 606/606 OK, 0 failed, run as four parallel
  shards (sweep_shard.py in goal hidden_files) — no 180 s timeouts,
  unlike the sequential 12-10 run. 12,116 raw listings. Final
  snapshot 2,492 offers / 514 models (prev 2,497 / 515); 95 moves
  (54 cuts, 41 rises; 61 over $5), 423 new / 447 disappeared quotes;
  pairs 2,350 -> 2,326. Exclusions (final rebuild): title-mismatch
  6,426, known-bad 181, non-us/blocked 2,366, marketplace 308,
  prev-median-sanity 53.
- Identified stream: 69 models, 80 offers, 5 skipped (usual four
  plus ShopCGX Xbox Series X 1TB 404 — that identified quote is
  gone; model still has Meta-feed rows). 0 price moves; all 79
  surviving pairs identical.
- New Macs: 12 of 16 gained Meta-feed suspected quotes (iMac M6
  12-core pair, mini M5 Pro + M6 24GB, Studio M5 Ultra, Air 15 M5,
  Neo pair, Pro 14 M5 Pro, PROLED 14 M5 Max, PROLED 16 M5 Max,
  plus iMac 10-core already present); 4 still zero quotes (Pro 16
  M5 Max Silver, PROLED 16 M5 Pro, Air 13/15 24GB/1TB top tiers).
  No identified quotes for any new Mac yet, so verified ranking
  unchanged: 191 models, 212 matched. Site snapshot: 606 models,
  2,694 offers, 535 models with offers.
- Title/URL triage before the browser batch (+10 KNOWN_BAD):
  Highohay U4025QW REFURB; Crutchfield Marshall Monitor III Black
  URL vs pinned Cream; Cabela's tactix Solar vs pinned AMOLED;
  B&H G515 Linear 920_012536 vs pinned Tactile; Skullcandy
  Crusher 720 vs Evo; Best Buy Inspire 3 Morning Glow; Thelemonprint
  MagGo Slim; Lensabl Ray-Ban Transitions; Nothing CMF Headphone
  Pro; Walmart Era 100 Sl.
- Browser verification batch (32 rows live browser 11:13–11:22 AM
  PST + 4 Walmart rows via connector, ZIP 95829): 13 + 2 CONFIRMED,
  16 + 2 FALSIFIED (+18 KNOWN_BAD, second rebuild), 3 UNVERIFIED.
  Confirmed cuts: Arc Ultra Crutchfield $849, Bose Soundbar 600
  Best Buy $599.95, ZenWiFi BT10 2-pack ASUS $579.99, Quest 3S
  256GB B&H $404, WF-1000XM5 P.C. Richard $248, AeroFit 2 Velotric
  $129.99, K2 HE Special Keychron $139.99, PULSE Explore Best Buy
  $119.99, Echo Show 8 Best Buy $99.99, SoloCast 2 Walmart $49.47,
  tactix 8 Bass Pro $1,049.98. Confirmed rises: ThinkPad E16 B&H
  $1,249 (holiday price ended), Astro A50 Gen 5 Ultimateears
  $299.99, MDR-MV1 Vintage King $419.99, Huntsman V3 Pro Walmart
  $249.99. Falsified highlights: B&H Mac Studio $2,799 is 36GB/1TB
  (Z1U4000E5), not pinned 36GB/512GB — the feed's $5,299 -> $2,799
  "move" was a config swap, and the surviving B&H row is $5,899;
  JBL Bar 500 Best Buy live $422.99; Boombox 4 Scheels live
  $549.95; Echo Show 8 P.C. Richard live $99.99 (feed reversed);
  EAH-AZ100 Macy's sold by Panasonic; MagGo $209.98 bundle kit;
  HSTN $479 Transitions Grey; Corsair staging storefront
  (stage-checkout.corsair.com); Target Anker dock + WH-CH520
  marketplace; Walmart Inspire 3 POD TECH + INZONE Buds Video &
  Audio Center marketplace. Unverified: Authentics 200 Urban
  Outfitters (DataDome), Kindle Paperwhite Target $129.99
  (press-and-hold), Instinct 3 Summit Racing (blank). Other 40
  moves over $5 not page-checked, feed-reported.
- Lowest-price analysis (final snapshot): 102 models changed lowest
  price. Lost all Meta quotes (excl. 8 removed phones): V30i,
  MacBook Pro 14 PROLED XDR (pre-existing model), K70 Pro TKL,
  Fenix 8 pair, Venu 4, Vibe Flex 2, Idea Tab, Headphone (1) Pro,
  OpenRun, PS5 Pro (NFM $899.99 + Macy's rows both gone from feed).
  Gained: 12 new Macs (above), Air 15 M5, Watch SE3 40mm, ZenWiFi
  BT10 1-pack, ThinkPad T14 Gen 6, Surface Laptop 15, Galaxy Book5
  360, Tab S10 FE, PS5 1TB.
- Rotation: Logitech patrol (live browser 10:59–11:12 AM PST), all
  42 models, no blocks. 21 price changes vs 2026-12-04: G915 X
  $159.99, G915 X TKL $139.99, G515 Tactile back in stock $89.99
  (daily deal ends tonight), MX Mechanical $149.99, MX Master 4
  $99.99, Superlight 2 / DEX $129.99, Anywhere 3S $69.99, POP Keys
  $79.99, Superlight 2c $119.99, K950 $69.99, MX Vertical $74.99;
  rises Yeti GX $169.99, Astro A50 Gen 5 $299.99, PRO X3 $249.99,
  PRO X 2 $229.99, SUPERSTRIKE $179.99, G502 X wired back in stock
  $49.99; G733 back in stock $79.96. K380 still not found; G435
  still OOS; Zone Vibe 125 stock still not stated. Next patrol:
  small brands. MX Master 4 retailer hunt stays PAUSED. M6 UPC
  resolved 2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 11 (35 days, 5,548 points, 192
  models). Dec 11 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). Three history tests re-pinned to
  Dec 11. Tests 66 passed.
- Watch items: PS5 Pro zero Meta rows today (Macy's UPC decision
  still awaits user nod); Kindle Target $129.99 unverified behind
  bot check (pin unchanged B0CFPL6CFY); Mac Studio B&H surviving
  row $5,899 unchecked; Authentics 200 Urban Outfitters $379.95
  unverified; new Macs suspected-only until identified collection
  reaches them; Macy's Xbox Series X $966.99 still unchecked;
  NFM Studio Display two-SKU confusion; Bose Lifestyle Ultra
  standing; Switch 2 carrying cases no rows; Walmart IdeaPad
  $1,779.99 unchecked; Logitech K380 possibly retired; G502 X
  PLUS HERO 44K vs pinned 25K.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 174 — 2026-12-12: Daily refresh — 45 moves, 27 page-confirmed, 28 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,114 raw
  listings. Final snapshot (after verification rebuild) 2,465
  offers / 518 models (prev 2,492 / 514); 45 moves (20 cuts, 25
  rises; 30 over $5), 482 new / 487 disappeared quotes; pairs
  2,326 -> 2,321. Exclusions (final rebuild): title-mismatch 6,429,
  known-bad 178, non-us/blocked 2,431, marketplace 287,
  prev-median-sanity 50.
- Identified stream: 69 models, 80 offers, 5 skipped (usual set
  incl. ShopCGX Xbox 404). 2 price moves: Samsung Buds4 Datavision
  $179.99 -> $129.00, Buds4 Pro $249.99 -> $199.99. Verified
  ranking unchanged: 191 models, 212 matched. Site snapshot: 606
  models, 2,663 offers, 537 models with offers. Note: first
  identified run hit the worker's 600 s timeout and was relaunched
  without one; completed normally.
- Title triage (+2 KNOWN_BAD): Bass Pro tactix 8 Solar (AMOLED
  pinned); Best Buy S90H 65 bundle with 6-year protection plan.
- Browser verification batch (44 rows, 11:04–11:16 AM PST) + 10
  Walmart rows via connector (ZIP 95829): 26 + 1 CONFIRMED, 17 + 9
  FALSIFIED (+26 KNOWN_BAD, second rebuild), 1 UNVERIFIED.
  Confirmed cuts: ZenWiFi BT8 2-pack ASUS $449.99, ULT Tower 9
  Electronic Express $698, HERO13 Gomacstar $429.99, Scope II 96
  Best Buy $125, Tour Pro 3 Scheels $229.95, G915 X Lenovo/Best Buy
  $159.99, G515 Lenovo $89.99, ThinkPad E16 B&H $1,152.95, WHOOP
  5.0 Peak Best Buy $203, MX Keys Mini Lenovo $79.99, K950 Best Buy
  $69.99, WH-1000XM4C NFM $177, Magic Trackpad MelroseMac $129.
  Confirmed rises: PROLED 16 M5 Max Best Buy $4,799 (yesterday's
  $539 was feed noise), Bose Lifestyle Ultra Best Buy $2,346, Tour
  One M3 Best Buy $399, Tab S10 Lite Best Buy $399.99, PULSE
  Explore Best Buy $159.99 (sale ended), Echo Hub Best Buy
  $179.99, Viper V3 Pro Electronic Express $159.99 / NFM $129.99,
  PartyBox 130 Crutchfield $349.95, Anker Prime 20K Patapata
  $364.49, Joy-Con 2 grip Walmart $39.88 (Walmart.com). Falsified
  highlights: B&H Mac Studio $3,299 is 36GB/2TB (config swap
  again); CDW T14 Gen 5 call-for-price; Macy's T16 sold by
  Velztorm; Dick's Forerunner 965 live $449.99; Scheels Oura $499
  is Stealth; Scheels Charge 6 Black live $139.95; Oakley SI
  login-only; Grivet Forerunner 165 Mist Grey; Crutchfield
  WF-1000XM6 live $248; Best Buy HERO LIT sold by Abe's; Macy's
  Huntsman TKL sold by TRG Warehouse; ASUS Harpe II Ace White;
  Staples G309 live $54.99 OOS; B&H Magic Keyboard Black Keys;
  Electronic Express PULSE Explore live $149.99; Lenovo MX Anywhere
  3S Black; Macy's MDR-MV1 unavailable; Walmart Xbox X/S, Tune
  770NC, DeathAdder, G733, G335, G502 HERO all marketplace;
  Walmart Huntsman row is Tenkeyless, Crusher ANC 2 is All Love.
  Unverified: Odyssey G9 G91F Target $899.99 (press-and-hold; page
  text hints Beach Camera marketplace).
- Lowest-price analysis (final snapshot): 102 models changed lowest
  price. Lost all Meta quotes: MacBook Pro 14 M5 Pro, Watch SE3
  40mm, HP Victus 15, HyperX Alloy Origins 60, HyperX Cloud Alpha,
  ThinkPad T14 Gen 6, PRO X 2, Switch 2 carrying case, Galaxy Book5
  360. Gained: Alienware AW2725D, Air 15 M5 24GB/1TB, Pro 14 M5
  Max, PROLED 16 M5 Pro, Dell G16, Fenix 8 47mm, Venu 4, Vibe Flex
  2, Idea Tab, Surface Pro 12, Cobra Pro, Shokz OpenRun, PS5 Pro
  (back in feed).
- Rotation: small-brands patrol (subagent, page fetches, ~11:05 AM
  PST). Changed vs 2026-12-07: Shokz OpenRun Grey $129.95 ->
  $89.95 (sale back); Harman Kardon Onyx Studio 9 $299.95 OOS ->
  $284.95 in stock; Hisense M7 75" Best Buy $499.99 -> $529.99;
  GoPro HERO13 $429.99 unchanged, stock just-flipped. Unchanged:
  OpenFit 2 SE Costco $149.99 OOS, Beats Solo Buds $69.99, Studio
  Buds+ $169.99, Oura Silver $399, Onyx Studio 8 $99.99, OnePlus 15
  still no US store page. Not freshly verifiable: Marshall Monitor
  III Cream, TCL Q6CH Costco, Insta360 Ace Pro 2 bundle. List-only
  candidates: GoPro MAX2 $299.99 sale, Beats 360 $349.99,
  Powerbeats Fit $199.99, OnePlus 15R (no US price). Next patrol:
  Apple. MX Master 4 retailer hunt stays PAUSED. M6 UPC resolved
  2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 12 (36 days, 5,739 points, 192
  models). Dec 12 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). Three history tests re-pinned to
  Dec 12. Tests 66 passed. Eval: 606 models, 270 verified, 518
  with quotes, 2,465 suspected.
- Watch items: PS5 Pro back in Meta feed (Macy's UPC decision still
  awaits user nod); Odyssey G9 Target $899.99 unverified, likely
  Beach Camera marketplace; Kindle Target $129.99 still unverified
  behind bot check (pin unchanged B0CFPL6CFY); Mac Studio B&H
  config swaps continue ($2,799 1TB, $3,299 2TB — pinned 512GB row
  still not seen at B&H); Authentics 200 Urban Outfitters $379.95
  unverified; new Macs suspected-only until identified collection
  reaches them; Macy's Xbox Series X $966.99 still unchecked; NFM
  Studio Display two-SKU confusion; Bose Lifestyle Ultra standing;
  Logitech K380 possibly retired; G502 X PLUS HERO 44K vs pinned
  25K; Marshall Monitor III Cream price needs live-browser check.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 175 — 2026-12-13: Daily refresh — 47 moves, 21 page-confirmed, 37 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,108 raw
  listings. Final snapshot (after verification rebuild) 2,424
  offers / 505 models (prev 2,465 / 518); 47 moves (21 cuts, 26
  rises; 32 over $5), 334 new / 374 disappeared quotes; pairs
  2,321 -> 2,281. Exclusions (final rebuild): title-mismatch 6,355,
  known-bad 205, non-us/blocked 2,519, marketplace 313,
  prev-median-sanity 51.
- Identified stream: 69 models, 80 offers, 5 skipped (usual set
  incl. ShopCGX Xbox 404). 4 price moves: HyperX Cloud III S
  Wireless $179.99 -> $129.99, Alloy Rise 75 $99.99 -> $169.99,
  QuadCast 2 S $119.00 -> $149.99, Samsung Buds4 Datavision
  $129.00 -> $129.99. Verified ranking unchanged: 191 models, 212
  matched. Site snapshot: 606 models, 2,629 offers, 526 models
  with offers.
- Browser verification batch (54 rows, ~11:04 AM PST) + 9 Walmart
  rows via connector (ZIP 95829): 21 CONFIRMED, 37 FALSIFIED (+37
  KNOWN_BAD, second rebuild), 5 UNVERIFIED; Walmart 0 confirmed.
  Confirmed cuts: Arc Ultra Sonos $849, Harpe II Ace ASUS $114.99,
  PRO X2 Superstrike BrandsMart $129.99, Viper V3 Pro NFM $99,
  BlackWidow V4 X BrandsMart $99.99, Cloud II HyperX $59.99,
  SoloCast 2 HyperX/HP $49.99, 35W adapter Adorama $69. Confirmed
  rises: Cloud Alpha Wireless HyperX $199.99, Cloud Alpha 2 HyperX
  $299.99, Alloy Rise 75 HyperX $169.99, QuadCast 2 S HyperX/HP
  $149.99, VG27AQ3A Beach Camera/BuyDig $289.99, Bar 1300XMK2
  Walt's $1,349.95, FRAME 4000D B&H $119.99, Kraken V4 Best Buy
  $179.99, Lift Logitech $79.99, Magic Keyboard numeric Best Buy
  $179.99. Falsified highlights: B&H Mac Studio Ultra $2,299 is M5
  Max 36GB/512GB (config swap again); Best Buy Bose Lifestyle
  Ultra $1,798 sold by Adorama; HP OmniBook page 14-hy0017nr not
  pinned hz0788dx; Cabela's tactix 8 Applied Ballistics; Best Buy
  HERO13 $749.99 lens bundle; Bose SoundLink Max Citrus variant;
  Urban Outfitters Authentics 200 OOS; Scheels Edge 850 live
  $499.99; B&H ThinkPad E16 wrong config; ASUS RT-BE58U OOS; Best
  Buy Stealth Pro II PS version; HP Cloud Alpha 2 MPN mismatch;
  HyperX QuadCast Frost variant; Road Runner Forerunner 165 live
  $199.99; B&H Technics AZ100 live $147.99; Soundcore Sleep A30
  sold out/no Black; Best Buy HP 920 + Cloud II sold by HP Inc;
  Staples G309 OOS; Scheels Skyler Chalky Grey; HyperX Cloud III
  Black-Lavender wired URL; Anker MagGo sold out; Haste 2 White
  variant; MelroseMac Trackpad Lightning slug; HSN AirPods 4 ANC
  bundle; Solaris Japan non-US. Walmart all marketplace/variant:
  Xbox X PrimeGear Digital, Oura Stealth Size 9, HP 960/920 HP
  storefront, Cloud Alpha 2 CFG Broker, DJI Creator combo, Lift
  Classy Outfit, Approach S72 OOS, Magic Keyboard Datavision.
  Unverified: Stealth Pro II Turtlebeach, Viper V3 Pro + BlackShark
  V3 Electronic Express, HERO LIT Samy's, HP 710 (429).
- Lowest-price analysis (final snapshot): 87 models changed lowest
  price. Lost all Meta quotes: Alienware AW2725D, iPad mini A20,
  Air 15 M5 24GB/1TB, Pro 14 M5 Max, PROLED 16 M5 Pro, ProArt
  PA279CRV, Gladius IV Ace, Dell G16, Fenix 8/9, HP 920/960, Omen
  Transcend 14, Cloud III + Cloud III Black-Red, Vibe Flex 2, G915
  X, Surface Laptop 13, Huntsman V3 Pro TKL, Wolverine V3 TE,
  Galaxy Ring 9. Gained: PROLED 14 XDR, K70 Pro TKL, Fenix 8 Solar
  Sapphire, Victus 15, Alloy Origins 60, Keychron K10 Max, PRO X 2
  Lightspeed, Galaxy Book5 360.
- Rotation: Apple patrol (subagent, page fetches, 10:53-10:58 AM
  PST). All 57 Apple models checked; no price/stock change vs
  2026-12-08; same 3 delisted (iPad mini A17 Pro, AirPods 4 ANC,
  Watch Ultra 3); Dec 12 snapshot iPad mini A17 Pro Apple row $599
  is stale feed data; all 16 new Macs live at list on apple.com;
  12 zero-offer models in stock on apple.com (feed gap); Magic
  Keyboard Touch ID MXCK3LL/A still 404 (live MJLY4LL/A $149),
  HomePod 2 variant MPN MQJ73LL/A now search-redirects (live
  MDEW4LL/A $349). List-only candidates: AirPods 5 Wireless
  Charging $149, Vision Pro $3,699, Magic Keyboard iPad Pro 11
  $299. Next patrol: Sony. MX Master 4 retailer hunt stays PAUSED.
  M6 UPC resolved 2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 13 (37 days, 5,930 points, 192
  models). Dec 13 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). Three history tests re-pinned to
  Dec 13. Tests 66 passed. Eval: 606 models, 270 verified, 505
  with quotes, 2,424 suspected.
- Watch items: PS5 Pro Macy's UPC decision still awaits user nod;
  Odyssey G9 Target $899.99 unverified; Kindle Target $129.99
  still unverified behind bot check (pin unchanged B0CFPL6CFY);
  Mac Studio B&H config swaps continue (Ultra row now also
  swapped); iPad mini A17 Pro stale Apple row in feed; Magic
  Keyboard Touch ID + HomePod 2 MPN flags await identifier
  re-check (catalog untouched); new Macs suspected-only until
  identified collection reaches them; Macy's Xbox Series X $966.99
  still unchecked; NFM Studio Display two-SKU confusion; Bose
  Lifestyle Ultra standing; Logitech K380 possibly retired; G502
  X PLUS HERO 44K vs pinned 25K; Marshall Monitor III Cream price
  needs live-browser check.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 176 — 2026-12-14: Daily refresh — 82 moves, 32 page-confirmed, 38 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,109 raw
  listings. Final snapshot (after verification rebuild) 2,380
  offers / 512 models (prev 2,424 / 505); 82 moves, 380 new / 415
  disappeared quotes; pairs 2,281 -> 2,246. Exclusions (final
  rebuild): title-mismatch 6,389, known-bad 237, non-us/blocked
  2,464, marketplace 329, prev-median-sanity 54. Pre-verification
  diff was 114 moves (76 cuts, 38 rises; 96 over $5).
- Identified stream: 69 models, 80 offers, 5 skipped (usual set
  incl. ShopCGX Xbox 404). 4 price moves, all cuts: Bose SoundLink
  Flex 2 Beach Camera $149 -> $119, SoundLink Plus Beach Camera
  $219 -> $199, Galaxy Watch Ultra2 Datavision $699.99 -> $679.99,
  LinkBuds Clip Datavision $198 -> $159. Verified ranking
  unchanged: 191 models, 212 matched. Site snapshot: 606 models,
  2,581 offers, 528 models with offers.
- Browser verification batch (96 rows over $5, four parallel
  subagents, Walmart rows via connector): 32 CONFIRMED, 38
  FALSIFIED (+38 KNOWN_BAD, rebuild), 26 UNVERIFIED (incl. 5
  browser.open 429s not retried, Sony Electronics 403s, Sam's Club
  bot wall). Confirmed cuts incl. Odyssey G9 G91F B&H $649.99,
  HW-Q600F Lowes $400, ULT FIELD 7 Focus $348, Echo Show 8 Target
  $99.99, Yeti GX Logitech $89.99, KBD-H75 Focus $218, K65 Pro
  Mini Best Buy $79.99, A50 Gen 5 Logitech $229.99, LinkBuds Clip
  Sony $148 (patrol-corroborated), ULT WEAR $128 (Beach Camera +
  Best Buy). Confirmed rises incl. Odyssey G73SH Walt's $1,099.99,
  Mac mini M5 Pro B&H $1,799 (exact config), ULT FIELD 7 RC Willey
  $499.99, DualSense Edge Best Buy $199.99 (PS Direct $169 deal
  ended 12-14 11:59 AM PT). Falsified highlights: B&H Mac Studio
  M5 Max $5,299 is 64GB/4TB config swap; B&H Mac mini M6 $999 is
  16GB/256GB; Bose Soundbar 600 Best Buy $798 bundle sold by
  Adorama; HP OmniBook Best Buy Mica Silver sold by HP Inc;
  Surface Laptop NFM live $2,199.99 unavailable; Stealth Pro II
  Target PC variant / GameStop OOS; G515 Target sold by antonline;
  Beats Buds+ Target Transparent; ASUS Azoth X White / Delta II
  Black / Harpe II Ace live $89.99; Quest 3s Nycmbeshop sold out;
  JBL Walt's bundle $1,449.90; Yeti GX Best Buy Yeticaster bundle;
  Era 100 Sonos is Era 100 SL; WF-C710N Macy's sold by Beach
  Camera; DualSense Walmart Cosmic Red; Elite Series 2 CDW Core /
  Walmart third-party; Xbox X Walmart PrimeGear Digital; A50 X
  Abt live $399.99; Keychron Q1 HE White/Lime; Tab S10 FE CDW
  AT&T 5G; Anker Space 2 Pro marketplace both stores; 140W
  Primetechsupport Amazon affiliate link.
- Lowest-price analysis (final snapshot): 114 models changed
  lowest price; 8 lost all Meta quotes, 15 gained.
- Rotation: Sony patrol (subagent, page fetches). Coverage 35/55
  with fresh evidence, 20 unverified (Sony Electronics stale
  cache / 403, PS Direct per-item stock not extractable). 3
  confirmed drops vs 2026-12-09 (Sony holiday sale): ULT WEAR
  $148 -> $128, WH-1000XM4C $198 -> $178, LinkBuds Clip $198 ->
  $148. BRAVIA Theatre Bar 9 Sony-direct re-sale unconfirmed
  (retailers $1,398.99-1,399.99). List-only candidates: WH-CH730N
  $98, BRAVIA Theater Bar 5 $249.99, Theater System 6 $549.99,
  ULT TOWER 9AC $548, INZONE M10S II/M9 II/H6 Air, 1000X THE
  COLLEXION $649.99, DualSense Sterling Silver $79 / 007 LE $84.
  Next patrol: Nintendo. MX Master 4 retailer hunt stays PAUSED.
  M6 UPC resolved 2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 14 (38 days, 6,121 points, 192
  models). Dec 14 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). Three history tests re-pinned to
  Dec 14. Tests 66 passed. Eval: 606 models, 270 verified, 512
  with quotes, 2,380 suspected.
- Watch items: surfaced next-lowest feed rows unverified (Victus
  Walmart $1,497, Mac mini M6 24GB B&H $1,199, Xbox Series S
  Macy's $1,141.99, Studio Display Sam's Club $2,299 bot-walled);
  PS5 Pro Macy's UPC decision still awaits user nod; Odyssey G9
  Target $899.99 unverified; Kindle Target $129.99 still
  unverified behind bot check (pin unchanged B0CFPL6CFY); Mac
  Studio B&H config swaps continue; Magic Keyboard Touch ID +
  HomePod 2 MPN flags await identifier re-check (catalog
  untouched); new Macs suspected-only until identified collection
  reaches them.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 177 — 2026-12-15: Daily refresh — 55 moves, 20 page-confirmed, 33 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,117 raw
  listings. Final snapshot (after verification rebuild) 2,373
  offers / 515 models (prev 2,380 / 512); 55 moves (36 cuts, 19
  rises), 379 new / 385 disappeared quotes; pairs 2,246 -> 2,240.
  Exclusions (final rebuild): title-mismatch 6,323, known-bad 263,
  non-us/blocked 2,556, marketplace 306, prev-median-sanity 51.
  Pre-verification diff was 83 moves (53 cuts, 30 rises; 66 over
  $5).
- Identified stream: 68 models, 78 offers, 7 skipped (BrandsMart
  Switch 2 + WH-1000XM5 JSON newly 404, joining the usual set).
  First collection hit the 550 s worker timeout with no file;
  relaunched clean and completed. 3 price moves: HyperX QuadCast
  2 S $149.99 -> $119.00, Sony INZONE H5 Datavision $118 -> $128,
  HyperX Cloud III S Wireless $129.99 -> $129.49. Verified ranking
  unchanged: 191 models, 212 matched. Site snapshot: 606 models,
  2,570 offers, 535 models with offers.
- Browser verification batch (66 rows over $5, three parallel
  subagents, Walmart rows via connector): 20 CONFIRMED, 33
  FALSIFIED (+26 KNOWN_BAD + Boolchand host block, rebuild), 13
  UNVERIFIED (Sam's Club bot wall, fetch 429s not retried, pages
  with no extractable price). Title/URL triage of new quotes added
  19 more KNOWN_BAD (wrong color/model, bundles, accessories,
  restricted/non-US channels). Boolchand proven Sint Maarten
  (boolchand.com, +1 721): host-blocked, removing all 17 of its
  snapshot rows. Confirmed cuts incl. Arc Ultra Audioadvice $849,
  ROG Strix XG27ACDMS ASUS $449.99 (OutOfStock), Studio Display
  2026 B&H $1,499, Yeti GX B&H $89.99, A50 Gen 5 B&H $229.99,
  G502 X Plus B&H $119.99, QuadCast 2 S $119, G305 B&H $29.99,
  Viper V3 HyperSpeed Best Buy $42.99. Confirmed rises incl.
  Surface Pro 12 P.C. Richard $1,049 (OutOfStock), Xbox Series X
  J&L Game $1,499.99, DualSense Edge GameStop $199.99. Falsified
  highlights: B&H Mac Studio Ultra $3,299 M5 Max 36GB/2TB config
  swap; B&H Mac mini 24GB $779 is 16GB/256GB; B&H HERO13 $749.99
  lens-collection kit; ThinkPad T16 Macy's $2,479 is 32GB config;
  Home Depot S90H page $1,597.99; Scheels Edge 840 $449.99 is
  strikethrough; Best Buy Joy-Con 2 grip is NEXT-brand; Macy's
  Authentics 300 / LinkBuds Clip third-party; Walmart Delta II /
  Charge 6 / Pro X3 / PS5 Pro / Victus marketplace sellers;
  Walmart Huntsman $149.99 is TKL variant.
- Lowest-price analysis (final snapshot): 93 models changed lowest
  price; 10 lost all Meta quotes, 13 gained.
- Rotation: Nintendo patrol (subagent, page fetches). Coverage
  16/18 verified on nintendo.com US pages, 2 not found (unchanged:
  Switch 2 carrying cases). Zero price changes vs 2026-12-10.
  Switch OLED White/Neon, Switch Lite Turquoise, Switch Neon flip
  In stock -> OutOfStock in JSON-LD availability; 12-10 used
  live-browser Add-to-cart, so sell-outs are unconfirmed pending a
  live check. No delistings. List-only candidates: Joy-Con 2 Light
  Purple/Light Green, Plush Pouch (Kirby), Switch 2 Cable Cover,
  Game Card Case Set of 5, Virtual Boy stand/bracket (prices
  unverified). Next patrol: Logitech. MX Master 4 retailer hunt
  stays PAUSED. M6 UPC resolved 2026-11-07. DualSense White UPC:
  no new evidence.
- Price history: rebuild added Dec 15 (39 days, 6,312 points, 192
  models). Dec 15 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). Three history tests re-pinned to
  Dec 15. Tests 66 passed. Eval: 606 models, 270 verified, 515
  with quotes, 2,373 suspected.
- Watch items: surfaced next-lowest feed rows unverified (Mac
  Studio Ultra B&H $3,799 after $3,299 falsified, Mac mini 24GB
  B&H $1,099, Series S Macy's $1,074.99, Studio Display Sam's Club
  $1,599 bot-walled, Odyssey G9 NFM $649.99 no price extractable);
  BrandsMart identified endpoints 404 (Switch 2, XM5) — pinned
  variants may need re-pinning, catalog untouched; PS5 Pro Macy's
  UPC decision still awaits user nod; Kindle pin unchanged
  (B0CFPL6CFY); Magic Keyboard Touch ID + HomePod 2 MPN flags
  await identifier re-check; new Macs suspected-only until
  identified collection reaches them.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 178 — 2026-12-16: Daily refresh — 44 moves, 20 page-confirmed, 26 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,115 raw
  listings. Final snapshot (after verification rebuild) 2,419
  offers / 514 models (prev 2,373 / 515); 44 moves (33 cuts, 11
  rises), 383 new / 341 disappeared quotes; pairs 2,240 -> 2,282.
  Exclusions (final rebuild): title-mismatch 6,344, known-bad 277,
  non-us/blocked 2,498, marketplace 295, prev-median-sanity 50.
  Pre-verification diff was 64 moves (50 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-15: BrandsMart Switch 2 + WH-1000XM5 JSON 404, Beach
  Camera Kraken V4 Pro 404, Silarius Buds3 FE bundle title, ShopCGX
  Series X 404, Heart Rate Monitors USA vivoactive 6 404, Datavision
  Tab S10 FE+ 404). Zero price moves. Verified ranking unchanged:
  191 models, 212 matched. Site snapshot: 606 models, 2,621 offers,
  536 models with offers.
- Browser verification batch (50 rows over $5, three parallel
  subagents, Walmart rows via connector): 20 CONFIRMED, 26
  FALSIFIED (+26 KNOWN_BAD), 4 UNVERIFIED (Dell Alienware keyboard
  URL now generic category page, ShopMyExchange ULT FIELD 5 no
  price, CDW Elite Core no price, Electronic Express PRO X2
  SuperStrike title-only). Title triage of new quotes added 17 more
  KNOWN_BAD (AW2725DF title, Warm Wood, Solar variants, wrong
  size/color, OEM part, weatherloc-treated, Axiom Care bundle,
  custom logo, 9AC, Xbox One Elite). Confirmed cuts incl. HW-Q600F
  Abt $397.99, DJI Mini 5 Pro Adorama $759, Edge 1050 $599.99,
  Yeti GX Staples/Focus $89.99, Corsair K65 PRO Mini $79.99, HS80
  MAX $99.99, Kindle Paperwhite Target $129.99, ULT WEAR B&H $128,
  Legion 5a B&H $1,299. Confirmed rise: Switch 2 GameCube
  controller Retrogamingofdenver $172.47. Falsified highlights:
  B&H Mac Studio Ultra $2,999 = M5 Max 48GB/1TB; B&H Mac Studio M5
  Max $2,999 = 48GB/1TB config; B&H Studio Display $1,899 =
  tilt-&-height MFEW4LL/A (pinned tilt-only $1,499); B&H Mac mini
  24GB $949 = 16GB; Dell Area-51 $3,949.99 = RTX 5070/1TB; Walmart
  Quest 3 / Series S / Buds4 Pro / G733 / Series X marketplace;
  Macy's PS5 3-controller bundle, Series S page $916.99
  marketplace-style; Best Buy Soundbar 600 Beach Camera bundle,
  Crusher ANC 2 JAZZER SHACK, OmniBook Adorama; HyperX Cloud III
  wired White / Black-Blue colorway; Itsworthmore MacBook Pro
  refurbished; Target POP Keys Rose Target Plus.
- Lowest-price analysis (final snapshot): 89 models changed lowest
  price; 9 lost all Meta quotes, 8 gained.
- Rotation: Logitech patrol (subagent, page fetches). Coverage
  40/42 verified on logitech.com US; K380 Dark Grey still not
  found, PRO X3 LIGHTSPEED headset unverified (absent from index).
  14 price changes vs 2026-12-11: down Astro A50 X $299.99, Yeti
  GX $89.99, A50 Gen 5 $229.99, G PRO X 2 $189.99, PRO X2
  SUPERSTRIKE $149.99, G335 $44.99, MX Master 3S $79.99, MX Brio
  $159.99 (daily deal), Zone Vibe 125 range; up (sales ended) MX
  Master 4 $119.99, MX Vertical $99.99, G733 $89.99, G305 $29.99,
  G502 HERO $39.99. Stock flips to out: MX Anywhere 3S Graphite,
  G502 X wired Black. List-only candidates: Alto Keys K98M, MX
  Keypad, PRO X3 SUPERSTRIKE mouse, Zone Vibe Pro, G325, MX Master
  4 Special Edition, plus index-only names. Next patrol: small
  brands. MX Master 4 retailer hunt stays PAUSED. M6 UPC resolved
  2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 16 (40 days, 6,503 points, 192
  models). Dec 16 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). Three history tests re-pinned to
  Dec 16. Tests 66 passed. Eval: 606 models, 270 verified, 514
  with quotes, 2,419 suspected.
- Watch items: surfaced next-lowest feed rows unverified (Mac
  Studio M5 Max B&H $3,999 / Ultra B&H $5,299 after $2,999 rows
  falsified, Huntsman Walmart $249.99, Series X Walmart $1,147,
  Series S Macy's $1,043.99 / Walmart $799.99, ULT FIELD 5
  ShopMyExchange $299 no page price); BrandsMart identified
  endpoints 404 (Switch 2, XM5) — pinned variants may need
  re-pinning, catalog untouched; PS5 Pro Macy's UPC decision still
  awaits user nod; Kindle pin unchanged (B0CFPL6CFY); Magic
  Keyboard Touch ID + HomePod 2 MPN flags await identifier
  re-check; new Macs suspected-only until identified collection
  reaches them.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 179 — 2026-12-17: Daily refresh — 33 moves, 12 page-confirmed, 39 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,113 raw
  listings. Final snapshot (after verification rebuild) 2,362
  offers / 511 models (prev 2,419 / 514); 33 moves, 382 new / 435
  disappeared quotes; pairs 2,282 -> 2,229. Exclusions (final
  rebuild): title-mismatch 6,352, known-bad 280, non-us/blocked
  2,492, marketplace 331, prev-median-sanity 54. Pre-verification
  diff was 67 moves (57 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-16: BrandsMart Switch 2 + WH-1000XM5 JSON 404, Beach
  Camera Kraken V4 Pro 404, Silarius Buds3 FE bundle title, ShopCGX
  Series X 404, Heart Rate Monitors USA vivoactive 6 404, Datavision
  Tab S10 FE+ 404). Two price moves: HyperX Pulsefire Haste 2 Pro
  $59.99 -> $119.99, Sony INZONE H5 Datavision $128 -> $135.
  Verified ranking unchanged: 191 models, 212 matched. Site
  snapshot: 606 models, 2,561 offers, 529 models with offers.
- Browser verification batch (57 rows over $5, three parallel
  subagents, Walmart rows via connector): 12 CONFIRMED, 39
  FALSIFIED (+39 KNOWN_BAD), 6 UNVERIFIED (BJ's Ray-Ban Skyler /
  Tune 520BT no price, NFM Studio Display no price, Electronic
  Express PRO X2 SuperStrike no price, CDW Elite Core no price,
  Highohay Superlight 2c color unprovable). Confirmed incl.
  SoundSticks 5 Sweetwater $349.95, Fitbit Charge 6 Kohl's $99.99,
  G PRO X Superlight 2 Macy's $129.99, ProArt PA279CRV Silarius
  $503.99, DJI Osmo Pocket 3 B&H $419, PRO X2 SuperStrike B&H
  $129.99 / BrandsMart $179.99, Soundcore Space 2 Pro Best Buy
  $169.99, Highohay RT-BE58U / RT-BE86U / Keris II Ace White /
  Dell P3225QE +$6 rows. Falsified highlights: B&H Mac mini M5
  Pro $2,999 = 64GB/1TB config; Macy's PS5 Pro $1,881.99 disc-drive
  bundle; Sonos Arc Ultra Abt page still $849 (feed $1,099 wrong);
  Walmart Victus / Series S / HERO13 / Lift / WF-C700N / G502
  HERO / Surface Laptop marketplace sellers; Best Buy HERO13 /
  Kraken V4 X (Sensa edition) / Xbox controller / G502 X
  Lightspeed / TUF M3 marketplace sellers; T-Mobile Buds4 /
  Buds4 Pro placeholder prices; HyperX Cloud III wired/White-Pink
  rows; HomePod mini row is full-size HomePod 2 White; Tab S11
  Ultra LatAm model; ROG Strix G16 RTX 5070 non-Ti antonline;
  DraftKings AirPods Max 2 price is Crown Cash points.
- Lowest-price analysis (final snapshot): 84 models changed lowest
  price; 15 lost all Meta quotes, 12 gained.
- Rotation: small-brands patrol (subagent, page fetches). Coverage
  24/34 verified on official US pages (19 brands <=5 models;
  Motorola/OnePlus no longer in catalog), 10 unverified. 15
  changes vs 2026-12-07: Shokz sale on (OpenRun Air 2 $99.95,
  OpenDots Air $89.95, OpenRun Gray $89.95, OpenDots 2 $139.95),
  Sonos Arc Ultra $849, Turtle Beach Stealth Pro II $274.99,
  GoPro LIT Hero $169.99, Beats Solo Buds Orange $59.99 / Studio
  Buds+ Ivory $99.99 / Solo 4 $99.99, WHOOP Peak $204/yr, Hisense
  QD7 55" clearance $424.99 still unavailable; stock flips:
  Crusher Evo True Black out, Onyx Studio 9 Black restocked.
  Flag: Nothing Headphone (1) Pro Dec 7 "$79" was CMF Headphone
  Pro mis-ID; real model $399 list, official US unverified.
  List-only candidates: Sennheiser MTW5, Beats 360, Shokz OpenDots
  ONE / OpenRun Pro 2, Sonos Era 100 SL / Era 300, GoPro MAX2,
  Insta360 GO Ultra, MSI MAG 321UP X24, WHOOP Life / One, 8BitDo
  SN30 Pro SE. Next patrol: Apple. MX Master 4 retailer hunt stays
  PAUSED. M6 UPC resolved 2026-11-07. DualSense White UPC: no new
  evidence.
- Price history: rebuild added Dec 17 (41 days, 6,694 points, 192
  models). Dec 17 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). History tests re-pinned to Dec 17
  (coverage end, days, XM5 days_with_data, history_points). Tests
  66 passed. Eval: 606 models, 270 verified, 511 with quotes,
  2,362 suspected.
- Watch items: surfaced next-lowest feed rows unverified (Victus
  Walmart $1,098, HERO13 Walmart $534.95, WF-C700N Walmart $149,
  Series S Macy's $1,018.99 / Walmart $797, Ray-Ban Skyler BJ's
  $254.25 and Studio Display NFM $1,484.01 and Tune 520BT BJ's
  $99.99 unverified rows kept in snapshot); BrandsMart identified
  endpoints 404 (Switch 2, XM5) — pinned variants may need
  re-pinning, catalog untouched; PS5 Pro Macy's UPC decision still
  awaits user nod; Kindle pin unchanged (B0CFPL6CFY); Magic
  Keyboard Touch ID + HomePod 2 MPN flags await identifier
  re-check; Nothing Headphone (1) Pro catalog naming flag from
  patrol; new Macs suspected-only until identified collection
  reaches them.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 180 — 2026-12-18: Daily refresh — 48 moves, 21 page-confirmed, 25 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,112 raw
  listings. Final snapshot (after verification rebuild) 2,376
  offers / 512 models (prev 2,362 / 511); 48 moves, 413 new / 400
  disappeared quotes; pairs 2,229 -> 2,242. Exclusions (final
  rebuild): title-mismatch 6,336, known-bad 299, non-us/blocked
  2,497, marketplace 317, prev-median-sanity 53. Pre-verification
  diff was 68 moves (54 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-17: BrandsMart Switch 2 + WH-1000XM5 JSON 404, Beach
  Camera Kraken V4 Pro 404, Silarius Buds3 FE bundle title, ShopCGX
  Series X 404, Heart Rate Monitors USA vivoactive 6 404, Datavision
  Tab S10 FE+ 404). Eight price moves, mostly a Keychron sale:
  B39 $54.99 -> $46.74, B40 $49.99 -> $42.49, K2 HE Special and
  K8 HE Special $139.99 -> $111.99, K2 Max $114.99 -> $86.24,
  K8 Ultra 8K $119.99 -> $107.99, Q1 Max $229.99 -> $203.99;
  Sony INZONE H5 Datavision $135 -> $140. Verified ranking
  unchanged: 191 models, 212 matched. Site snapshot: 606 models,
  2,572 offers, 533 models with offers.
- Browser verification batch (54 rows over $5, three parallel
  subagents, Walmart rows via connector): 21 CONFIRMED, 25
  FALSIFIED (+25 KNOWN_BAD), 8 UNVERIFIED (CDW U4025QW and WB726
  no price, NFM Studio Display / PRO X2 SuperStrike / Samys
  MDR-7506 no price, Aeonfly Scope II color unprovable, Keychron
  K2 Max / K3 Max variant unprovable). Confirmed incl. MacBook Pro
  14 PROLED M5 Max Best Buy $4,299, PlayStation Portal Best Buy
  $249.99, ULT Tower 10 Best Buy $749, PRO X2 SuperStrike
  BrandsMart $129.99, Frame 4000D RS Best Buy $79.99 / Corsair
  $89.99, Osmo Pocket 3 Uniquephoto $395, G502 X Lightspeed Lenovo
  $99.99, Bose TV Speaker Target $259.99, Keychron Q1 HE / Q5 Max
  Carbon Black $211.99, WH-1000XM4C Adorama $178, SoundLink Plus
  Best Buy $179, Brio 500 B&H $123.49. Falsified highlights: B&H
  Mac Studio Ultra $3,399 = M5 Max 48GB/1TB config; MelroseMac Mac
  mini $1,599 upgraded config (base $899); Macy's PS5 $1,213.99 is
  a 3-controller bundle at $1,238.99, Series S page $760.99 not
  $833.99; Walmart Victus / Series S / XM5 / PartyBox 130 / Lift /
  Vibe Buds 2 / Haste 2 Wireless / Cloud Stinger 2 marketplace
  sellers; DJI Osmo Pocket 3 $495 = Creator Combo (standard $395);
  G915 X B&H $129.99 Clicky switch; Keychron K2/K8 HE Special and
  Q6 Max feed rows are White variants (Black at same price but
  out of stock / still $239.99), K2 HE Best Buy and Q1 HE Best Buy
  marketplace; ThinkPad T16 B&H Intel config; Oakley HSTN Scheels
  Warm Grey; Solarisjapan Pro Controller non-US import.
- Lowest-price analysis (final snapshot): 91 models changed lowest
  price; 13 lost all Meta quotes, 14 gained.
- Rotation: Apple patrol (subagent, page fetches). Coverage 57/57
  verified on apple.com, no page blocked. No price changes and no
  stock flips vs 2026-12-13: 54/57 sold new in stock, same 3
  delisted (iPad mini A17 Pro, AirPods 4 ANC, Watch Ultra 3). All
  16 Apple-merchant rows in the Dec 17 snapshot match live prices;
  AirPods Max 2 Apple row missing from feed (live $549, feed gap);
  10 zero-offer models live in stock. MPN flags unchanged: Magic
  Keyboard Touch ID MXCK3LL/A 404 (live MJLY4LL/A $149), HomePod
  MQJ73LL/A search-redirect (live MDEW4LL/A $349). List-only
  candidates: AirPods 5 Wireless Charging Case $149, Vision Pro
  $3,699, Magic Keyboard iPad Pro 11" $299. Next patrol: Sony.
  MX Master 4 retailer hunt stays PAUSED. M6 UPC resolved
  2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 18 (42 days, 6,885 points, 192
  models). Dec 18 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). History tests re-pinned to Dec 18
  (coverage end, days, XM5 days_with_data, history_points). Tests
  66 passed. Eval: 606 models, 270 verified, 512 with quotes,
  2,376 suspected.
- Watch items: surfaced next-lowest feed rows unverified (Mac
  Studio Ultra B&H $3,799, Victus Walmart $2,119, Series S Macy's
  $955.99 / Walmart $748, K8 HE Keychron $159.99, CDW U4025QW
  $4,219.99 and Studio Display NFM $1,385.99 unverified rows kept
  in snapshot); BrandsMart identified endpoints 404 (Switch 2,
  XM5) — pinned variants may need re-pinning, catalog untouched;
  PS5 Pro Macy's UPC decision still awaits user nod; Kindle pin
  unchanged (B0CFPL6CFY); Magic Keyboard Touch ID + HomePod 2 MPN
  flags await identifier re-check; Nothing Headphone (1) Pro
  catalog naming flag from patrol; new Macs suspected-only until
  identified collection reaches them.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 181 — 2026-12-19: Daily refresh — 28 moves, 11 page-confirmed, 29 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,102 raw
  listings. Final snapshot (after verification rebuild) 2,352
  offers / 506 models (prev 2,376 / 512); 28 moves, 467 new / 491
  disappeared quotes; pairs 2,242 -> 2,218. Exclusions (final
  rebuild): title-mismatch 6,373, known-bad 306, non-us/blocked
  2,469, marketplace 319, prev-median-sanity 57. Pre-verification
  diff was 52 moves (42 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-18: BrandsMart Switch 2 + WH-1000XM5 JSON 404, Beach
  Camera Kraken V4 Pro 404, Silarius Buds3 FE bundle title, ShopCGX
  Series X 404, Heart Rate Monitors USA vivoactive 6 404, Datavision
  Tab S10 FE+ 404). Zero price moves vs 2026-12-18. Verified ranking
  unchanged: 191 models, 212 matched. Site snapshot: 606 models,
  2,554 offers, 526 models with offers.
- Browser verification batch (42 rows over $5, three parallel
  subagents, Walmart rows via connector): 11 CONFIRMED, 29
  FALSIFIED (+29 KNOWN_BAD), 2 UNVERIFIED (Sam's Club HW-QS700F
  robot-blocked, BJ's WH-CH720N no price on page). Confirmed:
  MDR-MV1 Uniquephoto $199 (discontinued/out of stock), Echo Show 8
  Best Buy $99.99, ROG Strix Scope II 96 Black ASUS $109.99,
  Endurance Race 2 Scheels $49.95, G733 Best Buy $89.99, Ray-Ban
  Meta Gen 2 Meta $284.25 (out of stock), 35W adapter Adorama $69,
  PRO X2 SuperStrike Abt $129.99, Sport Open Earbuds Bose $149,
  Surface Slim Pen 2 B&H $119, Brio 500 Staples $123.49. Falsified
  highlights: Sam's Studio Display $2,299 = nano-texture
  tilt-&-height option; B&H Mac Studio Ultra $3,499 = M5 Max
  64GB/512GB; B&H Mac mini M6 24GB $1,199 = 16GB/512GB/10GbE;
  marketplace sellers behind Best Buy (Quest 3S 256GB/128GB, Buds3
  Pro, Watch Ultra2, IdeaPad, OmniBook, Switch Lite Blue) and
  Walmart (Victus upgraded config, Series X, Series S, Quest 3S
  128GB, PartyBox Encore, Cetra Open, Cloud Alpha, Bar 1300XMK2
  bundle) rows; Alarmo $33.49 = Paladone Mario clock; AirPods Pro 3
  Walmart $227 vs page $149; Scope II White $109.99 = Black part;
  Tune Flex 2 $69.95 Black vs page $49.95 White; Cloud III $99.99 =
  wired; Pop Keys $64.99 = Blast Yellow Target Plus; Astro A50
  $229.99 = White; Approach S44 $299.99 = struck list (sells
  $249.99); Kindle Colorsoft Macy's Graphite; Oakley HSTN Nordstrom
  $399 vs $299.25–$319.20; Series S Macy's page $781.99 not $780.99.
- Lowest-price analysis (final snapshot): 97 models changed lowest
  price; 18 lost all Meta quotes, 12 gained.
- Rotation: Sony patrol (subagent, page fetches). Coverage 22/55
  with fresh price evidence (Sony page crawls, PlayStation Direct);
  33/55 unverified on current Sony-direct price, per-item stock
  unverified, no delisting confirmed. One confirmed change vs
  2026-12-14 patrol: DualSense Edge $169 sale -> $199 (deal ended
  2026-12-14 as flagged). Flagged unresolved: BRAVIA Theatre Bar 9,
  ULT Tower 10, INZONE M10S Sony-direct prices. No MPN flags.
  List-only candidates: WH-CH730N $98, BRAVIA Theater Bar 5 /
  System 6 / Bar 7+Sub 7 / Theater Quad, INZONE M10S II / M9 II /
  H6 Air, 1000X THE COLLEXION, ULT TOWER 9AC, DualSense colour
  variants. Next patrol: Nintendo. MX Master 4 retailer hunt stays
  PAUSED. M6 UPC resolved 2026-11-07. DualSense White UPC: no new
  evidence.
- Price history: rebuild added Dec 19 (43 days, 7,076 points, 192
  models). Dec 19 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). History tests re-pinned to Dec 19
  (coverage end, days, XM5 days_with_data, history_points). Tests
  66 passed. Eval: 606 models, 270 verified, 506 with quotes,
  2,352 suspected.
- Watch items: surfaced next-lowest feed rows unverified (Victus
  Walmart $1,999, Series S Macy's $902.99 / Walmart $733, Buds3 Pro
  Best Buy $179, Quest 3S 256GB Best Buy $635; HW-QS700F Sam's $599
  and WH-CH720N BJ's $129.99 unverified rows kept in snapshot);
  BrandsMart identified endpoints 404 (Switch 2, XM5) — pinned
  variants may need re-pinning, catalog untouched; PS5 Pro Macy's
  UPC decision still awaits user nod; Kindle pin unchanged
  (B0CFPL6CFY); Magic Keyboard Touch ID + HomePod 2 MPN flags await
  identifier re-check; Nothing Headphone (1) Pro catalog naming
  flag from patrol; new Macs suspected-only until identified
  collection reaches them.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 182 — 2026-12-20: Daily refresh — 56 moves, 21 page-confirmed, 38 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,112 raw
  listings. Final snapshot (after verification rebuild) 2,313
  offers / 508 models (prev 2,352 / 506); 56 moves, 378 new / 409
  disappeared quotes; pairs 2,218 -> 2,187. Exclusions (final
  rebuild): title-mismatch 6,409, known-bad 307, non-us/blocked
  2,494, marketplace 319, prev-median-sanity 56. Pre-verification
  diff was 91 moves (75 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-19: BrandsMart Switch 2 + WH-1000XM5 JSON 404, Beach
  Camera Kraken V4 Pro 404, Silarius Buds3 FE bundle title, ShopCGX
  Series X 404, Heart Rate Monitors USA vivoactive 6 404, Datavision
  Tab S10 FE+ 404). Five moves vs 2026-12-19: Alloy Rise 75
  $169.99 -> $99.99, QuadCast 2 S $119 -> $199.99, OMEN OLED 27q
  $399.99 -> $499.99, Edge 1050 Beach Camera $599.99 -> $679.99,
  Cloud III S $129.49 -> $129.99. Verified ranking unchanged: 191
  models, 212 matched. Site snapshot: 606 models, 2,518 offers,
  527 models with offers.
- Browser verification batch (75 rows over $5, three parallel
  subagents, Walmart rows via connector): 21 CONFIRMED, 38
  FALSIFIED (+38 KNOWN_BAD), 16 UNVERIFIED (incl. 5x 429 not
  retried). Confirmed: PROLED MacBook Pro 14 M5 Max NFM $4,298,
  Cloud Alpha Wireless HyperX $108.99, Alloy Rise 75 $99.99,
  QuadCast 2 S $199.99 (HP + HyperX), tactix 8 Houseofscuba
  $1,299.99, Cobra Pro Tecisoft $523.65, Cloud Alpha 2 HyperX
  $249.99, Bose TV Speaker Target $299.99, Viper V3 HyperSpeed B&H
  $42.99, G335 Ultimateears $44.99, Cloud III S Best Buy $149.99,
  HP 920 mouse $114.99, Pulsefire Haste 2 Core $49.99, AeroFit 2
  Target $79.99, Cloud Stinger 2 Core $29.99, Fitbit Inspire 3
  Lenovo $69.95, Access Controller Best Buy $89.99, Ray-Ban Meta
  Gen 2 Meta $306.75, Kraken V4 Best Buy $159.99, G733 Best Buy
  $79.99. Falsified highlights: marketplace sellers behind Best Buy
  (Lifestyle Ultra $2,346 Adorama, HW-Q600F $397.99, Echo Show 8
  $181.99, Buds3 Pro $199, A50 X $354.99, Bose TV Speaker $299,
  Beats Studio Buds+ $162.60, Kraken V4 X $97.74), Walmart (Victus
  $1,399 upgraded config, Series X $1,125 Digital White, Series S
  $720, Music Frame $197.99, Tab S11 Ultra $1,143.97 Latin-America
  model, ROG Delta II White $263.35 black specs, Cobra $29.99,
  BlackWidow $139.99, Joy-Con 2 grip $21.94 third-party grip,
  Skullcandy $223.19 wrong color) and Target (ULT WEAR $135.99
  Target Plus); DJI Mini 5 Pro $869 = Macau store (US $679);
  Switch OLED Neon Nintendo $109.99 = White-set page $349.99;
  ThinkPad T14 CDW $3,481.99 wrong MPN; OmniBook HP $529.99 wrong
  variant; BlackShark V3 Pro Best Buy $175.99 Xbox version;
  Huntsman V3 Pro Walmart $184.99 Tenkeyless, BrandsMart $219.99
  8KHz model; QuadCast 2 HP $199.99 = QuadCast 2 S page; Cloud III
  S HyperX $149.99 = White-Pink (Black-Red $129.99); Magic Trackpad
  Expercom $149 = black MXKA3AM/A; Magic Keyboard Best Buy $161.99
  model MXK73LL/A vs catalog MJM64LL/A (possible catalog MPN flag);
  PS5 Macy's $1,293.99 = 3-controller bundle; Watch7 Watchband
  $199.99 ships from Berlin.
- Lowest-price analysis (final snapshot): 91 models changed lowest
  price; 11 lost all Meta quotes, 13 gained.
- Rotation: Nintendo patrol (subagent, page fetches). Coverage
  16/18 verified, zero price changes vs 2026-12-15; Switch OLED
  White/Neon and Switch (original) Neon JSON-LD stock flipped
  OutOfStock -> InStock (restock vs JSON-LD volatility unresolved,
  unconfirmed); Switch Lite Turquoise + Switch Pro Controller still
  OutOfStock; 2 carrying cases still unverified (no US product
  page); Alarmo Black variant still unconfirmable. No MPN flags.
  List-only candidates: Switch 2 bundles, Joy-Con 2 Light
  Purple/Light Green and Blue/Light Yellow $99.99. Next patrol:
  Logitech. MX Master 4 retailer hunt stays PAUSED. M6 UPC resolved
  2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 20 (44 days, 7,267 points, 192
  models). Dec 20 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). History tests re-pinned to Dec 20
  (coverage end, days, XM5 days_with_data, history_points). Tests
  66 passed. Eval: 606 models, 270 verified, 508 with quotes,
  2,313 suspected.
- Watch items: surfaced next-lowest feed rows unverified (OmniBook
  HP $759.99, Music Frame Walmart $224.99, Series S Walmart
  $768.99; BJ's Tune 520BT $219.99 and Crutchfield Technics
  $299.99 unverified rows kept in snapshot); Magic Keyboard Touch
  ID catalog MPN flag (Best Buy page MXK73LL/A vs catalog
  MJM64LL/A) joins the existing MPN re-check queue; BrandsMart
  identified endpoints 404 (Switch 2, XM5) — pinned variants may
  need re-pinning, catalog untouched; PS5 Pro Macy's UPC decision
  still awaits user nod; Kindle pin unchanged (B0CFPL6CFY); Magic
  Keyboard Touch ID + HomePod 2 MPN flags await identifier
  re-check; Nothing Headphone (1) Pro catalog naming flag from
  patrol; new Macs suspected-only until identified collection
  reaches them.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 183 — 2026-12-21: Daily refresh — 61 moves, 23 page-confirmed, 36 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,054 raw
  listings. Final snapshot (after verification rebuild) 2,330
  offers / 508 models (prev 2,313 / 508); 61 moves, 422 new / 421
  disappeared quotes; pairs 2,187 -> 2,188. Exclusions (final
  rebuild): title-mismatch 6,305, known-bad 316, non-us/blocked
  2,513, marketplace 327, prev-median-sanity 54. Pre-verification
  diff was 91 moves (79 over $5).
- Identified stream: 67 models, 77 offers, 8 skipped (previous 7
  plus Meta Quest 3s @ Meta Store Official — Beach Camera JSON
  404; BrandsMart Switch 2 + WH-1000XM5, Beach Camera Kraken V4
  Pro, Silarius Buds3 FE bundle title, ShopCGX Series X, Heart
  Rate Monitors USA vivoactive 6, Datavision Tab S10 FE+ still
  skipped). Three moves vs 2026-12-20: Bose SoundLink Max Beach
  Camera $299 -> $289, LinkBuds Clip Datavision $159 -> $165,
  WH-1000XM5 Focus Camera $248 -> $348. Verified ranking
  unchanged: 191 models, 212 matched. Site snapshot: 606 models,
  2,531 offers, 526 models with offers.
- Browser verification batch (79 rows over $5, three parallel
  subagents, Walmart rows via connector): 23 CONFIRMED, 36
  FALSIFIED (+36 KNOWN_BAD), 20 UNVERIFIED. Confirmed: Mac Studio
  M5 Max B&H $2,249, Odyssey G73SH Walt's $699.99, Zenbook A14
  ASUS $1,199.99, Odyssey G9 G91F B&H $999.99, HW-Q600F Lowes
  $600, LG C6 65 $1,499.99 (B&H + RC Willey), INZONE H3 Focus
  Camera $118, G502 X Lenovo $39.99, Superlight 2 DEX Focus Camera
  $129.99, Mac mini M6 24GB/512GB B&H $1,299, BlackShark V3 Pro
  Razer $219.99, G502 HERO B&H $39.99, WF-C510 Focus Camera $68,
  Era 100 BrandsMart $179, M70F 43 Beach Camera $379.99,
  BlackShark V3 Razer $129.99, K950 Focus Camera $69.99, PartyBox
  Stage 320 P.C. Richard $499.95, Harpe Ace Extreme ASUS $229.99,
  TUF K3 Gen II ASUS $62.99, AW2725QF Staples $289.99, Cloud
  Stinger 2 Core Target $29.99. Falsified highlights: marketplace
  sellers behind Best Buy (Pixel Watch 4 $227.96 Merchant Expo,
  G733 $126 Esquared, Pulsefire Haste 2 $59.99 HP Inc, SoundLink
  Max $289 Beach Camera) and Walmart (Series X $1,049.99 Ozeal,
  Music Frame $297.99, PRO X3 $374.04, Series S $748, Scope II 96
  $181.90 SPOGLINK x2, Venu 3 $289.99, AeroFit 2 $79.99
  AnkerDirect, DualSense $74 6AVE, MX Anywhere 3S $74.97 Rose /
  Newegg, Watch7 $227.88); wrong variants (Mac Studio Ultra
  $2,249 = M5 Max page, Mac mini Expercom $1,424 = 32GB/512GB,
  Crusher Evo $229.99 = Crusher 720 Leopard, ROG Azoth $172.99 =
  Moonlight White, K8 HE $159.99 = All-Wood, Keris II Ace White
  $109.99 = black part, MX Brio Graphite $199.99 Logitech /
  $189.99 Abt = Black 960-001558, Magic Mouse Expercom $99 =
  black MXK63AM/A, Kraken V4 $59.99 = V4 X page, Kraken V4 X
  $59.99 wrong MPN, Huntsman $149.99 = Tenkeyless, ULT Field 3
  $179.98 = Off-White bundle, Prime Power Bank $205.98 = bag
  combo, MX Master 4 Sweetwater $119.99 = Black variant);
  Pencil Pro DraftKings $154 = Crown Cash points; Endurance Race
  2 Scheels $89.95 = struck list (actual $49.95), Liberty 5 Pro
  Abt $169.99 = Comp. Value (actual $129.99), POP Keys Lenovo
  $99.99 = actual $79.99, Instinct 3 Dick's $349.99 vs page
  $399.99-$449.99.
- Lowest-price analysis (final snapshot): 100 models changed
  lowest price; 13 lost all Meta quotes, 13 gained.
- Rotation: Logitech patrol (subagent, page fetches). Coverage
  40/42 verified at logitech.com/en-us, no blocks; K380 still not
  found, PRO X3 headset still unverified. Five price changes vs
  2026-12-16: PRO X2 SUPERSTRIKE $149.99 -> $129.99, G502 X wired
  $49.99 -> $39.99 (still sold out), MX Keys S Pale Grey $109.99
  -> $129.99, MX Brio Graphite $159.99 -> $199.99 (Daily Deal
  ended; note feed rows for this model pointed at the Black page
  and were falsified, patrol MPN-pinned price stands), Zone Vibe
  125 range -> $129.99 exact. Stock flip: G502 X LIGHTSPEED Black
  $99.99 -> Sold Out Temporarily. No MPN flags. List-only
  candidates: G305 X SUPERLIGHT $59.99, PRO X3 SUPERSTRIKE mouse
  $199.99, plus carryover index candidates. Next patrol: small
  brands. MX Master 4 retailer hunt stays PAUSED. M6 UPC resolved
  2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 21 (45 days, 7,458 points, 192
  models). Dec 21 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). History tests re-pinned to Dec 21
  (coverage end, days, XM5 days_with_data, history_points). Tests
  66 passed. Eval: 606 models, 270 verified, 508 with quotes,
  2,330 suspected.
- Watch items: Meta Quest 3s identified endpoint now 404 (Beach
  Camera) — pinned variant may need re-pinning, catalog untouched;
  BrandsMart identified endpoints still 404 (Switch 2, XM5);
  Magic Keyboard Touch ID + HomePod 2 MPN flags await identifier
  re-check; PS5 Pro Macy's UPC decision still awaits user nod;
  Nothing Headphone (1) Pro catalog naming flag from patrol; new
  Macs suspected-only until identified collection reaches them;
  20 unverified feed rows kept in snapshot (incl. Crutchfield C6
  $1,499.99 stale crawl, Keris II Ace Black ASUS $109.99).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 184 — 2026-12-22: Daily refresh — 35 moves, 12 page-confirmed, 26 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,114 raw
  listings. Final snapshot (after verification rebuild) 2,372
  offers / 513 models (prev 2,330 / 508); 35 moves, 428 new / 379
  disappeared quotes; pairs 2,188 -> 2,237. Exclusions (final
  rebuild): title-mismatch 6,301, known-bad 333, non-us/blocked
  2,524, marketplace 320, prev-median-sanity 53. Pre-verification
  diff was 56 moves (46 over $5).
- Identified stream: 67 models, 77 offers, 8 skipped (same set as
  2026-12-21: Meta Quest 3s @ Meta Store Official — Beach Camera
  JSON 404; BrandsMart Switch 2 + WH-1000XM5, Beach Camera Kraken
  V4 Pro, Silarius Buds3 FE bundle title, ShopCGX Series X, Heart
  Rate Monitors USA vivoactive 6, Datavision Tab S10 FE+). Zero
  moves vs 2026-12-21. Verified ranking unchanged: 191 models,
  212 matched. Site snapshot: 606 models, 2,571 offers, 532 models
  with offers.
- Browser verification batch (46 rows over $5, three parallel
  subagents, Walmart rows via connector): 12 CONFIRMED, 26
  FALSIFIED (+26 KNOWN_BAD), 8 UNVERIFIED. Confirmed: Mac Studio
  M5 Max Costco $2,449.99 (JSON-LD OutOfStock), ULT Tower 5 NFM
  $449.99, Charge 6 T-Mobile $199.99, HS80 MAX Corsair $149.99,
  Ray-Ban Meta Gen 2 Meta $284.25 (OutOfStock), BlackShark V3
  Electronic Express $129.99, MX Vertical B&H $89.99, Forerunner
  570 Dick's $549.99, Oakley Meta HSTN Best Buy $299, Fire TV
  Stick 4K Max NFM $84.99, PRO X 2 Chatwindirect $238.99, G502 X
  P.C. Richard $39.99 (JSON-LD OutOfStock). Falsified highlights:
  marketplace sellers behind Walmart (Series X $1,198 PrimeGear
  Tech, Series S $739 Daily Spirit Deals, ULT Wear $128 Video &
  Audio Center, Crusher ANC 2 $380.48 Hidden Path Trading),
  Best Buy (Tour Pro 3 $279 Abe's Electronics, TUF M3 Gen II
  $31.19 Beach Audio) and Macy's (K950 $69.99 marketplace
  disclosure); wrong variants (Mac Studio M5 Max B&H $3,399 =
  40-core/48GB/1TB, Mac Studio Ultra B&H $3,799 = M5 Max 64GB/1TB
  page, Mac mini M6 24GB/512GB B&H $1,799 = 32GB/1TB, OmniBook 3
  HP $509.99 = 14-hu0026nr, ULT Tower 9 NFM $749.99 = 9AC variant,
  Sleep A30 Eufy $199.99 = no Black colorway, MagGo Eufy $209.98
  = 10K+25K bundle, ZenWiFi BT10 B&H $359.99 = 1-pack, Cloud
  Alpha Wireless HyperX $99.99 = wired model, Boom 2 Anker
  $129.99 = non-Phantom-Black variant, Scope II 96 White ASUS
  $120.99 = Black RX CA-layout, 35W adapter Adorama $89 = wrong
  MPN MNWM3AM/A, ThinkPad T14 CDW $2,605.99 = AMD config,
  Alienware 16 Aurora Dell $1,749.99 = no such config); PS5
  Macy's $1,220.99 = 3-controller bundle at $1,195.99, PS5 Pro
  Macy's $1,713.99 = disc-drive bundle OutOfStock, Series S
  Macy's $775.99 vs page $757.99, Keris II Ace ASUS $159.99 =
  regular price (selling $109.99), MacBook Air 13 M5 Itsworthmore
  $999.99 = refurbished.
- Lowest-price analysis (final snapshot): 85 models changed
  lowest price; 11 lost all Meta quotes, 16 gained.
- Rotation: small-brands patrol (subagent, page fetches). Coverage
  24/34 verified, 10 unverified. Five confirmed changes vs
  2026-12-17: Hisense M7 75 Best Buy $499.99 -> $549.99 InStock,
  Shokz OpenFit 2 SE Costco $149.99 snippet -> $119.99 InStock
  (restock confirmed), LG C6 65 Best Buy anchor $1,399.99 ->
  $1,391.99 (LG.com still unverified), Skullcandy Crusher Evo
  True Black Out of Stock -> Available $99.99, Crusher ANC 2
  Realtree EDGE Drab Available -> Out of Stock $161.99.
  Verification upgrades: Insta360 X6 $629.99 direct, Nothing
  Headphone (1) Pro $319/$399 on us.nothing.tech, Marshall
  Monitor III ANC Cream $199.99 Best Buy (official US still
  unverified). List-only candidates: Shokz OpenFit Pro /
  OpenSwim Pro / OpenFit 2+, Sonos Play / Beam Ultra / Five /
  Ray, GoPro MAX2 / MISSION 1, Turtle Beach Stealth 700/600
  Gen 3, Sennheiser MOMENTUM 4 Wireless, Hisense AX700. Next
  patrol: Apple. MX Master 4 retailer hunt stays PAUSED. M6 UPC
  resolved 2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 22 (46 days, 7,649 points, 192
  models). Dec 22 reconstruction equals merged snapshot exactly
  (191 models, 212 offers). History tests re-pinned to Dec 22
  (coverage end, days, XM5 days_with_data, history_points). Tests
  66 passed. Eval: 606 models, 270 verified, 513 with quotes,
  2,372 suspected.
- Watch items: Meta Quest 3s identified endpoint still 404 (Beach
  Camera); BrandsMart identified endpoints still 404 (Switch 2,
  XM5); Magic Keyboard Touch ID + HomePod 2 MPN flags await
  identifier re-check; PS5 Pro Macy's UPC decision still awaits
  user nod; Nothing Headphone (1) Pro catalog naming flag;
  Insta360 GO 3S naming flag (official defaults 64GB Cosmic
  Black vs catalog Midnight Black); new Macs suspected-only
  until identified collection reaches them; 8 unverified feed
  rows kept in snapshot (incl. JBL Bar 1300X MK2 Target
  $1,699.95, Kraken V4 Pro BrandsMart $199.77, Elite Series 2
  Core CDW $186.99).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 185 — 2026-12-23: Daily refresh — 53 moves, 23 page-confirmed, 32 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,106 raw
  listings. Final snapshot (after verification rebuild) 2,338
  offers / 509 models (prev 2,372 / 513); 53 moves, 489 new / 512
  disappeared quotes; pairs 2,237 -> 2,214. Exclusions (final
  rebuild): title-mismatch 6,366, known-bad 319, non-us/blocked
  2,508, marketplace 308, prev-median-sanity 56. Pre-verification
  diff was 81 moves (59 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (BrandsMart
  Switch 2 + WH-1000XM5 endpoints back after 404s; new skip
  Garmin Edge 1050 @ 6ave 404; Meta Quest 3s @ Beach Camera,
  Kraken V4 Pro @ Beach Camera, Series X @ ShopCGX, vivoactive 6
  @ Heart Rate Monitors USA, Tab S10 FE+ @ Datavision still 404;
  Silarius Buds3 FE bundle title). One move: Mac mini M6 Expercom
  $854 -> $859. Verified ranking unchanged: 191 models, 212
  matched. Site snapshot: 606 models, 2,541 offers, 527 models
  with offers.
- Browser verification batch (59 rows over $5, three parallel
  subagents): 23 CONFIRMED, 32 FALSIFIED (+32 KNOWN_BAD), 4
  UNVERIFIED. Confirmed: ULT Field 7 Beach Camera $348,
  Forerunner 965 Ascentoutdoors $449.99, QuadCast 2 HyperX
  $119.99, Yeti GX QVC $89.99, AirPods Pro 3 Walmart $149,
  Fitbit Charge 6 Best Buy $99.95, Lily 2 Ascentoutdoors +
  Miyaradventures $199.99, INZONE Mouse A Focus Camera $98,
  Scope II 96 Black Aeonfly $357.26, Frame 4000D RS Corsair
  $124.99, HS80 MAX Corsair $119.99, Xbox Wireless Headset
  GameStop $119.99, Ray-Ban Meta Gen 2 Meta $306.75, Xtreme 4
  Macy's $289.95, Sport Open Earbuds Bose $149, K70 Core TKL
  Corsair $89.99, Pulsefire Haste 2 HyperX $59.99, SoloCast 2
  Best Buy $44.99, K2 HE Special Byok $139.99 (sold out), G502
  Hero Dell $69.99, K2 Max Keychron $86.24, RT-BE92U
  Westenditstore $316.74. Falsified highlights: marketplace
  sellers behind Walmart (WF-1000XM5 $198 AVC Photo, Quest 3s
  $529 Geeks and Express, HP 960 $134.99, Astro A50 X $359 The
  Deal Source), Best Buy (Fenix 8 $849.99 Adorama, Bar 500
  $449.95 Electronics Expo / MK2, Strix G16 $2,199 PC Heaven /
  non-Ti, Pixel Buds 2a $142.54 IPC-STORE / Fog, Switch Lite
  $344 PC Heaven / Blue, Kindle Colorsoft $249.99 WackyJacky);
  wrong variants (OmniBook 3 HP $449.99 = 14-hu0016nr, HT-A5000
  Dell $599.99 = SA-RS5 rear speakers, ULT Tower 9 NFM $919.98 =
  9AC bundle, ThinkPad E16 B&H $1,199.99 config, tactix 8 Tridot
  $1,399.99 = 51mm, Venu 4 Miyaradventures $449.99 = Lunar Gold,
  INZONE Buds Focus Camera $148 = Glass Purple, Crusher ANC 2
  Underyours $340.48 = True Black, Cloud Stinger 2 Tecisoft
  $61.09 = Xbox White, Scope II 96 White Aeonfly/ASUS rows =
  Black SKU, Pulsefire Haste 2 Wireless HyperX $49.99 = White
  wired, GO 4 Drtechpr $59.99 = Red, Cloud III B&H $89.99 =
  non-red); stale/was-price rows (Aurora Dell $2,349.99 vs page
  $1,499.99, Descent Mk3 Scheels $1,199.99 was-price,
  XG27ACDMS ASUS $699 vs $449.99 OOS, Forerunner 570 Dick's
  $449.99 vs $549.99, Azoth X ASUS $188.99 vs $171.99, Series S
  Macy's $769.99 vs $736.14, Series X Macy's $1,212.99 vs
  $1,203.99, TV Streamer Walmart $131.50 vs $145). Unverified
  kept in snapshot: Zenbook A14 Target $1,527.99, Studio Display
  NFM $1,484.01, PartyBox Encore Essential 2 Ruelala $329.99,
  Studio Buds+ Staples $189.99. Post-rebuild surfaced rows
  unverified: Aurora Dell $2,699.99, Switch Lite Best Buy $399.
- Lowest-price analysis (final snapshot): 101 models changed
  lowest price; 13 lost all Meta quotes, 9 gained.
- Rotation: Apple patrol (subagent, page fetches). Coverage
  47/57 pinned prices verified unchanged vs 2026-12-18, 3/57
  delisted as before (iPad mini A17 Pro, AirPods 4 ANC, Watch
  Ultra 3), 7/57 unverified (MBP M5 Max / PROLED pairs, iMac
  12-core 512GB, Mac mini M6 24GB/512GB, MacBook Neo 512GB); no
  price or stock changes confirmed. MPN flags unchanged: Magic
  Keyboard Touch ID pinned MXCK3LL/A not live (live MJLY4LL/A
  $149), HomePod pinned MQJ73LL/A not live (live MDEW4LL/A
  $349). List-only candidates: Apple HomeView $299, AirPods 5
  Wireless Charging Case $149, Vision Pro from $3,699, Magic
  Keyboard for iPad Pro 11-inch $299, AirPods Pro 3 Wrist Strap
  (RED) $269. Next patrol: Sony. MX Master 4 retailer hunt stays
  PAUSED. M6 UPC resolved 2026-11-07. DualSense White UPC: no
  new evidence.
- Price history: rebuild added Dec 23 (47 days, 7,840 points, 192
  models). History tests re-pinned to Dec 23 (coverage end, days,
  XM5 days_with_data, history_points). Tests 66 passed. Eval: 606
  models, 270 verified, 509 with quotes, 2,338 suspected.
- Watch items: Meta Quest 3s identified endpoint still 404 (Beach
  Camera); Garmin Edge 1050 @ 6ave newly 404; BrandsMart
  endpoints recovered; Magic Keyboard Touch ID + HomePod 2 MPN
  flags await identifier re-check; PS5 Pro Macy's UPC decision
  still awaits user nod; Nothing Headphone (1) Pro catalog
  naming flag; Insta360 GO 3S naming flag; new Macs
  suspected-only until identified collection reaches them; 4
  unverified feed rows kept in snapshot (Zenbook A14 Target
  $1,527.99, Studio Display NFM $1,484.01, PartyBox Encore
  Essential 2 Ruelala $329.99, Studio Buds+ Staples $189.99).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 186 — 2026-12-24: Daily refresh — 39 moves, 14 page-confirmed, 24 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,100 raw
  listings. Final snapshot (after verification rebuild) 2,362
  offers / 511 models (prev 2,338 / 509); 39 moves, 511 new / 493
  disappeared quotes; pairs 2,214 -> 2,232. Exclusions (final
  rebuild): title-mismatch 6,401, known-bad 297, non-us/blocked
  2,483, marketplace 317, prev-median-sanity 56. Pre-verification
  diff was 59 moves (45 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-23: Meta Quest 3s + Kraken V4 Pro @ Beach Camera,
  Series X @ ShopCGX, Edge 1050 @ 6ave, vivoactive 6 @ Heart Rate
  Monitors USA, Tab S10 FE+ @ Datavision 404s; Silarius Buds3 FE
  bundle title). Zero moves. Verified ranking unchanged: 191
  models, 212 matched. Site snapshot: 606 models, 2,570 offers,
  531 models with offers.
- Browser verification batch (45 rows over $5, three parallel
  subagents): 14 CONFIRMED, 24 FALSIFIED (+24 KNOWN_BAD), 7
  UNVERIFIED. Confirmed: ULT Tower 9 NFM $899.99, PartyBox Club
  120 Downeycamera $399.95, Lily 2 Summitracing $199.99, INZONE
  Mouse A Target $98, WH-CH520 P.C. Richard $38 (out of stock) +
  Target $69.99, ROG Pelta ASUS $79.99, AW2725QF Staples $279.99,
  K2 HE Special Byok $129.99 (sold out), K2 Max Keychron $93.74,
  TUF VG27AQ3A Walmart $183, AirPods 4 ANC Pzdeals $148.99, Xbox
  Wireless Headset Microsoft $107.99, Studio Buds+ Ivory Staples
  $184.89. Falsified highlights: marketplace sellers behind
  Walmart (Victus 15 Geeks and Express, ZenWiFi BT10 1-pack
  Hidden Path, S90H Walts TV bundle, Series X Holiday Coming
  white digital, Series S Daily Spirit Deals region-free, Bar
  1000 MK2 Walts TV bundle, Bar 500MK2 not Bar 500, C6 65 Beach
  Camera, Tab S10 Lite HotDeals, MX Master 4 Hidden Path), Macy's
  (PS5 1TB two-controller bundle $1,211.99 page, Series S
  $715.99 page, INZONE H3 Focus Camera), Best Buy (Venu X1
  Sports-and-Gadgets, Oakley HSTN Amethyst Transitions not
  Clear); wrong variants (Mac Studio M5 Max B&H $3,999 = 4TB
  config, Mac mini M6 Expercom $1,529 = 24GB/1TB, Area-51 Dell
  $6,449.99 vs $5,049.99 5090/1TB page, Strix G16 ASUS = 2023
  series, AeroFit 2 Soundcore = AI Assistant edition, QuadCast 2
  HyperX = QuadCast 2 S, Pulsefire Haste 2 HyperX $49.99 =
  White); stale rows (Aurora Dell $1,999.99 no such config, Lily
  2 Roadrunnersports $249.99 vs $199.99 page). Unverified kept in
  snapshot: AeroFit 2 Eufy $259.98 (404), C6 65 Lg $1,399.99 +
  Crutchfield $1,399.99 (no fresh price), Sport Open Earbuds Bose
  $159, G502 Hero Dell $79.99, Alienware Pro Keyboard Dell
  $179.99, WF-C510 Electronic Express $49.99. Post-rebuild
  surfaced rows unverified: Bar 1000 MK2 Walmart $1,019.99,
  Series X Walmart $1,269, Series S Macy's $781.99 / Walmart
  $668.
- Lowest-price analysis (final snapshot): 105 models changed
  lowest price; 14 lost all Meta quotes, 16 gained.
- Rotation: Sony patrol (subagent, page fetches). Coverage 20/55
  verified with fresh price evidence, 35/55 unverified; no
  delisting confirmed. Confirmed changes vs 2026-12-19: Pulse
  Elite Midnight Black $109 -> $149 (deal ended 12-21), Pulse
  Explore Midnight Black $119 -> $149, Access Controller $59 ->
  $89, WH-CH720N $78 sale out of stock (timing unproven). No MPN
  flags. List-only candidates: WH-CH730N $98, 1000X THE
  COLLEXION $498/$548, INZONE M10S II $949.99, BRAVIA Bar 5 /
  System 6, DualSense LE variants. Next patrol: Nintendo. MX
  Master 4 retailer hunt stays PAUSED. M6 UPC resolved 2026-11-07.
  DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 24 (48 days, 8,031 points, 192
  models). History tests re-pinned to Dec 24 (coverage end, days,
  XM5 days_with_data, history_points). Tests 66 passed. Eval: 606
  models, 270 verified, 531 with quotes, 2,358 suspected.
- Watch items: Meta Quest 3s identified endpoint still 404 (Beach
  Camera); Garmin Edge 1050 @ 6ave still 404; Magic Keyboard
  Touch ID + HomePod 2 MPN flags await identifier re-check; PS5
  Pro Macy's UPC decision still awaits user nod; Nothing
  Headphone (1) Pro catalog naming flag; Insta360 GO 3S naming
  flag; new Macs suspected-only until identified collection
  reaches them; 7 unverified feed rows kept in snapshot (above).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 187 — 2026-12-25: Daily refresh — 48 moves, 19 page-confirmed, 30 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,102 raw
  listings. Final snapshot (after verification rebuild) 2,340
  offers / 514 models (prev 2,362 / 511); 48 moves, 429 new / 449
  disappeared quotes; pairs 2,232 -> 2,212. Exclusions (final
  rebuild): title-mismatch 6,341, known-bad 334, non-us/blocked
  2,507, marketplace 336, prev-median-sanity 59. Pre-verification
  diff was 74 moves (62 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-24). 1 move: Buds4 Pro White Datavision $199.99 ->
  $189.99. Verified ranking unchanged: 191 models, 212 matched.
  Site snapshot: 606 models, 2,546 offers, 535 models with offers.
- Browser verification batch (62 rows over $5, three parallel
  subagents): 19 CONFIRMED, 30 FALSIFIED (+30 KNOWN_BAD), 13
  UNVERIFIED. Confirmed: Mac mini M6 24/512 NFM $1,299, C6 65
  Abcwarehouse $1,399.99, Kindle Colorsoft Best Buy $169.99, FRAME
  4000D RS Corsair $79.99, RT-BE58U B&H $149.99, Titan II Corsair
  $154.99 / Best Buy $179.99, G502 Hero Dell $69.99 (OOS), Brio 500
  B&H $129.99 / Logitech $99.99, Series X Macstarcamera $1,199.99,
  Bar 1000 MK2 Walmart $899.95, Surface TB4 Dock Microsoft
  $299.99, AirPods 4 ANC Pzdeals $169, Magic Mouse Best Buy
  $79.99, Haste 2 Pro Nextrend08 $349.98 (sold out), MacBook Pro
  14 PROLED Best Buy $2,899, ULT Tower 10 Best Buy $799, Quest 3S
  Golf+ VR $349.99 (sold out). Falsified highlights: marketplace
  sellers behind Walmart/Best Buy/Target (Series X Holiday Coming
  white digital, Series S 1899MART, WH-CH520 Beach Camera bundle,
  Tab S10 Lite Spice Mobile intl, Crusher ANC 2 DrMegaDeals, Quest
  3S PC Heaven, TUF VG27AQ3A Garner Supply, Buds3 NewTech, G502
  Hero CompNex, GoPro Novaa, Cloud Alpha Hidden Path mouse page);
  wrong variants (Mac mini B&H 256GB, Zephyrus RTX 5070 config,
  Kindle Scribe no-light Graphite, N64 Grape used, Lily 2 Active,
  Q3 Max Banana, MX Master 4 Adobe Edition, Harpe II Ace Red, Q1
  Knob variant, TB4 Dock T8I-00007); stale/bundle (Music Frame Abt
  $297.99 page, Studio Display B&H $1,549 page, Oakley Macy's
  $299.25 Prizm, Series S Macy's $812.99 page, Anker charging-base
  bundle, Q800F Walt's open-box, C6 Abt $1,499.99 page, Crusher
  BJ's Black, Solaris Japan import). Unverified kept in snapshot:
  iPad Air M4 Sam's Club $729/$929 (bot wall), K2 HE Byok $103.99,
  Zone Vibe 100 Office Depot $79.99, DeathAdder V4 Pro Electronic
  Express $129.99, Keychron Lcdmould rows, K3 Max Keychron
  $72.49, PRO X Superlight 2 Goodsuite $186.93, Cloud III Lpdica
  $40.59 x2 (404). Post-rebuild surfaced rows unverified: Zephyrus
  ASUS $3,599.99, Series S Macy's $869.99, Series X Walmart
  $1,185, Tab S10 Lite Walmart $299.98.
- Lowest-price analysis (final snapshot): 104 models changed
  lowest price; 11 lost all Meta quotes, 14 gained.
- Rotation: Nintendo patrol (subagent, page fetches). Coverage
  16/18 verified, no price changes vs 2026-12-20; Switch Lite
  Turquoise ($229.99) and Switch Pro Controller ($79.99) JSON-LD
  OutOfStock -> InStock (flip unconfirmed, JSON-LD has flipped
  both ways before); 2 carrying cases still no US page; Alarmo
  Black variant unconfirmable. No MPN flags. List-only candidates:
  Switch 2 bundles, Zelda 40th items. Next patrol: Logitech. MX
  Master 4 retailer hunt stays PAUSED. M6 UPC resolved 2026-11-07.
  DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 25 (49 days, 8,222 points, 192
  models). History tests re-pinned to Dec 25 (coverage end, days,
  XM5 days_with_data, history_points). Tests 66 passed. Eval: 606
  models, 270 verified, 514 with quotes, 2,340 suspected (Meta
  snapshot); site snapshot 535 with offers, 2,334 suspected.
- Watch items: Meta Quest 3s identified endpoint still 404 (Beach
  Camera); Garmin Edge 1050 @ 6ave still 404; Magic Keyboard
  Touch ID + HomePod 2 MPN flags await identifier re-check; PS5
  Pro Macy's UPC decision still awaits user nod; Nothing
  Headphone (1) Pro catalog naming flag; Insta360 GO 3S naming
  flag; new Macs suspected-only until identified collection
  reaches them; 13 unverified feed rows kept in snapshot (above).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 188 — 2026-12-26: Daily refresh — 46 moves, 11 page-confirmed, 23 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,101 raw
  listings. Final snapshot (after verification rebuild) 2,361
  offers / 504 models (prev 2,340 / 514); 46 moves, 443 new / 416
  disappeared quotes; pairs 2,212 -> 2,239. Exclusions (final
  rebuild): title-mismatch 6,304, known-bad 317, non-us/blocked
  2,546, marketplace 330, prev-median-sanity 53. Pre-verification
  diff was 63 moves (46 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-25). 0 moves. Verified ranking unchanged: 191 models,
  212 matched. Site snapshot: 606 models, 2,567 offers, 525 models
  with offers.
- Browser verification batch (46 rows over $5, three parallel
  subagents): 11 CONFIRMED, 23 FALSIFIED (+23 KNOWN_BAD), 12
  UNVERIFIED. Confirmed: C6 65 Worldwidestereo $1,599.99, G515
  TKL Tactile Lenovo $159.99, G502 X Plus Lenovo $159.99, G502 X
  Lightspeed Lenovo $140.35, OpenDots Air Black RC Willey $129.99
  / Shokz $129.95 / Noboundariessport $129.95 (pre-order), MX Keys
  Mini Lenovo $99.99, U2725QE Tecisoft $873.89, HW-QS700F Tecisoft
  $473.74, Elite Series 2 Core White P.C. Richard $149.99 (OOS).
  Falsified: marketplace sellers behind Walmart/Best Buy/Target/
  Bloomingdale's (WH-1000XM5 AVC Photo, MX Keys S Hidden Path,
  C6 65 Beach Camera, Tab S10 Lite DealZone, Series X Ozeal,
  QuadCast 2 ExcellentBuyJames, Haste 2 + Cloud Alpha HP, Switch
  OLED White Michael Electronics 2, G335 antonline, G305
  SpaceBound, Brio 500 IPC-STORE, Tour One M3 World Wide Stereo,
  Watch7 EXPO PLANET, PartyBox 130 third-party returns); wrong
  variants (Mac Studio B&H 64GB/2TB $4,299 page, Descent Mk3i,
  AW2725QF, Oakley HSTN lenses-only, OpenDots 2 Grey, K380 Rose);
  bundle/stale (ULT Field 7 pair+bundle BuyDig, RT-BE92U ASUS page
  $289.99). Unverified kept in snapshot: Studio Display NFM
  $1,855 (glass variant contradictory), AeroFit 2 Eufy $129.99
  (404), AirTag Pzdeals $24, OpenRun Air 2 Thefeed $129.95, G502
  Hero Lenovo $69.99 (color unstated), K2 Max Keychron $78.74,
  K2 HE Lcdmould $97.99, Cloud III Lpdica $48.99 x2 (404), Series
  S Macy's $842.99, BlackWidow V4 X Electronic Express $84.99,
  Xbox Stereo Headset ShopMyExchange $19.95. Post-rebuild
  surfaced row unverified: Tab S10 Lite Walmart $399.99.
- Lowest-price analysis (final snapshot): 103 models changed
  lowest price; 16 lost all Meta quotes, 6 gained.
- Rotation: Logitech patrol (subagent, logitech.com US). Coverage
  38/42 checked; broad holiday-sale direct prices below catalog
  notes (MX Vertical $99.99, Brio 500 $99.99, MX Anywhere 3S
  $69.99, G502 HERO $39.99, G305 $29.99, PRO X TKL $124.99+,
  Astro A50 X $299.99); MX Master 4 Graphite $119.99 in stock.
  Flags: G502 X wired White OOS (Black unconfirmed), G435 / K380
  original / Zone Vibe 125 absent from US direct, G915 X pair
  category-delisted but PDPs live; MPN flags: G502 X Plus PDP now
  leads with HERO 44K refresh (pinned 25K 910-006160 no longer
  the direct default; same for G502 X Lightspeed 910-006178),
  PRO X3 White 981-001739 vs Abt 981-001746, G915 X TKL internal
  conflict 920-012715 vs 920-012726, PRO X3 catalog note stale
  (direct $219.99 sale, not $189.99). List-only candidates noted
  (Mobi Fold, MX Keypad, Pebble Keys 2 K380s, G305 X pair, Brio
  300/4K, etc.), none added. Next patrol: small brands. MX Master
  4 retailer hunt stays PAUSED. M6 UPC resolved 2026-11-07.
  DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 26 (50 days, 8,413 points, 192
  models). History tests re-pinned to Dec 26 (coverage end, days,
  XM5 days_with_data, history_points). Tests 66 passed. Eval: 606
  models, 270 verified, 504 with quotes, 2,361 suspected (Meta
  snapshot); site snapshot 525 with offers.
- Watch items: Meta Quest 3s identified endpoint still 404 (Beach
  Camera); Garmin Edge 1050 @ 6ave still 404; Magic Keyboard
  Touch ID + HomePod 2 MPN flags await identifier re-check; PS5
  Pro Macy's UPC decision still awaits user nod; Nothing
  Headphone (1) Pro catalog naming flag; Insta360 GO 3S naming
  flag; new Macs suspected-only until identified collection
  reaches them; Logitech MPN flags above; 12 unverified feed rows
  kept in snapshot (above).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 189 — 2026-12-27: Daily refresh — 37 moves, 20 page-confirmed, 21 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,097 raw
  listings. Final snapshot (after verification rebuild) 2,277
  offers / 501 models (prev 2,361 / 504); 37 moves, 375 new / 467
  disappeared quotes; pairs 2,239 -> 2,147. Exclusions (final
  rebuild): title-mismatch 6,354, known-bad 322, non-us/blocked
  2,560, marketplace 337, prev-median-sanity 56. Pre-verification
  diff was 56 moves (49 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-26). 1 move: WF-1000XM6 Black ListenUp $248.00 ->
  $328.00 (page-confirmed in the Meta batch). Verified ranking
  unchanged: 191 models, 212 matched. Site snapshot: 606 models,
  2,485 offers, 522 models with offers.
- Browser verification batch (49 rows over $5, three parallel
  subagents; Walmart rows read via the Walmart connector):
  20 CONFIRMED, 21 FALSIFIED (+21 KNOWN_BAD), 8 UNVERIFIED.
  Confirmed, mostly post-holiday sale ends: Monitor III ANC
  Cream Marshall $379.99, SoundLink Max Staples $399.00,
  PartyBox 130 JBL $449.95, Kraken V4 Pro BrandsMart $299.77,
  MDR-MV1 ListenUp $418.00, WF-1000XM6 ListenUp $328.00, Echo
  Show 8 Best Buy $99.99, Osmo Pocket 3 Uniquephoto $439.00,
  WH-CH520 Target $69.99, K380 Tecisoft $92.59, G515 TKL Target
  $129.99, Fire TV Stick 4K Max Home Depot / NFM $49.99, Crusher
  Evo Staples $209.99, Quest 3 Macstarcamera $649.99 (OOS),
  WH-1000XM4C Target $199.99, Magic Mouse Target $79.99, K2 Max
  Keychron $93.74, SN30 Pro Best Buy $44.99, Watch7 Tecisoft
  $455.16. Falsified: marketplace sellers behind Walmart / Best
  Buy / Macy's (Crusher ANC 2 Hidden Path, Technics AZ100
  Panasonic x2, Series X Ozeal, OMEN 27qs Mot Goodz, Astro A50 X
  Factory Depot, Series S Brookhaven, ZenWiFi BT10 1-pack ASUS,
  Buds3 FE LatAm open-box Lifeline786, G502 X Plus via Adorama);
  wrong variants (Mac mini 16GB/256GB B&H, Kindle Graphite NFM,
  Mac mini 1TB Expercom, OpenDots 2 Grey, OpenDots Air Purple,
  OpenRun Black); bundle/stale (Mini 5 Pro hard-case bundle
  Adorama, MacBook Pro NFM page $4,298, Studio Display NFM page
  $1,529.00, Series S Macy's page $844.99, PRO X TKL Staples page
  $220.00). Unverified kept in snapshot: PartyBox Club 120 BJ's
  $299.99, RT-BE92U ASUS $219.99, Osmo Pocket 3 DJI $549.00,
  Fire TV Stick Lowes $49.99, MagGo Eufy $115.98 (404), Bose TV
  Speaker $199.00, Superlight 2c Highohay $176.99, G502 Hero
  Macy's $72.44 (429). Post-rebuild surfaced rows unverified:
  Series X Walmart $1,230.00, Series S Walmart $749.00.
- Lowest-price analysis (final snapshot): 91 models changed
  lowest price; 13 lost all Meta quotes, 10 gained.
- Rotation: small-brands patrol (subagent, official US pages).
  Coverage 13/34 price-verified (upstream 429 during parallel
  checks; blocked opens not retried — sequential opens next
  patrol); 7 confirmed sale-end rises, 0 stock flips: Beats
  Studio Buds+ Ivory $169.99, Solo 4 Matte Black $199.99 (both
  apple.com), HERO13 Black $499.99, OpenDots 2 Black $199.95,
  Monitor III ANC Cream Best Buy $279.99, Technics AZ100
  $299.99, LG C6 65 Best Buy anchor $1,399.99. Flags: Hisense
  QD7 55" exact MPN 55QD75SFC not found at Best Buy (possible
  delisting, unverified), Sennheiser MTW4 refurb-only page,
  Insta360 GO 3S Cosmic vs Midnight naming, Insta360 sale may
  end early 12/28, Shokz Costco deals through 12/27 unconfirmed
  last-day. List-only candidates noted, none added. Next patrol:
  Apple. MX Master 4 retailer hunt stays PAUSED. M6 UPC resolved
  2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 27 (51 days, 8,604 points, 192
  models). History tests re-pinned to Dec 27 (coverage end, days,
  XM5 days_with_data, history_points). Tests 66 passed. Eval: 606
  models, 270 verified, 501 with quotes, 2,277 suspected (Meta
  snapshot); site snapshot 522 with offers.
- Watch items: Meta Quest 3s identified endpoint still 404 (Beach
  Camera); Garmin Edge 1050 @ 6ave still 404; Magic Keyboard
  Touch ID + HomePod 2 MPN flags await identifier re-check; PS5
  Pro Macy's UPC decision still awaits user nod; Nothing
  Headphone (1) Pro catalog naming flag; Insta360 GO 3S naming
  flag; new Macs suspected-only until identified collection
  reaches them; Logitech MPN flags from 2026-12-26; Hisense QD7
  flag above; 8 unverified feed rows kept in snapshot (above).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier changes,
  no DECISIONS.md changes, no models added, no Amazon touch, no
  spending, no registrations, no purchases.

## 190 — 2026-12-28: Daily refresh — 120 moves, 41 page-confirmed, 66 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,099 raw
  listings. Final snapshot (after verification rebuild) 2,336
  offers / 496 models (prev 2,277 / 501); 120 moves, 444 new / 383
  disappeared quotes; pairs 2,147 -> 2,208. Exclusions (final
  rebuild): title-mismatch 6,302, known-bad 357, non-us/blocked
  2,541, marketplace 325, prev-median-sanity 55. Pre-verification
  diff was 174 moves (158 over $5) — a holiday sale-end wave,
  mostly Sony/Logitech/Anker rises back to list.
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-27). 12 moves, all sale-end rises: WF-1000XM6 Datavision
  $248.00 -> $328.00 / Moon Audio $248.00 -> $329.99, LinkBuds
  Clip Datavision $165.00 -> $228.00, Buds4 Pro White Datavision
  $189.99 -> $249.99, INZONE H5 Focus $118.00 / Datavision
  $140.00 -> $178.00, Buds4 Datavision $129.99 -> $179.99,
  WH-1000XM5 Focus $348.00 -> $398.00, SoundLink Plus Beach
  $199.00 -> $239.00, LinkBuds Fit Worldwidestereo $198.00 ->
  $228.00, WH-1000XM6 Audio46 $349.99 -> $379.99, SoundLink Max
  Beach $289.00 -> $299.00. Verified ranking unchanged: 191
  models, 212 matched. Site snapshot: 606 models, 2,537 offers,
  524 models with offers.
- Browser verification batch (158 rows over $5, six parallel
  subagents; Walmart rows read via the Walmart connector):
  41 CONFIRMED, 66 FALSIFIED (+61 KNOWN_BAD; 5 stale-crawl
  falsified kept unverified, not blocklisted — INZONE E9
  Audio46, KBD-H75 Focus Camera, MDR-M1 Audio46, G502 Hero and
  PRO X 2 BrandsMart, where the page crawl predated the sale
  end and the list price may now be real), 51 UNVERIFIED (many
  tool-side 429 from parallel opens and Sony-direct 403s; kept
  in snapshot, not reported as confirmed — a higher unverified
  count than usual because the move count tripled). Confirmed
  incl. ULT Tower Max Abt $1,198.00, tactix 8 Tridot $1,299.99,
  Edge 850 Playtristore $599.99, SoundLink Max Target $399.99,
  Osmo Pocket 3 DJI $439.00, AirPods Max 2 NFM $444.51 (OOS),
  MDR-MV1 B&H $418.00 / Audio46 $419.99 (OOS), MDR-M1 B&H
  $268.00, LinkBuds Clip ListenUp $228.00, ULT Wear $148.00 at
  B&H / BuyDig / Sweetwater, Pixel Buds Pro 2 B&H $229.99,
  PlayStation Portal Ourlum $532.26. Falsified: marketplace
  sellers behind Walmart / Best Buy / Macy's / Target
  (Datavision, Ozeal, AnkerDirect, Focus Camera, DataVision,
  WackyJacky, Spice Mobile with an international Tab S10 Lite,
  ATHQ, Great Office Deals, Electronic Express); wrong
  variants (Pixel Buds 2a Iris at B&H and Best Buy, AirPods
  Max 2 Orange, Descent G2 Paloma, Lily 2 Classic leather,
  Era 100 SL White, SRS-XB100 Orange, XTREME 4 Blue, Instinct
  3 Solar for AMOLED, AW2725DM for AW2725D, Legion/IdeaPad
  wrong MPNs, M650 L for M650, LinkBuds Clip /V and INZONE H3
  black URL variants); comp/list-price feed rows (ULT Field
  5/1 RC Willey still on sale, SoundLink Flex and MDR-7506 and
  Space One Pro at Abt, Nordstrom Sony rows still at sale
  prices on fresh crawls); bundle/pre-owned/affiliate (Quest
  3S 256GB EDU bundle Knoxlabs, PS5 two-controller Macy's,
  Sleep A30 Target bundle, Tune Buds 2 pre-owned Plug, 140W
  adapter Amazon-affiliate Primetechsupport). Post-rebuild
  surfaced rows unverified: Legion 5a Lenovo $2,489.99, Space
  2 Pro Walmart $314.97, IdeaPad 5 Best Buy $1,129.63.
- Lowest-price analysis (final snapshot): 114 models changed
  lowest price; 20 lost all Meta quotes, 15 gained.
- Rotation: Apple patrol (subagent, sequential searches, no
  429). 47/57 verified at exactly the 2026-12-23 price, 0
  price/stock/delisting changes, same 3 delisted (iPad mini
  A17 Pro, AirPods 4 ANC, Watch Ultra 3), 7 high-end configs
  unverified (same set). MPN flags unchanged: Magic Keyboard
  Touch ID pinned MXCK3LL/A still not live (live MJLY4LL/A
  $149 InStock), HomePod pinned MQJ73LL/A still not live (live
  MDEW4LL/A $349). List-only candidates rechecked, none added:
  HomeView $299, AirPods 5 Wireless $149, Vision Pro $3,699,
  Magic Keyboard iPad Pro 11 $299. Next patrol: Sony. MX
  Master 4 retailer hunt stays PAUSED. M6 UPC resolved
  2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 28 (52 days, 8,795 points,
  192 models). History tests re-pinned to Dec 28 (coverage end,
  days, XM5 days_with_data, history_points, matched-snapshot
  date). Tests 66 passed. Eval: 606 models, 270 verified, 496
  with quotes, 2,336 suspected (Meta snapshot); site snapshot
  524 with offers.
- Watch items: Meta Quest 3s identified endpoint still 404
  (Beach Camera); Garmin Edge 1050 @ 6ave still 404; Magic
  Keyboard Touch ID + HomePod 2 MPN flags await identifier
  re-check; PS5 Pro Macy's UPC decision still awaits user nod;
  Nothing Headphone (1) Pro catalog naming flag; Insta360 GO
  3S naming flag; new Macs suspected-only until identified
  collection reaches them; Logitech MPN flags from 2026-12-26;
  Hisense QD7 flag from 2026-12-27; 51 unverified feed rows
  kept in snapshot (above), incl. Sony-direct sale-end rows
  corroborated only by other merchants.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 191 — 2026-12-29: Daily refresh — 81 moves, 45 page-confirmed, 52 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards; 12,114 raw
  listings. Final snapshot (after verification rebuild) 2,277
  offers / 502 models (prev 2,336 / 496); 81 moves, 487 new / 525
  disappeared quotes; pairs 2,208 -> 2,170. Exclusions (final
  rebuild): title-mismatch 6,307, known-bad 403, non-us/blocked
  2,566, marketplace 308, prev-median-sanity 60. Pre-verification
  diff was 129 moves (115 over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set as
  2026-12-28; first collect run was killed by SIGTERM at ~10 min
  with no file written, rerun detached completed). 11 moves:
  Garmin sale-end +$100 (Edge 1050 Contender/Focus $599.99 ->
  $699.99, Edge 850 Contender $499.99 -> $599.99, Forerunner 570
  42mm Raspberry Recovery For Athletes $449.99 -> $549.99,
  Instinct 3 AMOLED 45mm $249.99 -> $349.99, Venu 4 45mm
  $449.99 -> $549.99), Edge 1050 Beach $679.99 -> $699.99, Bose
  Beach Camera QC Ultra 2 $349 -> $369 / Ultra Open $269 -> $289
  / SoundLink Plus $239 -> $249, WF-1000XM6 Moon Audio $329.99
  -> $328.00. Verified ranking unchanged: 191 models, 212
  matched. Site snapshot: 606 models, 2,477 offers, 527 models
  with offers.
- Browser verification batch (115 rows over $5, six parallel
  subagents; Walmart rows via Walmart connector): 45 CONFIRMED,
  52 FALSIFIED (+51 KNOWN_BAD; GoPro HERO13 B&H $499.99 falsified
  on UPC conflict — page UPC 810116381616 is Scuba CHDHX-131-RW
  vs pinned CHDHX-131-TH / 810116381821 — kept unverified in
  snapshot pending identifier review, not blocklisted), 18
  UNVERIFIED (kept, not reported as confirmed; incl. 1 stale
  crawl Crutchfield Edge 840). Confirmed incl. Edge 850
  $599.99 at Eriksbikeshop/Playtrisarasota/Wheelandsprocket,
  Edge 1050 Garmin/Gearwest $699.99, tactix 8 Unchartedsupplyco
  $1,299.99, HW-Q990H Lowe's $1,999.99, Odyssey G9 G91F NFM
  $999.99, Mac mini M6 24GB/512GB NFM $1,198.00, Osmo Pocket 3
  B&H $439.00, INZONE E9 Macy's $148.00, MDR-MV1 Pro Audio
  Design $419.99. Falsified: marketplace sellers behind Walmart
  / Best Buy / Macy's (AnkerDirect, SPOGLINK, Hooray Store,
  Hidden Path, FrontRow Tech, 6AVE, Focus Camera, Certified
  Brands, Beach Camera, PC Heaven, antonline, EXPO PLANET,
  CM Products, Sport AI, Ozeal, World Wide Stereo, Adorama,
  Global Mobiles); wrong variants (Descent G2 Paloma x2, Mk3i
  51mm for Mk3 43mm Scheels $1,599.99, Forerunner 570 size/color
  swaps, Venu 3S for Venu 3, tactix 8 51mm Solar variant URL,
  Studio Display tilt+height MFEW4LL/A, Falchion White, Strix
  Scope NX Storm/Black swaps, ZenWiFi BT10 1-pack x2, Tab S10
  FE+ SM-X620 x2, WH-1000XM6 Platinum Silver URL, G515 GL
  Linear, Wolverine V3 Pro 8K, Legion CTO, Keychron K2M-O3Z,
  vivoactive 6 Pink, Nest Hub Chalk, K950 Spanish/Raw White,
  Xbox Series X Digital White / Series S Region Free);
  bundles (Boom 2 2x $279.98, Space 2 Pro +4 GO, ULT Field 7
  pair $696).
- Lowest-price analysis (final snapshot): 120 models changed
  lowest price; 19 lost all Meta quotes, 25 gained.
- Rotation: Sony patrol (subagent). Coverage 16/55 verified fresh
  (PlayStation Direct crawled today: PS5 Pro $899, Slim 1TB
  $649, Digital $599, DualSense White $74, Edge $199, Portal
  $249, Access $89, Pulse Elite/Explore Midnight Black $149,
  Pulse White $99; Sony Direct Dec 25-26 crawls: WH-1000XM6
  $348, WF-1000XM6 $248 silver proxy, WF-C710N $78, ULT Field 1
  $79.99, Bar 7 $619.99, Bar 9 $1,499.99 list), 39 unverified,
  no delisting confirmed, 0 confirmed changes vs 2026-12-24.
  Sony Direct had not reverted sale prices as of Dec 25-26
  crawls (retailers had); WH-CH720N Pink back to $179.99 list
  suggests $78 sale ended, Black unconfirmed. List-only
  candidates: WH-CH730N $98, 1000X COLLEXION Platinum $498,
  Bar 5 $249.99 OOS (stale), DualSense LE variants $64-$84;
  INZONE M10S II / Bar System 6 unverified. None added. Next
  patrol: Nintendo. MX Master 4 retailer hunt stays PAUSED. M6
  UPC resolved 2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 29 (53 days, 8,986 points,
  192 models). History tests re-pinned to Dec 29 (coverage end,
  days, XM5 days_with_data, history_points, matched-snapshot
  date). Tests 66 passed. Eval: 606 models, 270 verified, 502
  with quotes, 2,277 suspected (Meta snapshot); site snapshot
  527 with offers.
- Watch items: Meta Quest 3s identified endpoint still 404
  (Beach Camera); Garmin Edge 1050 @ 6ave still 404; Magic
  Keyboard Touch ID + HomePod 2 MPN flags await identifier
  re-check; PS5 Pro Macy's UPC decision still awaits user nod;
  Nothing Headphone (1) Pro catalog naming flag; Insta360 GO 3S
  naming flag; new Macs suspected-only until identified
  collection reaches them; Logitech MPN flags from 2026-12-26;
  Hisense QD7 flag from 2026-12-27; GoPro HERO13 B&H UPC
  conflict flag (above); 18 unverified feed rows kept in
  snapshot.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 192 — 2026-12-30: Daily refresh — 65 moves, 25 page-confirmed, 14 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards. Final
  snapshot (after verification rebuild) 2,318 offers / 495 models
  (prev 2,277 / 502); 65 moves, 396 new / 363 disappeared quotes;
  pairs 2,170 -> 2,203. Pre-verification diff was 77 moves (60
  over $5).
- Identified stream: 68 models, 78 offers, 7 skipped (same set;
  first run hit the 900 s timeout with no file, second run was
  killed by a service restart, third detached run completed).
  0 moves, 0 new, 0 disappeared. Verified ranking unchanged:
  191 models, 212 matched. Site snapshot: 606 models, 2,525
  offers, 525 models with offers.
- Browser verification batch (60 rows over $5, three parallel
  subagents; Walmart rows via Walmart connector): 25 CONFIRMED,
  14 FALSIFIED (+14 KNOWN_BAD), 21 UNVERIFIED (kept in snapshot,
  not confirmed; incl. browser.open 429 rate-limit rows not
  retried). Confirmed incl. Garmin sale-end rises continuing
  (Edge 1050 $699.99, Edge 850 $599.99, Enduro 3 $799.99-$899.99,
  Venu X1 Bass Pro $699.99, Edge 1040 Solar Kohl's $749.99),
  Lenovo Legion 5a $2,066.99, DJI Neo 2 B&H $259.00, Sony INZONE
  H9 Unique Photo $199.00, Corsair rises (K65 Pro Mini $149.99,
  HS80 Max $149.99) and K70 Pro TKL $119.99, ASUS RT-BE92U
  $289.99 (out of stock). Falsified: marketplace sellers behind
  Walmart/Best Buy (Eternal Photo, Delight Tech, Chuanyue,
  AVC Photo, WackyJacky, Yasin Retailers, antonline, HotDeals,
  Platinum Supply Group), wrong variant (Mac mini M6 B&H $799 is
  16GB/256GB, Shokz OpenDots 2 Grey not Black), bundle (JBL
  PartyBox 520 + cover at Macy's), non-US (Easyourlife GBP/EU
  listing, Galaxy Tab S10 Lite International Version).
- Rotation: Nintendo patrol. Coverage 16/18 verified fresh on
  nintendo.com US product pages, 0 price changes vs 2026-12-25,
  no delistings; Switch Lite Turquoise JSON-LD flipped
  InStock -> OutOfStock (unconfirmed, JSON-LD has flipped both
  ways). List-only candidates unchanged, none added. Next
  patrol: Logitech. MX Master 4 retailer hunt stays PAUSED.
  M6 UPC resolved 2026-11-07. DualSense White UPC: no new
  evidence.
- Price history: rebuild added Dec 30 (54 days, 9,177 points,
  192 models). History tests re-pinned to Dec 30 (coverage end,
  days, XM5 days_with_data, history_points, matched-snapshot
  date). Tests 66 passed. Eval: 606 models, 270 verified, 495
  with quotes, 2,318 suspected (Meta snapshot); site snapshot
  525 with offers.
- Watch items: Meta Quest 3s identified endpoint still 404
  (Beach Camera); Garmin Edge 1050 @ 6ave still 404; Magic
  Keyboard Touch ID + HomePod 2 MPN flags await identifier
  re-check; PS5 Pro Macy's UPC decision still awaits user nod;
  Logitech MPN flags from 2026-12-26; Hisense QD7 flag from
  2026-12-27; GoPro HERO13 B&H UPC conflict flag; 21 unverified
  feed rows kept in snapshot (incl. Sony WH-CH520 Target
  suspect bundle slug).
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 193 — 2026-12-31: Daily refresh — 38 moves, 19 page-confirmed, 16 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards, 12,113
  raw listings. Final snapshot (after verification rebuild)
  2,313 offers / 496 models (prev 2,318 / 495); 38 moves, 304
  new / 311 disappeared quotes; pairs 2,203 -> 2,196.
  Pre-verification diff was 51 moves (41 over $5). Exclusions
  (final rebuild): title-mismatch 6,305, known-bad 377,
  non-us/blocked 2,550, marketplace 302, prev-median-sanity 67.
- Identified stream: 62 models, 67 offers, 18 skipped. The 11
  extra skips vs the usual 7 were HTTP 429 rate-limits (Golf+
  VR, JustPressPlay, Focus Camera, ListenUp, Moon Audio,
  ShopCGX, Beach Camera, Heart Rate Monitors USA, Recovery For
  Athletes, CompTechDirect, Expercom, Audio46) — logged, not
  worked around; the merge falls back to each missing model's
  previous identified quotes, so the verified ranking is
  unchanged: 191 models, 212 matched. 4 moves: HyperX Alloy
  Rise 75 $99.99 -> $169.99, QuadCast 2 S $199.99 -> $159.99,
  Bose SoundLink Flex 2 Beach $119 -> $159, SoundLink Max
  Beach $299 -> $275. Site snapshot: 606 models, 2,519 offers,
  524 models with offers.
- Browser verification batch (41 rows over $5, three parallel
  subagents; Walmart rows via Walmart connector): 19 CONFIRMED,
  16 FALSIFIED (+16 KNOWN_BAD), 6 UNVERIFIED (kept in snapshot,
  not confirmed). Confirmed incl. ThinkPad T16 Gen 4 B&H
  $1,899.00, Mac Studio M5 Max 36GB/512GB Costco $2,249.99
  (out of stock), ROG Strix OLED XG27ACDMS ASUS $649.00,
  MDR-MV1 Guitar Center $418.00, Edge 540/840 Abt
  $349.99/$449.99, Bose Soundbar 600 $369.00 x2, Surface Dock
  Microsoft $234.99 / Antonline $195.00, HyperX rises/falls
  matching the identified stream. Falsified: marketplace
  sellers behind Walmart (Lagselectronics, Cowboy Joe's,
  Daily Spirit Deals, Al's Variety bundle, IOT Warehouse,
  HP-via-Walmart, The Deal Source), Best Buy (Video & Audio
  Center, IPC-STORE) and Bloomingdale's; wrong model (MSI
  MAG 321UPD IPS $501.44 for 321UP QD-OLED, Pulsefire Haste 2
  mouse for Cloud Alpha headset); DraftKings Crowns-only
  $679; stale feed prices (Macy's Xbox $758.99 vs page
  $754.99, Joy-Con grip $33.99 vs $39.88, LinkBuds Fit Macy's
  $198 vs $228). Post-rebuild surfaced rows unverified:
  QuadCast 2 Walmart $116.90, Xbox Series S Macy's $819.99 /
  Walmart $699.90.
- Rotation: Logitech patrol (subagent, logitech.com US).
  Coverage 39/42 (36 in stock, 2 sold out, 1 not available;
  K380 original, PRO X3 Black, Zone Vibe 125 absent). Holiday
  direct sale ended: MX Anywhere 3S $69.99 -> $89.99 sold out,
  MX Vertical $99.99 -> $119.99, G502 HERO $39.99 -> $49.99,
  G305 $29.99 -> $59.99, PRO X TKL -> $219.99, Astro A50 X
  $299.99 -> $349.99; MX Master 4 Graphite $119.99 in stock,
  Brio 500 $99.99 unchanged. G915 X pair back in index with
  live PDPs; G502 X Plus/Lightspeed HERO 44K-refresh MPN flags
  stand. List-only candidates noted, none added. Next patrol:
  small brands. MX Master 4 retailer hunt stays PAUSED. M6 UPC
  resolved 2026-11-07. DualSense White UPC: no new evidence.
- Price history: rebuild added Dec 31 (55 days, 9,368 points,
  192 models). History tests re-pinned to Dec 31 (coverage
  end, days, XM5 days_with_data, history_points). Tests 66
  passed. Eval: 606 models, 270 verified, 496 with quotes,
  2,313 suspected (Meta snapshot); site snapshot 524 with
  offers.
- Watch items: identified-stream 429 skips today (11 merchants,
  above) — watch whether they clear tomorrow; Meta Quest 3s
  identified endpoint still 404 (Beach Camera); Garmin Edge
  1050 @ 6ave still 404; Magic Keyboard Touch ID + HomePod 2
  MPN flags await identifier re-check; PS5 Pro Macy's UPC
  decision still awaits user nod; Logitech MPN flags from
  2026-12-26 stand; Hisense QD7 flag from 2026-12-27; GoPro
  HERO13 B&H UPC conflict flag; 6 unverified feed rows kept in
  snapshot.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.

## 194 — 2027-01-01: Daily refresh — 59 moves, 22 page-confirmed, 33 falsified, ranking unchanged (191)

- Meta sweep 606/606 OK, 0 failed, four parallel shards, 12,113
  raw listings. Final snapshot (after verification rebuild)
  2,331 offers / 499 models (prev 2,313 / 496); 59 moves, 413
  new / 392 disappeared quotes; pairs 2,196 -> 2,217.
  Pre-verification diff was 88 moves (68 over $5). Exclusions
  (final rebuild): title-mismatch 6,277, known-bad 408,
  non-us/blocked 2,518, marketplace 309, prev-median-sanity 68.
- Identified stream: 53 models, 55 offers, 30 skipped. 26 of
  the skips were HTTP 429 rate-limits (up from 11 extra on
  2026-12-31) — logged, not worked around; the merge falls
  back to each missing model's previous identified quotes, so
  the verified ranking is unchanged: 191 models, 212 matched.
  5 moves, all Keychron sale-end rises: K2 Max Banana $86.24
  -> $114.99, K2 HE Special $111.99 -> $139.99, Q1 Max Carbon
  $203.99 -> $229.99, K8 Ultra 8K $107.99 -> $119.99, B40
  $42.49 -> $49.99. Site snapshot: 606 models, 2,530 offers,
  523 models with offers.
- Browser verification batch (68 rows over $5, four parallel
  subagents; Walmart rows via Walmart connector): 22 CONFIRMED,
  33 FALSIFIED (+33 KNOWN_BAD), 13 UNVERIFIED (kept in
  snapshot, not confirmed; incl. Sam's Club Studio Display
  $3,599 robot-check block, feed title suggests XDR nano
  variant). Confirmed incl. LG OLED C6 65 B&H $1,599.99,
  Legion 5a B&H $1,799.99, Sony ULT Tower 10 Best Buy
  $1,199.99, ZenWiFi BT10 2-pack B&H $799.99, RT-BE86U B&H
  $299.99, Forerunner 970 Fleet Feet $749.99, DJI Osmo Pocket
  3 $439.00, Kindle 16GB Best Buy $119.99, Kindle Colorsoft
  Target $229.99, Echo Time Target $199.99, Fire TV Stick 4K
  Max Abt $84.99, Surface Thunderbolt 4 Dock Target $198.99,
  Razer Viper V3 Pro XoticPC $129.00, WHOOP Peak Best Buy
  $239.00, PRO X TKL B&H $189.99. Falsified: marketplace
  sellers behind Walmart (6AVE, Walts TV, Digitalonline365
  bundle, antonline, Choice Electronics, Daily Spirit Deals,
  Southeast Wholesale) and Best Buy (Michael Electronics 2,
  JAZZER SHACK x2, AnkerDirect, HP Inc, Beach Camera); wrong
  variant/config/color (Keychron switch/color x6, Bose QC
  Ultra 2 Midnight Violet, tactix 8 51mm Solar, Lily 2
  Classic leather, Switch OLED White, Tab S11 256GB, Kindle
  Scribe Graphite no-front-light, ZenWiFi BT10 1-pack, LG C6
  + 5-year coverage bundle, MX Brio Black); non-US (HiCart
  Lebanon, Solaris Japan import); stale/list feed prices
  (JBL Vibe Buds 2 list $64.95 vs sale $39.95, Xbox Elite 2
  feed $159.99 vs page $199.99, Xbox Series S Macy's feed
  $763.99 vs page $760.99).
- Rotation: small-brands patrol (subagent, official US pages,
  sequential opens). Coverage 28/34 price-verified (up from
  13/34 on 2026-12-27, no 429). 13 confirmed sale-end rises,
  0 stock flips: Shokz OpenRun Air 2 $129.95, OpenDots Air
  $129.95, OpenRun Gray $99.95, OpenFit 2 SE Costco $149.99;
  Insta360 X5 $549.99, X6 $699.99; Nothing Headphone (1) Pro
  $399; LG C6 Best Buy $1,599.99; GoPro LIT Hero $269.99;
  Sonos Era 100 $219; Skullcandy Crusher Evo $209.99,
  Crusher ANC 2 $239.99; WHOOP Peak $239/yr. List-only
  candidates noted, none added. Next patrol: Apple. MX Master
  4 retailer hunt stays PAUSED. M6 UPC resolved 2026-11-07.
  DualSense White UPC: no new evidence.
- Price history: rebuild added Jan 1 (56 days, 9,559 points,
  192 models). History tests re-pinned to Jan 1 (coverage
  end, days, XM5 days_with_data, history_points). Tests 66
  passed. Eval: 606 models, 270 verified, 499 with quotes,
  2,331 suspected (Meta snapshot); site snapshot 523 with
  offers.
- Watch items: identified-stream 429 skips worsening (26
  today) — watch whether they clear; Meta Quest 3s identified
  endpoint still 404 (Beach Camera); Garmin Edge 1050 @ 6ave
  connection closed today (was 404); Magic Keyboard Touch ID
  + HomePod 2 MPN flags await identifier re-check; PS5 Pro
  Macy's UPC decision still awaits user nod; Logitech MPN
  flags from 2026-12-26 stand; Hisense QD7 flag from
  2026-12-27 (patrol: exact model still not found, delisting
  possible); GoPro HERO13 B&H UPC conflict flag; 13 unverified
  feed rows kept in snapshot.
- Kindle pin unchanged (B0CFPL6CFY). No catalog identifier
  changes, no DECISIONS.md changes, no models added, no Amazon
  touch, no spending, no registrations, no purchases.
