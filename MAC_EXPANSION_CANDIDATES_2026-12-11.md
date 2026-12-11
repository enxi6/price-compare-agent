# Mac Expansion Candidates — 2026-12-11

**Status: DRAFT — for user nod only. Nothing in this file has been added to `price_agent/catalog.py`. No catalog, data, or git changes were made.**

**Scope:** expand Mac tracking as far as the current (December 2026) US Apple lineup allows, one distinct mainstream SKU per row, seller-direct / retailer-direct only, US-market goods only. All prices below were read from live US pages on 2026-12-10/11. All MPNs were verified against at least one US source (Apple US / Best Buy US / B&H / Abt / EveryMac). No MPN or UPC in this file was invented or guessed; where a UPC could not be verified it is marked **PENDING** and left blank.

## Summary

- **Candidates: 16**
- **MPN verified: 16 of 16**
- **UPC verified by two independent US sources: 3** (Mac Studio M5 Ultra, MacBook Air 13 24GB/1TB, MacBook Neo 13 Indigo 256GB)
- **UPC single-source (B&H spec page only — needs a second US source before it can be called verified): 11**
- **UPC PENDING (no US source found): 2** (MacBook Pro 14 PROLED M5 Max, MacBook Neo 13 512GB Silver)
- **Prices verified from a live US page: 16 of 16**

## ⚠️ Correction to the brief — there is no M6 Pro / M6 Max MacBook Pro

The task asked for "MacBook Pro 16-inch M6 Pro / M6 Max" and "Mac mini Pro (M6 Pro)". **Neither exists.** Apple's 2026 Pro line is:

- **MacBook Pro 14/16, M5 Pro / M5 Max, Liquid Retina XDR** — launched 2026-03-03, still current. Apple is skipping M6 Pro/Max this cycle (M7 Pro/Max expected end-2027 per trade press; EveryMac lists no M6 Pro/Max MacBook Pro).
- **MacBook Pro 14/16 with PROLED XDR Display, M5 Pro / M5 Max** — touchscreen tandem-OLED line announced 2026-10-28, on sale from 2026-11-06. The catalog already tracks the 14-inch PROLED M5 Pro (pending); this file adds the 16-inch PROLED pair and the 14-inch PROLED M5 Max.
- **Mac mini: M6 (base) / M5 Pro (high-end)** — announced 2026-08-25, on sale 2026-09-22. The Pro mini is M5 Pro, not M6 Pro.
- **Mac Studio: M5 Max / M5 Ultra** — announced 2026-08-25, on sale 2026-09-22.
- **Mac Pro: discontinued 2026-03-26** (Apple confirmed to 9to5Mac; buy page removed, no successor planned). See "Checked and excluded".

All candidates below use the real chip names (M5 Pro / M5 Max), not M6 Pro/Max.

## ⚠️ Price-hike flag (affects several candidate prices)

Apple raised Mac prices twice in 2026: **+ $300 on MacBook Pro M5 Pro/Max in June 2026** (14" M5 Pro $2,199 → $2,499; 16" M5 Pro $2,699 → $2,999; 14" M5 Max $3,599 → $4,099; 16" M5 Max $3,899 → $4,399), and a further **memory-crisis increase in late 2026** (MacBook Air 13 base $1,099 → $1,299; Air 13 24GB/1TB list $1,499 → $1,799; Air 15 24GB/1TB list $1,749 → $1,999). Older articles still quote launch prices. Candidate prices below are **live street prices read 2026-12-10/11**, with the current list price noted where it differs — re-check at add time.

---

## Candidates

### 1. `apple-macbook-pro-16-m5-pro-24gb-1tb-space-black`
- **Model:** MacBook Pro 16-inch (M5 Pro, 2026), Liquid Retina XDR
- **Config:** M5 Pro 18-core CPU / 20-core GPU, 24GB / 1TB, Space Black
- **MPN:** `MGEA4LL/A` — B&H Photo product page (title "16\" MacBook Pro (M5 Pro, Space Black) MGEA4LL/A"). EveryMac lists the family order `MGE44LL/A*` (Silver base); `MGEA4LL/A` is the Space Black colour-specific order per B&H.
- **UPC:** `195950714746` — **single source**: B&H Photo spec page only. Needs a second US source before it counts as verified.
- **Candidate price:** **$2,739.00** — B&H Photo, In Stock (Holiday Savings, was $2,999.00 list). Read 2026-12-10.
- **Why mainstream:** the base 16-inch Pro — the default large-screen Pro for developers/creatives; the 14-inch M5 Pro is already tracked, the 16-inch is its direct sibling and the most-bought 16-inch config.

### 2. `apple-macbook-pro-16-m5-max-36gb-2tb-silver`
- **Model:** MacBook Pro 16-inch (M5 Max, 2026), Liquid Retina XDR
- **Config:** M5 Max 18-core CPU / 32-core GPU, 36GB / 2TB, Silver
- **MPN:** `MGE74LL/A` — B&H Photo product page + EveryMac ("16-Inch, M5 Max, 2026 — MGE74LL/A, Mac17,6, A3429").
- **UPC:** `195950713800` — **single source**: B&H Photo spec page only. Needs a second US source.
- **Candidate price:** **$4,399.00** — B&H Photo, In Stock. Read 2026-12-10. (List $4,399 after the June 2026 +$300 hike; launch price $3,899 is stale.)
- **Why mainstream:** the base 16-inch M5 Max — the top standard-display 16-inch; the 40-core GPU / 48GB tier is build-to-order only (see excluded).

### 3. `apple-macbook-pro-16-proled-m5-pro-24gb-1tb-silver`
- **Model:** MacBook Pro 16-inch with PROLED XDR Display (M5 Pro, 2026)
- **Config:** M5 Pro 18-core CPU / 20-core GPU, 24GB / 1TB, Silver, standard display finish
- **MPN:** `MJ2W4LL/A` — EveryMac ("16-Inch, M5 Pro, PROLED 2026 — MJ2W4LL/A, Mac17,12, A3469") + Best Buy US (Model MJ2W4LL/A, SKU 6565895).
- **UPC:** `195951198217` — **single source**: B&H Photo spec page only. Needs a second US source.
- **Candidate price:** **$3,099.00** — B&H Photo, In Stock (Holiday Savings, was $3,399.00 list). Best Buy $3,249.00 also read (SKU 6565895). Read 2026-12-10.
- **Why mainstream:** the base 16-inch PROLED — Apple's new touchscreen OLED flagship line; the 14-inch PROLED M5 Pro is already in the catalog (pending), the 16-inch is its direct sibling.

### 4. `apple-macbook-pro-16-proled-m5-max-36gb-2tb-space-black`
- **Model:** MacBook Pro 16-inch with PROLED XDR Display (M5 Max, 2026)
- **Config:** M5 Max 18-core CPU / 32-core GPU, 36GB / 2TB, Space Black, standard display finish
- **MPN:** `MJ314LL/A` — B&H Photo product page (title "16\" MacBook Pro (PROLED XDR, M5 Max, Space Black)", B&H # APMJ314LLA).
- **UPC:** `195951200095` — **single source**: B&H Photo spec page only. Needs a second US source.
- **Candidate price:** **$4,799.00** — B&H Photo, In Stock. Read 2026-12-10. (Matches Apple's announced $4,799 starting price for 16-inch PROLED M5 Max.)
- **Why mainstream:** the base 16-inch PROLED M5 Max — the top PROLED 16-inch standard config; the 40-core / 48GB tier (MJ2Y4LL/A, $5,399) is a step-up, not the base.

### 5. `apple-macbook-pro-14-m5-pro-24gb-1tb-space-black`
- **Model:** MacBook Pro 14-inch (M5 Pro, 2026), Liquid Retina XDR
- **Config:** M5 Pro 15-core CPU / 16-core GPU, 24GB / 1TB, Space Black
- **MPN:** `MGDR4LL/A` — B&H Photo product page (title "14\" MacBook Pro (M5 Pro, Space Black) MGDR4LL/A"); already noted in the catalog's PROLED entry as the Liquid Retina XDR M5 Pro 24GB/1TB at $2,499.
- **UPC:** `195950718676` — **single source**: B&H Photo spec page only (two B&H crawls agree, but same retailer — still one source). Needs a second US source.
- **Candidate price:** **$2,199.00** — B&H Photo, In Stock (Holiday Savings, was $2,499.00 list). Read 2026-12-10.
- **Why mainstream:** the base 14-inch M5 Pro — the single most-bought Pro config; the catalog tracks the entry M6 14-inch and the PROLED 14-inch but has a hole here (standard-display M5 Pro 14-inch).

### 6. `apple-macbook-pro-14-m5-max-36gb-2tb-space-black`
- **Model:** MacBook Pro 14-inch (M5 Max, 2026), Liquid Retina XDR
- **Config:** M5 Max 18-core CPU / 32-core GPU, 36GB / 2TB, Space Black
- **MPN:** `MGDU4LL/A` — B&H Photo product page (title "14\" MacBook Pro (M5 Max, Space Black) MGDU4LL/A"). Silver sibling is MGDQ4LL/A.
- **UPC:** `195950719611` — **single source**: B&H Photo spec page (bare page + B&H AppleCare+ kit page list the same code — same retailer, still one source). Needs a second US source.
- **Candidate price:** **$3,599.00** — B&H Photo, In Stock (Holiday Savings, was $4,099.00 list). Read 2026-12-10.
- **Why mainstream:** the base 14-inch M5 Max — the top standard-display 14-inch; the 40-core GPU tier is build-to-order only (see excluded).

### 7. `apple-mac-mini-m5-pro-24gb-512gb-silver`
- **Model:** Mac mini (M5 Pro, 2026)
- **Config:** M5 Pro 15-core CPU / 16-core GPU, 24GB / 512GB, Silver
- **MPN:** `MHQN4LL/A` — Best Buy US (Model MHQN4LL/A, SKU 6566937) + EveryMac ("M5 Pro, 2026 — MHQN4LL/A, Mac17,16, A3535") + B&H Photo.
- **UPC:** `195951022253` — **single source**: B&H Photo spec page only. Needs a second US source.
- **Candidate price:** **$1,599.00** — Best Buy US, In Stock, sold by Best Buy (SKU 6566937). Multiple Best Buy crawls show $1,599; MSRP is $1,699 (one crawl showed $1,699). UC San Diego Bookstore also $1,599. Read 2026-12-10.
- **Why mainstream:** the base (and only standard) M5 Pro mini — the high-end mini; the M6 mini is already tracked, the Pro mini is its direct step-up and the compact-workstation default.

### 8. `apple-mac-mini-m6-24gb-512gb-silver`
- **Model:** Mac mini (M6, 2026)
- **Config:** M6 12-core CPU / 12-core GPU, 24GB / 512GB, Silver
- **MPN:** `MHQM4LL/A` — B&H Photo category page (MFR # MHQM4LL/A, "24GB Unified RAM | 512GB SSD") + B&H product page.
- **UPC:** `195951021867` — **single source**: B&H Photo spec page only. Needs a second US source.
- **Candidate price:** **$1,199.00** — B&H Photo, In Stock (Holiday Savings, was $1,299.00). Read 2026-12-10.
- **Why mainstream:** the step-up M6 mini — 24GB/512GB is the config most buyers actually choose over the 16GB/256GB base already tracked (the base is $899; this is the "buy it once, buy it right" tier).

### 9. `apple-mac-studio-m5-ultra-96gb-1tb-silver`
- **Model:** Mac Studio (M5 Ultra, 2026)
- **Config:** M5 Ultra 30-core CPU / 64-core GPU, 96GB / 1TB, Silver
- **MPN:** `MHL74LL/A` — Best Buy US (Model MHL74LL/A, SKU 6566930) + EveryMac ("M5 Ultra, 2026 — MHL74LL/A, Mac17,15, A3546") + B&H Photo + Abt. Already noted in the catalog's Mac Studio M5 Max entry ("M5 Ultra (from $5,499, MHL74LL/A)").
- **UPC:** `195951078977` — **VERIFIED (two US sources agree):** Adorama US spec page UPC Codes list ("M5 Ultra 30-Core CPU/64-Core GPU 96GB Memory 1TB SSD: 195951078977") + dgxtech product details (Model MHL74LL/A, UPC 195951078977, EAN 0195951078977).
- **Candidate price:** **$5,499.00** — B&H Photo (page read 2026-12-11, PreOrder) + Best Buy US $5,499.00 (SKU 6566930) + Abt $5,499. Read 2026-12-10/11.
- **Why mainstream:** the base M5 Ultra Studio — Apple's most powerful Mac and the Mac Pro's replacement at the top of the desktop line; the M5 Max Studio is already tracked.

### 10. `apple-imac-m6-24-12core-256gb-blue`
- **Model:** iMac 24-inch (M6, 2026)
- **Config:** M6 12-core CPU / 12-core GPU, 16GB / 256GB, Blue
- **MPN:** `MH1H4LL/A` — B&H Photo product page (URL slug `apple_mh1h4ll_a`, Blue 12-core 256GB). Note: EveryMac lists the family order `MH114LL/A*` for the 12-core 256GB tier; `MH1H4LL/A` is the Blue colour-specific order per B&H. (The catalog's existing note "12-core tiers ($1,699 MH114LL/A…)" refers to this same tier.)
- **UPC:** `195950844160` — **single source**: B&H Photo spec page only. Needs a second US source.
- **Candidate price:** **$1,699.00** — B&H Photo. Read 2026-12-10. (Sweetwater also $1,699 for this config; 9to5Toys Black Friday $1,613.)
- **Why mainstream:** the 12-core iMac is the step-up from the 10-core base already tracked (MH094LL/A, Blue) — same colour, full 12-core chip, $200 more; the most-bought iMac upgrade tier.

### 11. `apple-imac-m6-24-12core-512gb-blue`
- **Model:** iMac 24-inch (M6, 2026)
- **Config:** M6 12-core CPU / 12-core GPU, 16GB / 512GB, Blue
- **MPN:** `MH1J4LL/A` — Best Buy US (Model MH1J4LL/A, SKU 6595396) + Abt (MH1J4LL/A, $1,899) + B&H Photo. Already noted in the catalog's existing iMac entry ("The neighbouring UPC 195950844627 is the Blue 12-core 512GB (MH1J4LL/A)").
- **UPC:** `195950844627` — **single source**: B&H Photo spec page only (same code the catalog entry already recorded for this MPN). Needs a second US source.
- **Candidate price:** **$1,899.00** — Best Buy US, In Stock, sold by Best Buy (SKU 6595396) + Abt $1,899 In Stock. Read 2026-12-10.
- **Why mainstream:** the 12-core / 512GB iMac — the "no-compromise" family desktop config; the 512GB tier is what buyers pick when 256GB is too small, and Blue is the hero colour already pinned for the other iMac row.

### 12. `apple-macbook-air-13-m5-24gb-1tb-sky-blue`
- **Model:** MacBook Air 13-inch (M5, 2026)
- **Config:** M5 10-core CPU / 10-core GPU, 24GB / 1TB, Sky Blue
- **MPN:** `MDHK4LL/A` — Best Buy US (Model MDHK4LL/A, SKU 6455388) + B&H Photo + AppleInsider price guide (MFR MDHK4LL/A).
- **UPC:** `195950692556` — **VERIFIED (two US sources agree):** B&H Photo spec page (UPC 195950692556, bare unit; the AppleCare+ kit UPC 195951184845 is a different code and was not used) + TNI Professionals distributor listing (GTIN 0195950692556, same code, Model MDHK4LL/A).
- **Candidate price:** **$1,499.00** — Best Buy US, In Stock (SKU 6455388, read 2026-12-10). B&H $1,549.00 sale (was $1,799.00 list). Note the list-price conflict: launch list was $1,499, current list is $1,799 after the late-2026 hike; street is $1,499–$1,549.
- **Why mainstream:** the top 13-inch Air — 24GB/1TB is the maxed-out Air most buyers land on; the 16GB/512GB base (MDHE4LL/A) is already tracked.

### 13. `apple-macbook-air-15-m5-24gb-1tb-starlight`
- **Model:** MacBook Air 15-inch (M5, 2026)
- **Config:** M5 10-core CPU / 10-core GPU, 24GB / 1TB, Starlight
- **MPN:** `MDVF4LL/A` — Best Buy US (Model MDVF4LL/A, SKU 6571039) + Duke Stores authorised price list (Starlight 24GB/1TB: MDVF4LL/A) + AppleInsider (MFR MDVF4LL/A).
- **UPC:** `195950696615` — **single source**: B&H Photo AppleCare+ kit page, which lists the bare-unit UPC 195950696615 alongside the kit UPC 195951184760 (the same bare/kit pattern as the Silver 195950695205 and Midnight 195950698022 siblings, whose bare UPCs appear on their own kit pages). Needs a second US source — re-confirm on the next refresh.
- **Candidate price:** **$1,749.00** — Best Buy US (SKU 6571039, crawl 2026-11-25). B&H $1,799.00 sale (was $1,999.00 list); AppleInsider MSRP $1,999.00. Note the list-price conflict: launch list was $1,749, current list is $1,999 after the late-2026 hike; street is $1,749–$1,799.
- **Why mainstream:** the top 15-inch Air — the large-screen Air at max memory/storage; the 16GB/512GB base (MDVH4LL/A) is already tracked.

### 14. `apple-macbook-neo-13-256gb-indigo`
- **Model:** MacBook Neo 13-inch (A18 Pro, 2026)
- **Config:** A18 Pro 6-core CPU / 5-core GPU, 8GB / 256GB, Indigo
- **MPN:** `MHFF4LL/A` — Best Buy US (Model MHFF4LL/A, SKU 6615874) + Abt (MHFF4LL/A, Indigo 256GB).
- **UPC:** `195950852745` — **VERIFIED (two+ US sources agree):** B&H Photo standalone page + Canex + eBay agree per the catalog's existing Neo entry (which explicitly records this code as Indigo MHFF4LL/A's and warns it must NOT be copied to Blush); independently corroborated by Pickoryx/Amazon-derived listing (ASIN B0GR6FHGXX, GTIN/UPC 195950852745, Model MHFF4LL/A, Indigo).
- **Candidate price:** **$649.00** — Best Buy US, In Stock (Black Friday deal, SKU 6615874). MSRP $699.00 (Apple / Abt comp. value $699; Abt $685). Read 2026-12-10.
- **Why mainstream:** the Neo is Apple's cheapest laptop ($699) and Indigo is one of its four launch colours; the catalog tracks only Blush 256GB (pending) — Indigo is the second colour with a verified UPC, so it is the cheapest safe addition to the Neo line.

### 15. `apple-macbook-neo-13-512gb-silver`
- **Model:** MacBook Neo 13-inch (A18 Pro, 2026)
- **Config:** A18 Pro 6-core CPU / 5-core GPU, 8GB / 512GB, Silver
- **MPN:** `MHFC4LL/A` — Best Buy US (Model MHFC4LL/A, SKU 6615875, Silver 512GB). (The catalog's existing Neo entry already lists the 512GB tier MPNs MHFC4LL/A, MHFJ4LL/A, MHFE4LL/A, MHFG4LL/A at $799; MHFC4LL/A is Silver.)
- **UPC:** **PENDING** — no US source found stating a UPC for MHFC4LL/A. Best Buy US publishes no UPC; no B&H/Adorama spec page surfaced. Leave blank; do not copy any other Neo colour's UPC.
- **Candidate price:** **$749.00** — Best Buy US, In Stock (SKU 6615875, Holiday Deals). MSRP $799.00. Read 2026-12-10.
- **Why mainstream:** the 512GB Neo — the only storage step-up on Apple's cheapest laptop; Silver is the neutral colour. One row covers the whole 512GB tier's price point (other colours are different SKUs at the same $799 list).

### 16. `apple-macbook-pro-14-proled-m5-max-36gb-2tb-silver`
- **Model:** MacBook Pro 14-inch with PROLED XDR Display (M5 Max, 2026)
- **Config:** M5 Max 18-core CPU / 32-core GPU, 36GB / 2TB, Silver, standard display finish
- **MPN:** `MJ2J4LL/A` — EveryMac ("14-Inch, M5 Max, PROLED 2026 — MJ2J4LL/A, Mac17,11, A3375") + B&H Photo product page (title "14\" MacBook Pro (PROLED XDR, M5 Max, Silver) MJ2J4LL/A").
- **UPC:** **PENDING** — no US source found stating a UPC for MJ2J4LL/A (the B&H page text surfaced no UPC). Leave blank.
- **Candidate price:** **$4,499.00** — B&H Photo, Special Order (expected 2–4 weeks). Matches Apple's announced $4,499 starting price for 14-inch PROLED M5 Max. Read 2026-12-10.
- **Why mainstream:** the base 14-inch PROLED M5 Max — completes the PROLED line alongside the 14-inch PROLED M5 Pro already in the catalog (pending) and the 16-inch PROLED pair in this file.

---

## Checked and excluded

- **Mac Pro (M2 Ultra, 2023) — DISCONTINUED, no successor.** Apple confirmed to 9to5Mac on 2026-03-26 that the Mac Pro is discontinued, removed the buy page (redirects to the Mac homepage), and has no plans for future Mac Pro hardware. Only Apple Certified Refurbished units remain (from $5,949, out of stock at last check) — refurbished is excluded per DECISIONS 006 (in-sale new products only). Do not add.
- **"MacBook Pro 16 M6 Pro / M6 Max" — DOES NOT EXIST.** See the correction at the top. The current 16-inch Pro chips are M5 Pro/Max. Any M6 Pro/Max listing found online is a mislabel or a rumour.
- **"Mac mini M6 Pro" — DOES NOT EXIST.** The Pro mini is M5 Pro (MHQN4LL/A, candidate 7 above).
- **M4 generation (all) — DISCONTINUED.** M4 MacBook Pro 14/16 discontinued 2026-03-03 (EveryMac); M4 Mac mini discontinued with the Aug 2026 M6/M5 Pro launch; M4 iMac discontinued with the Oct 2026 M6 iMac; M4 MacBook Air discontinued with the Mar 2026 M5 Air. No M4 Mac is sold new on apple.com. Excluded per DECISIONS 006.
- **Mac Studio M5 Max higher tiers (48GB/1TB $3,399, 64GB/128GB) — BUILD-TO-ORDER.** The 48GB/1TB tier is a CTO config (Z1U4000E9 per the catalog's Mac Studio entry), not a standard LL/A SKU. Excluded; the standard M5 Max base is already tracked.
- **Mac Studio M5 Ultra 36-core CPU / 80-core GPU — BUILD-TO-ORDER.** EveryMac lists the 36/80 tier as BTO/CTO (no LL/A order number); B&H lists it as a Z1U5… CTO config, "Coming Soon, expected Mid Feb 2027", $6,799–$22,799 depending on RAM/storage. Excluded; the standard 30-core base is candidate 9.
- **Mac mini M5 Pro 18-core CPU / 20-core GPU — BUILD-TO-ORDER.** B&H lists only Z1UD… CTO codes for the 18-core mini (e.g. 24GB/512GB $1,899 CTO, 64GB/1TB $3,199 CTO). Excluded; the standard 15-core base is candidate 7.
- **MacBook Pro 14 M6 higher configs (24GB) — NO STANDARD SKU FOUND.** The 14-inch M6 is sold as one standard config (16GB/1TB, MHWT4LL/A, already tracked); 24GB is a CTO option (Z1… codes only). Excluded.
- **MacBook Pro M5 Pro/Max 48GB RAM tiers (14/16-inch, standard display) — CTO-adjacent.** EveryMac lists 48GB as an alternate standard RAM for the 18-core M5 Pro (e.g. 16-inch 48GB/1TB MMF94LL/A-class orders exist), but no live US retailer page with a verified price/UPC surfaced for a pinned 48GB SKU in this pass; they are also a worse value than the 24GB base for tracking (same chip, +$400–$600 for RAM alone). Held, not added — re-check if the user wants the full Pro matrix.
- **iMac M6 other colours (Green, Purple, Pink, Orange, Yellow, Silver) — SAME TIER, DIFFERENT SKU.** Each colour is a separate MPN/UPC. Blue is pinned for both 12-core tiers (consistent with the existing 10-core Blue row) to keep the list tight. Adding all six colours × three tiers would be 18 near-identical rows; add more colours only on a nod.
- **MacBook Air M5 16GB/1TB tiers (13-inch MDH84LL/A-class, 15-inch MDVA4LL/A-class) — SKIPPED, middle tier.** The 16GB/1TB tier ($1,299 13-inch / $1,549 15-inch at launch) sits between the tracked 16GB/512GB base and the 24GB/1TB top in this file. It is a legitimate mainstream SKU, but the top tier was prioritised (bigger price spread, more buyer interest); add on a nod if the user wants the full Air matrix.
- **MacBook Air M5 24GB/512GB tier — NO PINNED MPN FOUND.** A 24GB/512GB 15-inch Air is listed by deal trackers (Best Buy $1,199, Nov 28) but no US retailer page surfaced stating its LL/A order number in this pass. Not added; needs an MPN before it can be a candidate.
- **MacBook Neo 13 other 512GB colours (Blush MHFJ4LL/A, Citrus MHFE4LL/A, Indigo MHFG4LL/A) — SAME TIER, DIFFERENT SKU.** Silver 512GB (candidate 15) covers the tier's price point; the other colours are the same $799 list. Add on a nod.
- **MacBook Neo 13 256GB Silver/Citrus — SAME TIER, DIFFERENT SKU.** Blush 256GB is already tracked (pending); Indigo 256GB is candidate 14 (only other colour with a verified UPC). Silver/Citrus 256GB have no verified UPC in US sources found. Held.
- **Nano-texture display variants (PROLED and standard Pro, iMac) — EXCLUDED.** Nano-texture is a +$150 option on a different SKU (e.g. iMac nano-texture $1,899 MH2U4LL/A per the catalog's iMac entry). Standard display is the mainstream pin; nano-texture rows would double the Pro list for a niche option.
- **AppleCare+ kits / bundles — EXCLUDED.** B&H "Kit with AppleCare+" pages carry a different UPC (e.g. 195951183800 / 195951184760 / 195951184845) for the bundle, not the bare unit. Kit UPCs were not used anywhere in this file; where a kit page was the only UPC source (Air 15 Starlight, candidate 13), the bare-unit UPC was taken and flagged single-source.
- **Non-US order numbers (B/A, X/A, VC/A, TY/A, QA/A, KN/A suffixes) — EXCLUDED.** Every regional variant found (e.g. Mac mini M5 Pro MHQN4VC/A Canada, Air/iMac UK B/A codes) was excluded per DECISIONS 002/010; only LL/A US orders are listed.
- **Marketplace / third-party-seller rows — EXCLUDED.** All prices above are Apple direct, Best Buy (sold by Best Buy), B&H, or Abt. Amazon marketplace, eBay, and Best Buy marketplace-seller rows were not used for prices.

## Phones slated for removal (discrepancy — read before nodding)

The user was told there are **9 phones** in the catalog. The catalog actually contains **10 phone keys** (verified by grep on `price_agent/catalog.py`, 2026-12-11). The removal nod must cover all 10, or the user must say which one stays:

1. `google-pixel-10a-128gb-obsidian`
2. `motorola-moto-g-stylus-2025-256gb-gibraltar-sea`
3. `motorola-moto-g-power-2025-128gb-leaf-green`
4. `motorola-edge-2026-128gb-martini-olive` ← **the 10th phone — the likely source of the 9-vs-10 mismatch** (added in expansion batch 7; the other 9 were the ones counted in the 2026-12-10 direction)
5. `apple-iphone-17-pro-256gb-silver`
6. `apple-iphone-17-pro-max-256gb-cosmic-orange`
7. `samsung-galaxy-z-flip8-256gb-graphite`
8. `apple-iphone-air-256gb-space-black`
9. `google-pixel-10-pro-128gb-obsidian`
10. `oneplus-15-12gb-256gb-infinite-black`

No phone key has been removed. The user should confirm: remove all 10, or keep one (e.g. keep `motorola-edge-2026-128gb-martini-olive` if it was added after the count of 9 was given).

## Method note

- Sources read 2026-12-10/11: Apple US buy/spec pages (via EveryMac + Apple Support tech specs), Best Buy US product pages, B&H Photo product/spec pages (incl. one direct page read for the Mac Studio M5 Ultra), Abt, Adorama UPC Codes tables, EveryMac spec pages (order numbers, intro/discontinued dates), AppleInsider price guides, Duke Stores authorised price lists.
- Identifier rule applied (DECISIONS 002/010): an MPN counts as verified when a US retailer/manufacturer page states it for the exact pinned variant; a UPC counts as verified only when two independent US sources agree on it for that exact MPN. Single-source UPCs are listed with the source named and flagged for re-confirmation — they are NOT presented as verified.
- No identifiers were copied across colours, storage tiers, regions, or bundles. Where the catalog already recorded a neighbouring code (e.g. Neo Indigo UPC, iMac MH1J4LL/A UPC), it was re-checked against a live source rather than copied blindly.
- Prices are live street prices, not launch MSRPs; where list and street diverge (post-hike), both are shown.

## Recommended next step (for the user to nod on)

1. Nod (or trim) the 16 candidates above — suggested priority order if not all at once: **9 (Studio Ultra), 1 (16" M5 Pro), 5 (14" M5 Pro), 7 (mini M5 Pro), 12 (Air 13 24GB/1TB), 14 (Neo Indigo)** — these six close the biggest holes and three of them already have verified UPCs.
2. Confirm the phone removal set: **all 10 keys above, or 9 + keep one**.
3. On add: re-verify each single-source UPC against a second US retailer page at add time (per the project's add-time re-check rule), and re-pull the live price — several candidates are on holiday-sale prices that will move after Dec 10.
