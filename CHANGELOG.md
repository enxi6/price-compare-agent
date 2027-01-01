# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
While the major version is 0, the API and snapshot formats may change in minor
releases; breaking changes are called out in the release notes.

## [Unreleased]

### Added

- Mac expansion, 16 models (2026-12-11, user-approved): MacBook
  Pro 16/14 M5 Pro + M5 Max (Liquid Retina XDR), PROLED 16-inch
  pair + 14-inch M5 Max, Mac mini M5 Pro + M6 24GB/512GB, Mac
  Studio M5 Ultra, iMac 24 M6 12-core 256GB/512GB Blue, MacBook
  Air 13/15 24GB/1TB top tiers, MacBook Neo Indigo 256GB + Silver
  512GB. All 16 re-verified on live US merchant pages at add time
  and every UPC dual-US-source verified (second sources found at
  add time for the 11 single-source and 2 pending candidates; Neo
  512GB UPC 195950851335 and PROLED 14 M5 Max UPC 195951196275
  were pending in the candidate list). Four holiday prices had
  ended by add time (Air 13 Best Buy $1,499 → $1,699, lowest live
  B&H $1,549; Air 15 → $1,999; Neo Indigo $649 → $699; Neo Silver
  $749 → $799) — catalog notes record the live prices. Catalog
  600 → 606, verified 256 → 270, pending 344 → 336. New Macs
  enter the verified ranking as identified quotes are collected.
- Price history page (DECISIONS 069, built 2026-12-02): daily
  lowest verified price per model since 2026-11-07 (25 days,
  194 models, 3,656 points), as `site/history.html` plus one
  `site/history/<model>.html` page per ranked model with an SVG
  chart and a per-day table. Verified rows only; missing days are
  gaps, never zero. The Black Friday / Cyber Monday window
  (2026-11-24–2026-12-01) is shaded, and a dip is labelled a
  sale only when it later returns to its pre-window low.
- Samsung M70F 43" B&H Photo $399.99 hand row (2026-11-30,
  user-approved; cuts lowest verified $499.99 → $399.99).
  Matched offers 214 → 215; ranking stays 194. Soundcore
  Liberty 4 NC $69.99 was approved in the same nod but HELD:
  its promo ended before add time (page now $99.99, "Sale
  Sold out"), so no row was written.
- Three Cyber Monday hand rows (2026-11-30, user-approved):
  Sony ULT FIELD 3 direct $129.99 (was $209.99), Sony ULT
  FIELD 5 direct $189.99 (was $349.99; patrol said $179.99,
  live price $10 higher at add time), Sony WH-CH720N Focus
  Camera $99.99 (was $178.00). Matched offers 211 → 214;
  ranking stays 194 (all three models already ranked).

### Removed

- All 10 phones (2026-12-11, user-approved): iPhone 17 Pro / 17
  Pro Max / Air, Pixel 10 Pro / 10a, Moto G Power / G Stylus 2025,
  Motorola Edge 2026, OnePlus 15, Galaxy Z Flip8. US buyers mostly
  buy phones on carrier contract, so tracking interest is low.
  Verified ranking 193 → 191, matched offers 214 → 212 (only the
  Pro Max and Z Flip8 had verified quotes); price history drops
  the retired phone rows with the catalog (194 → 192 history
  models, 5,395 → 5,357 points).

### Fixed

- MX Anywhere 3S Graphite identifier correction (DECISIONS 095,
  2026-12-04, user-approved): the pinned MPN 910-006928 + UPC
  097855184030 were the Black variant, not Graphite. MPN corrected
  to 910-006925 (Logitech's own specs page + mizex + Amazon
  B0BPY4ZQXG); the wrong UPC was removed — it belongs to Black
  (Micro Center + Ridibi) — and no UPC for 910-006925 could be
  found (Logitech page shows none, B&H has no such listing), so
  the model is retracted to pending until a UPC source appears.
  Verified 257 → 256; ranking 194 → 193 and matched 215 → 214
  (the B&H $89.99 row that had matched under the wrong UPC
  dropped out — the false match being removed, not a regression).
- Daily refresh 2027-01-01: 59 price moves after verification
  rebuild (pre-verification 88 moves, 68 over $5), 413 new
  quotes, 392 disappeared; snapshot 2,331 offers, 499 models
  with quotes (prev 2,313 / 496). Meta sweep 606/606 OK in four
  parallel shards, 0 failed, 12,113 raw listings. Identified
  stream: 53 models, 55 offers, 30 skipped (26 HTTP 429
  rate-limits, logged not worked around; missing models fall
  back to their previous identified quotes in the merge),
  5 moves, all Keychron sale-end rises (K2 Max Banana $86.24
  -> $114.99, K2 HE Special $111.99 -> $139.99, Q1 Max Carbon
  $203.99 -> $229.99, K8 Ultra 8K $107.99 -> $119.99, B40
  $42.49 -> $49.99); verified ranking unchanged (191 models,
  212 matched). Page verification of 68 rows over $5 in four
  batches: 22 confirmed, 33 falsified (+33 KNOWN_BAD), 13
  unverified (kept in snapshot, not confirmed). Confirmed
  incl. LG OLED C6 65 B&H $1,599.99 (holiday price ended),
  Legion 5a B&H $1,799.99, Sony ULT Tower 10 Best Buy
  $1,199.99, ZenWiFi BT10 2-pack B&H $799.99, Forerunner 970
  Fleet Feet $749.99, DJI Osmo Pocket 3 $439, Kindle 16GB
  Best Buy $119.99, Echo Time Target $199.99, Surface Dock
  Target $198.99. Falsified: marketplace sellers behind
  Walmart/Best Buy, wrong variant/config/color (Keychron
  switch/color variants x6, Bose QC Ultra 2 Midnight Violet,
  tactix 8 51mm Solar, Switch OLED White, Tab S11 256GB),
  non-US (HiCart Lebanon, Solaris Japan), stale/list feed
  prices. Small-brands patrol: 28/34 verified, 13 confirmed
  sale-end rises (Shokz line, Insta360 X5 $549.99 / X6
  $699.99, LG C6 Best Buy $1,599.99, GoPro LIT Hero $269.99,
  Sonos Era 100 $219, Skullcandy Crusher Evo $209.99 / ANC 2
  $239.99, Nothing Headphone (1) Pro $399, WHOOP Peak
  $239/yr), candidates list-only, none added. Price history
  extended to 56 days / 9,559 points. Tests 66 passed.
- Daily refresh 2026-12-31: 38 price moves after verification
  rebuild (pre-verification 51 moves, 41 over $5), 304 new
  quotes, 311 disappeared; snapshot 2,313 offers, 496 models
  with quotes (prev 2,318 / 495). Meta sweep 606/606 OK in four
  parallel shards, 0 failed, 12,113 raw listings. Identified
  stream: 62 models, 67 offers, 18 skipped (11 extra skips were
  HTTP 429 rate-limits, logged not worked around; missing models
  fall back to their previous identified quotes in the merge),
  4 moves (HyperX Alloy Rise 75 $99.99 -> $169.99, QuadCast 2 S
  $199.99 -> $159.99, Bose SoundLink Flex 2 $119 -> $159,
  SoundLink Max $299 -> $275); verified ranking unchanged
  (191 models, 212 matched). Page verification of 41 rows over
  $5 in three batches: 19 confirmed, 16 falsified
  (+16 KNOWN_BAD), 6 unverified (kept in snapshot, not
  confirmed). Confirmed incl. ThinkPad T16 Gen 4 B&H $1,899,
  Mac Studio M5 Max Costco $2,249.99 (out of stock), ROG Strix
  OLED XG27ACDMS ASUS $649, Garmin Edge 540/840 Abt $349.99 /
  $449.99, Bose Soundbar 600 $369 at Beach Camera/BuyDig,
  Surface Thunderbolt 4 Dock Microsoft $234.99 / Antonline
  $195. Falsified: marketplace sellers behind Walmart/Best Buy/
  Bloomingdale's, wrong model (MSI MAG 321UPD IPS for 321UP
  QD-OLED, Pulsefire mouse for Cloud Alpha headset), a bundle,
  Crowns-only redemption pricing, stale feed prices. Logitech
  patrol: 39/42 verified at logitech.com US, holiday direct
  sale ended (MX Anywhere 3S $69.99 -> $89.99 sold out, MX
  Vertical $99.99 -> $119.99, G305 $29.99 -> $59.99, PRO X TKL
  -> $219.99, Astro A50 X $299.99 -> $349.99; MX Master 4
  Graphite $119.99 in stock unchanged), candidates list-only,
  none added. Price history extended to 55 days / 9,368
  points. Tests 66 passed.
- Daily refresh 2026-12-30: 65 price moves after verification
  rebuild (pre-verification 77 moves, 60 over $5), 396 new
  quotes, 363 disappeared; snapshot 2,318 offers, 495 models
  with quotes (prev 2,277 / 502). Meta sweep 606/606 OK in four
  parallel shards, 0 failed. Identified stream: 68 models, 78
  offers, 7 skipped (same set), 0 moves; verified ranking
  unchanged (191 models, 212 matched). Page verification of 60
  rows over $5 in three batches: 25 confirmed, 14 falsified
  (+14 KNOWN_BAD), 21 unverified (kept in snapshot, not
  confirmed). Confirmed incl. Garmin sale-end rises (Edge 1050
  $699.99, Edge 850 $599.99, Enduro 3 $799.99-$899.99, Venu X1
  $699.99), Lenovo Legion 5a $2,066.99, DJI Neo 2 B&H $259.00,
  Sony INZONE H9 $199.00. Falsified: marketplace sellers behind
  Walmart/Best Buy, wrong variants (Mac mini M6 B&H $799 is
  16GB/256GB), a bundle, non-US listings. Nintendo patrol:
  16/18 verified, 0 price changes vs 2026-12-25, no delistings,
  candidates list-only, none added. Price history extended to
  54 days / 9,177 points. Tests 66 passed.
- Daily refresh 2026-12-29: 81 price moves after verification
  rebuild (pre-verification 129 moves, 115 over $5), 487 new
  quotes, 525 disappeared; snapshot 2,277 offers, 502 models
  with quotes (prev 2,336 / 496). Meta sweep 606/606 OK in four
  parallel shards, 0 failed, 12,114 raw listings. Identified
  stream: 68 models, 78 offers, 7 skipped (same set), 11 moves,
  mostly Garmin sale-end +$100 (Edge 1050 Contender/Focus
  $599.99 -> $699.99, Edge 850 Contender $499.99 -> $599.99,
  Forerunner 570 42mm Raspberry $449.99 -> $549.99, Instinct 3
  AMOLED $249.99 -> $349.99, Venu 4 $449.99 -> $549.99) plus
  Bose Beach Camera rises (QC Ultra 2 $349 -> $369, Ultra Open
  $269 -> $289, SoundLink Plus $239 -> $249) and WF-1000XM6
  Moon Audio $329.99 -> $328.00; verified ranking unchanged
  (191 models, 212 matched). Page verification of 115 rows over
  $5 in six batches: 45 confirmed, 52 falsified, 18 unverified
  (kept in snapshot, not confirmed). Confirmed incl. Garmin
  sale-end rises (Edge 850 $599.99 x3, Edge 1050 $699.99,
  tactix 8 $1,299.99), Samsung HW-Q990H Lowe's $1,999.99,
  Odyssey G9 NFM $999.99, Mac mini M6 24GB/512GB NFM $1,198.00,
  Osmo Pocket 3 B&H $439.00. Falsified (+51 KNOWN_BAD; GoPro
  HERO13 B&H $499.99 falsified on UPC conflict but kept
  unverified pending identifier review): marketplace sellers
  behind Walmart / Best Buy / Macy's (AnkerDirect, SPOGLINK,
  FrontRow Tech, 6AVE, Focus Camera, Beach Camera, Ozeal,
  World Wide Stereo, Adorama), wrong variants (Descent G2
  Paloma, Mk3i 51mm for Mk3 43mm, Forerunner 570 size/color
  swaps, Venu 3S for Venu 3, Studio Display tilt+height,
  ZenWiFi BT10 1-pack for 2-pack, Tab S10 FE+ SM-X620 for FE,
  Xbox Series X Digital White), bundles (Soundcore Boom 2 2x,
  Space 2 Pro, ULT Field 7 pair). Sony patrol: 16/55 verified
  fresh, 0 confirmed changes vs 2026-12-24 (Pulse Elite/Explore
  $149, Access Controller $89 unchanged; Sony Direct still
  showing sale prices on Dec 25-26 crawls, unlike retailers);
  list-only candidates rechecked (WH-CH730N $98, COLLEXION
  Platinum $498, DualSense LE variants), none added. Next
  patrol: Nintendo. MX Master 4 hunt stays paused. Price
  history 53 days / 8,986 points; tests 66 passed.
- Daily refresh 2026-12-28: 120 price moves after verification
  rebuild (pre-verification 174 moves, 158 over $5 — holiday
  sale-end wave), 444 new quotes, 383 disappeared; snapshot
  2,336 offers, 496 models with quotes (prev 2,277 / 501). Meta
  sweep 606/606 OK in four parallel shards, 0 failed, 12,099 raw
  listings. Identified stream: 68 models, 78 offers, 7 skipped
  (same set), 12 moves (WF-1000XM6 Datavision $248 -> $328 /
  Moon Audio $329.99, LinkBuds Clip Datavision $165 -> $228,
  Buds4 Pro White $189.99 -> $249.99, INZONE H5 $118/$140 ->
  $178, Buds4 $129.99 -> $179.99, WH-1000XM5 Focus $348 ->
  $398, SoundLink Plus $199 -> $239, LinkBuds Fit $198 ->
  $228, WH-1000XM6 Audio46 $349.99 -> $379.99, SoundLink Max
  $289 -> $299); verified ranking unchanged (191 models, 212
  matched). Page verification of 158 rows over $5 in six
  batches: 41 confirmed, 66 falsified, 51 unverified (many
  tool-side 429 / Sony 403; kept in snapshot, not confirmed).
  Confirmed incl. ULT Tower Max Abt $1,198.00, tactix 8 Tridot
  $1,299.99, SoundLink Max Target $399.99, Osmo Pocket 3 DJI
  $439.00, INZONE H9 II / KBD-H75 / LinkBuds / WF-1000XM6
  sale-end rises at Sony-ecosystem merchants, MDR-MV1 B&H
  $418.00 / Audio46 $419.99 (OOS), MDR-M1 B&H $268.00,
  AirPods Max 2 NFM $444.51 (OOS), Echo Show 8 / Quest 3S /
  Series X|S marketplace rows falsified. Falsified (+61
  KNOWN_BAD; 5 stale-crawl falsified kept unverified, not
  blocklisted): marketplace sellers behind Walmart / Best Buy /
  Macy's / Target (Datavision, Ozeal, AnkerDirect, Focus
  Camera, DataVision, WackyJacky, Spice Mobile + international
  Tab S10 Lite, ATHQ, Great Office Deals), wrong variants
  (Pixel Buds 2a Iris x2, AirPods Max 2 Orange, Descent G2
  Paloma, Lily 2 Classic leather, Era 100 SL White, SRS-XB100
  Orange, XTREME 4 Blue, Instinct 3 Solar, AW2725DM for
  AW2725D, Lenovo/IdeaPad wrong MPNs, M650 L for M650),
  comp/list-price feed rows (ULT Field 5/1 RC Willey,
  SoundLink Flex Abt, MDR-7506 Abt, Space One Pro Abt),
  bundle/pre-owned/affiliate rows (Quest 3S EDU bundle,
  PS5 two-controller, Sleep A30 bundle, Tune Buds 2
  pre-owned, 140W adapter Amazon-affiliate). Post-rebuild
  surfaced rows unverified: Legion 5a Lenovo $2,489.99,
  Space 2 Pro Walmart $314.97, IdeaPad Best Buy $1,129.63.
  Apple patrol: 47/57 verified at 2026-12-23 price, 0 changes,
  same 3 delisted, 7 high-end configs unverified; MPN flags
  unchanged (Magic Keyboard Touch ID MJLY4LL/A $149 live vs
  pinned MXCK3LL/A; HomePod MDEW4LL/A $349 vs pinned
  MQJ73LL/A); list-only candidates rechecked (HomeView $299,
  AirPods 5 Wireless $149, Vision Pro $3,699, Magic Keyboard
  iPad Pro 11 $299), none added. Next patrol: Sony. MX Master
  4 hunt stays paused. Price history 52 days / 8,795 points;
  tests 66 passed.
- Daily refresh 2026-12-27: 37 price moves after verification
  rebuild (pre-verification 56 moves, 49 over $5), 375 new quotes,
  467 disappeared; snapshot 2,277 offers, 501 models with quotes
  (prev 2,361 / 504). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,097 raw listings. Identified stream: 68
  models, 78 offers, 7 skipped (same set), 1 move (WF-1000XM6
  Black ListenUp $248.00 -> $328.00, page-confirmed); verified
  ranking unchanged (191 models, 212 matched). Page-confirmed
  (20 of 49 rows over $5), mostly post-holiday sale ends:
  Monitor III ANC Cream Marshall $379.99, SoundLink Max Staples
  $399.00, PartyBox 130 JBL $449.95, Kraken V4 Pro BrandsMart
  $299.77, MDR-MV1 ListenUp $418.00, WF-1000XM6 ListenUp
  $328.00, Echo Show 8 Best Buy $99.99, Osmo Pocket 3
  Uniquephoto $439.00, WH-CH520 Target $69.99, K380 Tecisoft
  $92.59, G515 TKL Target $129.99, Fire TV Stick 4K Max $49.99
  at Home Depot / NFM, Crusher Evo Staples $209.99, Quest 3
  Macstarcamera $649.99 (OOS), WH-1000XM4C Target $199.99,
  Magic Mouse Target $79.99, K2 Max Keychron $93.74, SN30 Pro
  Best Buy $44.99, Watch7 Tecisoft $455.16. Falsified (+21
  KNOWN_BAD; 8 unverified): marketplace sellers behind Walmart /
  Best Buy / Macy's rows (Crusher ANC 2, Technics AZ100 x2,
  Series X, OMEN 27qs, Astro A50 X, Series S, ZenWiFi BT10
  1-pack, Buds3 FE LatAm open-box, G502 X Plus via Adorama),
  wrong variants (Mac mini 16GB/256GB at B&H, Kindle Graphite at
  NFM, Mac mini 1TB at Expercom, OpenDots 2 Grey, OpenDots Air
  Purple, OpenRun Black), bundle/stale rows (Mini 5 Pro hard-case
  bundle at Adorama, MacBook Pro NFM page $4,298, Studio Display
  NFM page $1,529.00, Series S Macy's page $844.99, PRO X TKL
  Staples page $220.00). Post-rebuild surfaced rows unverified:
  Series X Walmart $1,230.00, Series S Walmart $749.00.
  Small-brands patrol: 13/34 price-verified (upstream 429 cut
  coverage; blocked opens not retried), 7 confirmed sale-end
  rises (Beats Studio Buds+ $169.99, Solo 4 $199.99, HERO13
  $499.99, OpenDots 2 $199.95, Monitor III ANC Best Buy
  $279.99, Technics AZ100 $299.99, LG C6 65 Best Buy anchor
  $1,399.99); MPN flags: Hisense QD7 55" exact MPN not found at
  Best Buy, Sennheiser MTW4 refurb-only page, Insta360 GO 3S
  colorway naming; list-only candidates noted, none added.
  Price history 51 days / 8,604 points; tests 66 passed.
- Daily refresh 2026-12-26: 46 price moves after verification
  rebuild (pre-verification 63 moves, 46 over $5), 443 new quotes,
  416 disappeared; snapshot 2,361 offers, 504 models with quotes
  (prev 2,340 / 514). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,101 raw listings. Identified stream: 68
  models, 78 offers, 7 skipped (same set), 0 moves; verified
  ranking unchanged (191 models, 212 matched). Page-confirmed
  (11 of 46 rows over $5): C6 65 Worldwidestereo $1,599.99,
  G515 TKL Tactile Lenovo $159.99, G502 X Plus Lenovo $159.99,
  G502 X Lightspeed Lenovo $140.35, OpenDots Air Black RC Willey
  $129.99 / Shokz $129.95 / Noboundariessport $129.95, MX Keys
  Mini Lenovo $99.99, U2725QE Tecisoft $873.89, HW-QS700F
  Tecisoft $473.74, Elite Series 2 Core White P.C. Richard
  $149.99 (OOS). Falsified (+23 KNOWN_BAD; 12 unverified):
  marketplace sellers behind Walmart / Best Buy / Target /
  Bloomingdale's rows (WH-1000XM5, MX Keys S, C6 65, Tab S10
  Lite, Series X, QuadCast 2, Haste 2, Cloud Alpha, Switch OLED
  Neon, G335, G305, Brio 500, Tour One M3, Watch7, PartyBox
  130), wrong variants (Mac Studio 64GB/2TB at B&H, Descent Mk3i,
  AW2725QF, Oakley HSTN lenses, OpenDots 2 Grey, K380 Rose),
  bundle/stale rows (ULT Field 7 pair at BuyDig, RT-BE92U ASUS
  page $289.99). Logitech patrol: 38/42 checked on logitech.com
  US, broad holiday-sale direct prices below catalog notes
  (MX Vertical $99.99, Brio 500 $99.99, G502 HERO $39.99, PRO X
  TKL $124.99+); flags: G502 X wired White OOS, G435 / K380 /
  Zone Vibe 125 absent from US direct, G502 X Plus PDP now leads
  with HERO 44K refresh, PRO X3 White MPN conflict (981-001739
  vs Abt 981-001746), G915 X TKL internal MPN conflict
  (920-012715 vs 920-012726); list-only candidates noted, none
  added. Price history 50 days / 8,413 points; tests 66 passed.
- Daily refresh 2026-12-25: 48 price moves after verification
  rebuild (pre-verification 74 moves, 62 over $5), 429 new quotes,
  449 disappeared; snapshot 2,340 offers, 514 models with quotes
  (prev 2,362 / 511). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,102 raw listings. Identified stream: 68
  models, 78 offers, 7 skipped (same set), 1 move (Buds4 Pro
  White Datavision $199.99 -> $189.99); verified ranking unchanged
  (191 models, 212 matched). Page-confirmed (19 of 62 rows over
  $5): Mac mini M6 24/512 NFM $1,299, C6 65 Abcwarehouse $1,399.99,
  Kindle Colorsoft Best Buy $169.99, FRAME 4000D RS Corsair
  $79.99, RT-BE58U B&H $149.99, Titan II Corsair $154.99 / Best Buy
  $179.99, G502 Hero Dell $69.99 (OOS), Brio 500 B&H $129.99 /
  Logitech $99.99, Series X Macstarcamera $1,199.99, Bar 1000 MK2
  Walmart $899.95, Surface TB4 Dock Microsoft $299.99, AirPods 4
  ANC Pzdeals $169, Magic Mouse Best Buy $79.99, Haste 2 Pro
  Nextrend08 $349.98 (sold out), MacBook Pro 14 PROLED Best Buy
  $2,899, ULT Tower 10 Best Buy $799, Quest 3S Golf+ VR $349.99
  (sold out). Falsified (+30 KNOWN_BAD; 13 unverified):
  marketplace sellers behind Walmart / Best Buy / Target rows
  (Series X/S, WH-CH520, Tab S10 Lite, Crusher ANC 2, Quest 3S,
  TUF VG27AQ3A, Buds3, G502 Hero, GoPro Hero13, Cloud Alpha),
  wrong variants (Mac mini 256GB, Zephyrus RTX 5070, Kindle Scribe
  no-light, N64 Grape used, Lily 2 Active, Q3 Max Banana, MX
  Master 4 Adobe Edition, Harpe II Ace Red, Q1 Knob variant, TB4
  Dock T8I-00007), stale/bundle rows (Music Frame Abt, Studio
  Display B&H, Oakley Macy's, Series S Macy's, Anker bundle,
  Q800F open-box, C6 Abt, Crusher BJ's Black, Solaris JP import).
  Nintendo patrol: 16/18 verified, no price changes; Switch Lite
  Turquoise + Pro Controller JSON-LD OutOfStock -> InStock
  (unconfirmed flip); no MPN flags; list-only candidates noted,
  none added. Price history 49 days / 8,222 points; tests 66
  passed.
- Daily refresh 2026-12-24: 39 price moves after verification
  rebuild (pre-verification 59 moves, 45 over $5), 511 new quotes,
  493 disappeared; snapshot 2,362 offers, 511 models with quotes
  (prev 2,338 / 509). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,100 raw listings. Identified stream: 68
  models, 78 offers, 7 skipped (same set), zero moves; verified
  ranking unchanged (191 models, 212 matched). Page-confirmed (14
  of 45 rows over $5): ULT Tower 9 NFM $899.99, PartyBox Club 120
  Downeycamera $399.95, Lily 2 Summitracing $199.99, INZONE Mouse
  A Target $98, WH-CH520 P.C. Richard $38 (OOS) + Target $69.99,
  ROG Pelta ASUS $79.99, AW2725QF Staples $279.99, K2 HE Special
  Byok $129.99 (sold out), K2 Max Keychron $93.74, TUF VG27AQ3A
  Walmart $183, AirPods 4 ANC Pzdeals $148.99, Xbox Wireless
  Headset Microsoft $107.99, Studio Buds+ Ivory Staples $184.89.
  Falsified (+24 KNOWN_BAD; 7 unverified): marketplace sellers
  behind Walmart / Macy's / Best Buy rows (Victus 15, ZenWiFi
  BT10, S90H, Series X/S, Bar 1000 MK2 / Bar 500MK2, C6 65, Tab
  S10 Lite, MX Master 4, PS5 bundle, INZONE H3, Venu X1), wrong
  variants (Mac Studio 4TB, Mac mini 24GB/1TB, Area-51 config,
  Strix G16 2023, AeroFit 2 AI edition, QuadCast 2 S, Haste 2
  White, Oakley Amethyst), stale rows (Aurora Dell, Lily 2
  Roadrunnersports). Sony patrol: 20/55 verified, Pulse Elite
  $109 -> $149, Pulse Explore $119 -> $149, Access Controller
  $59 -> $89, WH-CH720N $78 OOS; no MPN flags; list-only
  candidates noted (WH-CH730N $98, COLLEXION, INZONE M10S II),
  none added. Price history 48 days / 8,031 points; tests 66
  passed.
- Daily refresh 2026-12-23: 53 price moves after verification
  rebuild (pre-verification 81 moves, 59 over $5), 489 new quotes,
  512 disappeared; snapshot 2,338 offers, 509 models with quotes
  (prev 2,372 / 513). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,106 raw listings. Identified stream: 68
  models, 78 offers, 7 skipped (BrandsMart Switch 2 + WH-1000XM5
  endpoints back; Garmin Edge 1050 @ 6ave now 404), 1 move
  (Mac mini M6 Expercom $854 -> $859); verified ranking unchanged
  (191 models, 212 matched). Page-confirmed (23 of 59 rows over
  $5): ULT Field 7 Beach Camera $348, Forerunner 965
  Ascentoutdoors $449.99, QuadCast 2 HyperX $119.99, Yeti GX QVC
  $89.99, AirPods Pro 3 Walmart $149, Fitbit Charge 6 Best Buy
  $99.95, Lily 2 $199.99 x2, INZONE Mouse A Focus Camera $98,
  Scope II 96 Black Aeonfly $357.26, Frame 4000D RS Corsair
  $124.99, HS80 MAX Corsair $119.99, Xbox Wireless Headset
  GameStop $119.99, Ray-Ban Meta Gen 2 Meta $306.75, Xtreme 4
  Macy's $289.95, Sport Open Earbuds Bose $149, K70 Core TKL
  Corsair $89.99, Pulsefire Haste 2 HyperX $59.99, SoloCast 2
  Best Buy $44.99, K2 HE Special Byok $139.99 (sold out), G502
  Hero Dell $69.99, K2 Max Keychron $86.24, RT-BE92U
  Westenditstore $316.74. Falsified (+32 KNOWN_BAD; 4
  unverified): marketplace sellers behind Walmart / Best Buy /
  Macy's rows (WF-1000XM5, Quest 3s, HP 960, Astro A50 X,
  Fenix 8, Bar 500, Strix G16, Pixel Buds 2a, Switch Lite,
  Kindle Colorsoft), wrong variants (OmniBook 3 HP, HT-A5000
  Dell = rear speakers, ULT Tower 9 NFM = 9AC bundle, ThinkPad
  E16 B&H config, tactix 8 51mm, Venu 4 colorway, INZONE Buds
  purple, Crusher ANC 2 colorway, Cloud Stinger 2 Xbox white,
  Scope II 96 White rows, Pulsefire Haste 2 Wireless white
  wired, GO 4 red, Cloud III B&H non-red), stale/was-price rows
  (Descent Mk3 Scheels, XG27ACDMS ASUS, Forerunner 570 Dick's,
  Azoth X ASUS, Series S/X Macy's, TV Streamer Walmart, Aurora
  Dell). Apple patrol: 47/57 pinned prices verified unchanged,
  3 delisted as before, 7 unverified, no price/stock changes;
  MPN flags unchanged (Magic Keyboard Touch ID, HomePod);
  list-only candidates noted (HomeView $299, AirPods 5 wireless
  charging $149, Vision Pro $3,699, Magic Keyboard iPad Pro 11
  $299), none added. Price history 47 days / 7,840 points; tests
  66 passed.
- Daily refresh 2026-12-22: 35 price moves after verification
  rebuild (pre-verification 56 moves, 46 over $5), 428 new quotes,
  379 disappeared; snapshot 2,372 offers, 513 models with quotes
  (prev 2,330 / 508). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,114 raw listings. Identified stream: 67
  models, 77 offers, 8 skipped (same set), 0 moves; verified
  ranking unchanged (191 models, 212 matched). Page-confirmed
  (12 of 46 rows over $5): Mac Studio M5 Max Costco $2,449.99
  (JSON-LD OutOfStock), ULT Tower 5 NFM $449.99, Charge 6
  T-Mobile $199.99, HS80 MAX Corsair $149.99, Ray-Ban Meta Gen 2
  Meta $284.25 (OutOfStock), BlackShark V3 Electronic Express
  $129.99, MX Vertical B&H $89.99, Forerunner 570 Dick's
  $549.99, Oakley Meta HSTN Best Buy $299, Fire TV Stick 4K Max
  NFM $84.99, PRO X 2 Chatwindirect $238.99, G502 X P.C. Richard
  $39.99 (OutOfStock). Falsified (+26 KNOWN_BAD; 8 unverified):
  marketplace sellers behind Walmart / Best Buy / Macy's rows
  (Series X/S, ULT Wear, Crusher ANC 2, Tour Pro 3, TUF M3 Gen
  II, K950), wrong variants (Mac Studio M5 Max B&H row = 48GB/1TB
  config, Mac Studio Ultra row = M5 Max page, Mac mini M6
  24GB/512GB B&H row = 32GB/1TB, OmniBook 3 HP row = different
  model, ULT Tower 9 NFM row = 9AC variant, Sleep A30 Eufy = no
  Black colorway, MagGo Eufy = bundle, ZenWiFi BT10 B&H row =
  1-pack, Cloud Alpha HyperX row = wired model, Boom 2 Anker row
  = non-Phantom-Black variant, Scope II 96 White ASUS row =
  Black RX model, 35W adapter Adorama wrong MPN), PS5 / PS5 Pro
  Macy's bundles, Keris II Ace ASUS regular-price row, MacBook
  Air 13 M5 Itsworthmore refurbished. Small-brands patrol: 24/34
  verified, 5 confirmed changes vs 2026-12-17 (Hisense M7 75
  Best Buy $499.99 -> $549.99, Shokz OpenFit 2 SE Costco $119.99
  restock, LG C6 65 Best Buy anchor $1,399.99 -> $1,391.99,
  Crusher Evo restock $99.99, Crusher ANC 2 Realtree EDGE Drab
  out of stock); list-only candidates noted, none added. Price
  history 46 days / 7,649 points; tests 66 passed.
- Daily refresh 2026-12-21: 61 price moves after verification
  rebuild (pre-verification 91 moves, 79 over $5), 422 new quotes,
  421 disappeared; snapshot 2,330 offers, 508 models with quotes
  (prev 2,313 / 508). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,054 raw listings. Identified stream: 67
  models, 77 offers, 8 skipped (previous 7 plus Meta Quest 3s
  Beach Camera JSON 404), 3 moves (Bose SoundLink Max Beach
  Camera $299 -> $289, LinkBuds Clip Datavision $159 -> $165,
  WH-1000XM5 Focus Camera $248 -> $348); verified ranking
  unchanged (191 models, 212 matched). Page-confirmed (23 of 79
  rows over $5): Mac Studio M5 Max B&H $2,249, Zenbook A14 ASUS
  $1,199.99, Odyssey G9 G91F B&H $999.99, HW-Q600F Lowes $600,
  LG C6 65 $1,499.99 (B&H + RC Willey), G502 X Lenovo $39.99,
  G502 HERO B&H $39.99, BlackShark V3 Pro Razer $219.99.
  Falsified (+36 KNOWN_BAD; 20 unverified): marketplace sellers
  behind Best Buy / Walmart rows (Pixel Watch 4, Series X/S,
  G733, Pulsefire Haste 2, SoundLink Max, DualSense), wrong
  variants (Mac Studio Ultra row = M5 Max page, Mac mini Expercom
  32GB/512GB, MX Brio Graphite rows = Black 960-001558, Kraken
  V4 row = V4 X page, Huntsman row = Tenkeyless), Pencil Pro
  DraftKings points price. Logitech patrol: 40/42 verified at
  logitech.com, 5 price changes vs 2026-12-16 (PRO X2
  SUPERSTRIKE $149.99 -> $129.99, G502 X wired $49.99 -> $39.99
  still sold out, MX Keys S $109.99 -> $129.99, MX Brio $159.99
  -> $199.99, Zone Vibe 125 -> $129.99), G502 X LIGHTSPEED sold
  out flip, no MPN flags; list-only candidates noted, none
  added. Price history 45 days / 7,458 points; tests 66 passed.
- Daily refresh 2026-12-20: 56 price moves after verification
  rebuild (pre-verification 91 moves, 75 over $5), 378 new quotes,
  409 disappeared; snapshot 2,313 offers, 508 models with quotes
  (prev 2,352 / 506). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,112 raw listings. Identified stream: 68
  models, 78 offers, 7 skipped (same set as 2026-12-19 incl.
  BrandsMart Switch 2 / WH-1000XM5 JSON 404), 5 moves (HyperX
  Alloy Rise 75 $169.99 -> $99.99, QuadCast 2 S $119 -> $199.99,
  OMEN OLED 27q $399.99 -> $499.99, Garmin Edge 1050 Beach Camera
  $599.99 -> $679.99, Cloud III S $129.49 -> $129.99); verified
  ranking unchanged (191 models, 212 matched). Page-confirmed
  (21 of 75 rows over $5): PROLED MacBook Pro 14 M5 Max NFM
  $4,298, HyperX Cloud Alpha Wireless $108.99, Alloy Rise 75
  $99.99, QuadCast 2 S $199.99 (HP + HyperX), tactix 8 Houseofscuba
  $1,299.99, Cobra Pro Tecisoft $523.65, Fitbit Inspire 3 Lenovo
  $69.95, Access Controller Best Buy $89.99, G733 Best Buy $79.99.
  Falsified (+38 KNOWN_BAD; 16 unverified): marketplace sellers
  behind Best Buy / Walmart / Target rows (Lifestyle Ultra, HW-Q600F,
  Victus, Series X/S, Buds3 Pro, ULT WEAR), DJI Mini 5 Pro $869
  Macau store, Switch OLED Neon Nintendo $109.99 White-set page,
  Tab S11 Ultra Walmart Latin-America model, Magic Trackpad
  Expercom black variant. Nintendo patrol: 16/18 verified, zero
  price changes vs 2026-12-15, 3 Switch-1 systems JSON-LD stock
  flipped to InStock (unconfirmed), 2 carrying cases still
  unverified, no MPN flags; list-only candidates noted, none
  added. Price history 44 days / 7,267 points; tests 66 passed.
- Daily refresh 2026-12-19: 28 price moves after verification
  rebuild (pre-verification 52 moves, 42 over $5), 467 new quotes,
  491 disappeared; snapshot 2,352 offers, 506 models with quotes
  (prev 2,376 / 512). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,102 raw listings. Identified stream: 68
  models, 78 offers, 7 skipped (same set as 2026-12-18 incl.
  BrandsMart Switch 2 / WH-1000XM5 JSON 404), zero price moves;
  verified ranking unchanged (191 models, 212 matched).
  Page-confirmed (11 of 42 rows over $5): MDR-MV1 Uniquephoto
  $418 -> $199 (discontinued), Echo Show 8 Best Buy $99.99, ROG
  Strix Scope II 96 Black ASUS $109.99, Endurance Race 2 Scheels
  $49.95, G733 Best Buy $89.99, Ray-Ban Meta Gen 2 Meta $284.25
  (out of stock), PRO X2 SuperStrike Abt $129.99, Brio 500 Staples
  $123.49. Falsified (+29 KNOWN_BAD; 2 unverified): Sam's Studio
  Display $2,299 nano-texture option, B&H Mac Studio Ultra $3,499
  M5 Max config, B&H Mac mini M6 $1,199 16GB config, marketplace
  sellers behind Best Buy / Walmart rows (Quest 3S, Buds3 Pro,
  Watch Ultra2, Victus, Series X/S), Alarmo $33.49 Mario clock,
  AirPods Pro 3 Walmart $227 vs page $149. Sony patrol: 22/55
  fresh price evidence, DualSense Edge $169 -> $199 confirmed,
  no MPN flags; list-only candidates noted, none added. Price
  history 43 days / 7,076 points; tests 66 passed.
- Daily refresh 2026-12-18: 48 price moves after verification
  rebuild (pre-verification 68 moves, 54 over $5), 413 new quotes,
  400 disappeared; snapshot 2,376 offers, 512 models with quotes
  (prev 2,362 / 511). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,112 raw listings. Identified stream: 68
  models, 78 offers, 7 skipped (same set as 2026-12-17 incl.
  BrandsMart Switch 2 / WH-1000XM5 JSON 404), 8 price moves
  (Keychron sale: Q1 Max $229.99 -> $203.99, K8 Ultra 8K $119.99
  -> $107.99, B39/B40 cuts, K2/K8 HE Special $139.99 -> $111.99,
  K2 Max $114.99 -> $86.24; Sony INZONE H5 Datavision $135 ->
  $140); verified ranking unchanged (191 models, 212 matched).
  Page-confirmed (21 of 54 rows over $5): MacBook Pro 14 PROLED
  M5 Max Best Buy $4,499 -> $4,299, PlayStation Portal Best Buy
  $365 -> $249.99, ULT Tower 10 Best Buy $799 -> $749, PRO X2
  SuperStrike BrandsMart $179.99 -> $129.99, Frame 4000D RS
  Best Buy $79.99 / Corsair $89.99, Keychron Q1 HE / Q5 Max
  Carbon Black $211.99, WH-1000XM4C Adorama $178, SoundLink Plus
  Best Buy $179. Falsified (+25 KNOWN_BAD; 8 unverified): B&H Mac
  Studio Ultra $3,399 is M5 Max 48GB config, MelroseMac Mac mini
  $1,599 upgraded config, Macy's PS5 3-controller bundle and
  Series S wrong price, Walmart Victus / Series S / XM5 / PartyBox
  130 / Lift / Vibe Buds 2 / Haste 2 marketplace sellers, DJI
  Osmo Pocket 3 $495 is Creator Combo, G915 X B&H Clicky switch,
  Keychron K2/K8 HE and Q6 Max rows White variant / marketplace.
  Apple patrol: 57/57 verified on apple.com, no price or stock
  changes vs 2026-12-13 (54 in stock, same 3 delisted); list-only
  candidates noted, none added. Price history 42 days / 6,885
  points; tests 66 passed.
- Daily refresh 2026-12-17: 33 price moves after verification
  rebuild (pre-verification 67 moves, 57 over $5), 382 new quotes,
  435 disappeared; snapshot 2,362 offers, 511 models with quotes
  (prev 2,419 / 514). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,113 raw listings. Identified stream: 68
  models, 78 offers, 7 skipped (same set as 2026-12-16 incl.
  BrandsMart Switch 2 / WH-1000XM5 JSON 404), 2 price moves
  (HyperX Pulsefire Haste 2 Pro $59.99 -> $119.99, Sony INZONE H5
  Datavision $128 -> $135); verified ranking unchanged (191
  models, 212 matched). Page-confirmed (12 of 57 rows over $5):
  SoundSticks 5 Sweetwater $279.95 -> $349.95, Fitbit Charge 6
  Kohl's $159.99 -> $99.99, G PRO X Superlight 2 Macy's $179.99 ->
  $129.99, ProArt PA279CRV Silarius $543.99 -> $503.99, DJI Osmo
  Pocket 3 B&H $439 -> $419, PRO X2 SuperStrike B&H $149.99 ->
  $129.99 (BrandsMart rises to $179.99). Falsified (+39 KNOWN_BAD;
  6 unverified): B&H Mac mini M5 Pro $2,999 is 64GB/1TB config,
  Macy's PS5 Pro disc-drive bundle, Sonos Arc Ultra Abt page still
  $849, Walmart Victus / Series S / HERO13 / Lift / WF-C700N /
  G502 HERO marketplace sellers, Best Buy HERO13 / Kraken V4 X /
  Xbox controller / G502 X Lightspeed marketplace sellers, T-Mobile
  Buds4 / Buds4 Pro placeholder prices, HyperX Cloud III rows wrong
  variant/color, HomePod mini row is full-size HomePod. Small-
  brands patrol: 24/34 verified on official US pages, 15 changes
  vs 2026-12-07 (Shokz sale on four models, Sonos Arc Ultra ->
  $849, Beats Studio Buds+ / Solo 4 -> $99.99, GoPro LIT Hero ->
  $169.99); list-only candidates noted, none added. Price history
  41 days / 6,694 points; tests 66 passed.
- Daily refresh 2026-12-16: 44 price moves after verification
  rebuild (pre-verification 64 moves, 50 over $5), 383 new quotes,
  341 disappeared; snapshot 2,419 offers, 514 models with quotes
  (prev 2,373 / 515). Meta sweep 606/606 OK in four parallel
  shards, 0 failed, 12,115 raw listings. Identified stream: 68
  models, 78 offers, 7 skipped (same set as 2026-12-15 incl.
  BrandsMart Switch 2 / WH-1000XM5 JSON 404), zero price moves;
  verified ranking unchanged (191 models, 212 matched).
  Page-confirmed (20 of 50 rows over $5): Samsung HW-Q600F Abt
  $597.99 -> $397.99, DJI Mini 5 Pro Adorama $958.94 -> $759,
  Garmin Edge 1050 Probikesupply $699.99 -> $599.99, Yeti GX
  Staples/Focus Camera -> $89.99, Corsair K65 PRO Mini $149.99 ->
  $79.99, HS80 MAX / HS80 v2 MAX / Virtuoso MAX / VOID v2 cuts,
  Kindle Paperwhite Target $169.99 -> $129.99, Sony ULT WEAR B&H
  $148 -> $128. Falsified (+26 KNOWN_BAD, +17 title-triage
  KNOWN_BAD; 4 unverified): B&H Mac Studio Ultra $2,999 and M5 Max
  $2,999 config swaps, B&H Studio Display $1,899 tilt-&-height
  stand, B&H Mac mini 24GB $949 is 16GB, Dell Alienware Area-51
  $3,949.99 RTX 5070/1TB config, Walmart Quest 3 / Series S /
  Buds4 Pro / G733 / Series X marketplace sellers, Macy's PS5
  3-controller bundle, HyperX Cloud III rows wrong variant/color,
  Itsworthmore MacBook Pro refurbished. Logitech patrol: 40/42
  verified on logitech.com, 14 price changes vs 2026-12-11 (Astro
  A50 X $399.99 -> $299.99, Yeti GX -> $89.99, MX Master 4 sale
  ended $99.99 -> $119.99), MX Anywhere 3S Graphite and G502 X
  wired flip to sold out; list-only candidates noted, none added.
  Price history 40 days / 6,503 points; tests 66 passed.
- Daily refresh 2026-12-15: 55 price moves after verification
  rebuild (pre-verification 83 moves, 53 cuts / 30 rises, 66 over
  $5), 379 new quotes, 385 disappeared; snapshot 2,373 offers, 515
  models with quotes (prev 2,380 / 512). Meta sweep 606/606 OK in
  four parallel shards, 0 failed, 12,117 raw listings. Identified
  stream: 68 models, 78 offers, 7 skipped (BrandsMart Switch 2 and
  WH-1000XM5 product JSON now 404), 3 price moves (HyperX QuadCast
  2 S $149.99 → $119.00, INZONE H5 Datavision $118 → $128, Cloud
  III S Wireless $129.99 → $129.49); verified ranking unchanged
  (191 models, 212 matched). Page-confirmed (20 of 66 rows over
  $5): Sonos Arc Ultra Audioadvice $1,099 → $849, ASUS ROG Strix
  XG27ACDMS $699 → $449.99, Studio Display 2026 B&H $1,599 →
  $1,499, Yeti GX B&H $169.99 → $89.99, Astro A50 Gen 5 B&H
  $299.99 → $229.99, G502 X Plus B&H $159.99 → $119.99, QuadCast
  2 S HP/HyperX $149.99 → $119, DualSense Edge GameStop $169.99 →
  $199.99, Surface Pro 12 P.C. Richard $748.81 → $1,049, Xbox
  Series X J&L Game $1,199.99 → $1,499.99. Falsified (+26
  KNOWN_BAD, +19 title-triage KNOWN_BAD, Boolchand host-blocked as
  Sint Maarten non-US covering 17 rows; 13 unverified incl. Sam's
  Club bot wall and fetch 429s not retried): B&H Mac Studio Ultra
  $3,299 is M5 Max 36GB/2TB config swap, B&H Mac mini 24GB $779 is
  16GB/256GB, B&H HERO13 $749.99 lens kit, Macy's Authentics 300 /
  LinkBuds Clip third-party sellers, Walmart Delta II / Charge 6 /
  Pro X3 / PS5 Pro / Victus marketplace sellers, Best Buy Switch
  OLED Neon EZ Tech marketplace. Nintendo patrol: 16/18 verified
  on nintendo.com, zero price changes vs 2026-12-10; four
  Switch-1 systems flip to OutOfStock in JSON-LD (method differs
  from 12-10 live-browser check, unconfirmed); list-only
  candidates noted, none added. Price history 39 days / 6,312
  points; tests 66 passed.
- Daily refresh 2026-12-14: 82 price moves after verification
  rebuild (pre-verification 114 moves, 76 cuts / 38 rises, 96 over
  $5), 380 new quotes, 415 disappeared; snapshot 2,380 offers, 512
  models with quotes (prev 2,424 / 505). Meta sweep 606/606 OK in
  four parallel shards, 0 failed, 12,109 raw listings. Identified
  stream: 69 models, 80 offers, 5 skipped, 4 price moves, all cuts
  (Bose SoundLink Flex 2 Beach Camera $149 → $119, SoundLink Plus
  $219 → $199, Galaxy Watch Ultra2 Datavision $699.99 → $679.99,
  LinkBuds Clip Datavision $198 → $159); verified ranking unchanged
  (191 models, 212 matched). Page-confirmed (32 of 96 rows over
  $5): Odyssey G9 G91F B&H $999.99 → $649.99, Samsung HW-Q600F
  Lowes $699.99 → $400, Sony ULT FIELD 7 Focus Camera $498 → $348,
  Echo Show 8 Target $199.99 → $99.99, Logitech Yeti GX $169.99 →
  $89.99, Sony LinkBuds Clip $198 → $148 and ULT WEAR $148 → $128
  (Sony holiday sale, patrol-corroborated), Mac mini M5 Pro B&H
  $1,549 → $1,799, DualSense Edge Best Buy $169.99 → $199.99.
  Falsified (+38 KNOWN_BAD; 26 unverified incl. Sony 403s and
  Sam's Club bot wall): B&H Mac Studio M5 Max $5,299 is 64GB/4TB
  config swap, B&H Mac mini M6 $999 is 16GB/256GB, Bose Soundbar
  600 Best Buy $798 bundle sold by Adorama, Stealth Pro II Target
  is PC variant, G515 Target sold by antonline, Era 100 Sonos is
  Era 100 SL, DualSense Walmart is Cosmic Red, Xbox Series X
  Walmart is PrimeGear Digital edition. Sony patrol: 35/55 fresh
  evidence, 3 confirmed drops (ULT WEAR, WH-1000XM4C $178,
  LinkBuds Clip), 20 unverified, list-only candidates noted, none
  added. Price history 38 days / 6,121 points; tests 66 passed.
- Daily refresh 2026-12-13: 47 price moves (21 cuts, 26 rises; 32
  over $5) after verification rebuild, 334 new quotes, 374
  disappeared; snapshot 2,424 offers, 505 models with quotes (prev
  2,465 / 518). Meta sweep 606/606 OK in four parallel shards, 0
  failed, 12,108 raw listings. Identified stream: 69 models, 80
  offers, 5 skipped, 4 price moves (HyperX Cloud III S Wireless
  $179.99 → $129.99, Alloy Rise 75 $99.99 → $169.99, QuadCast 2 S
  $119.00 → $149.99, Samsung Buds4 Datavision $129.00 → $129.99);
  verified ranking unchanged (191 models, 212 matched).
  Page-confirmed cuts: Sonos Arc Ultra Sonos $1,099.00 → $849.00,
  ASUS ROG Harpe II Ace ASUS $169.99 → $114.99, Logitech PRO X2
  Superstrike BrandsMart $179.99 → $129.99, Razer Viper V3 Pro NFM
  $129.99 → $99.00, Razer BlackWidow V4 X BrandsMart $129.99 →
  $99.99, HyperX Cloud II HyperX $79.99 → $59.99, HyperX SoloCast
  2 HyperX/HP $59.99 → $49.99. Page-confirmed rises: HyperX Cloud
  Alpha Wireless $108.99 → $199.99, Cloud Alpha 2 $229.90 →
  $299.99, Alloy Rise 75 $99.99 → $169.99, QuadCast 2 S $119.00 →
  $149.99, ASUS VG27AQ3A Beach Camera/BuyDig $254.99 → $289.99,
  JBL Bar 1300XMK2 Walt's $1,299.90 → $1,349.95. Falsified (+37
  KNOWN_BAD across the 54-row browser batch and 9 Walmart connector
  checks; Walmart 0 confirmed): B&H Mac Studio Ultra $2,299 is M5
  Max 36GB/512GB (config swap); Best Buy Bose Lifestyle Ultra
  $1,798 sold by Adorama; HP OmniBook page is 14-hy0017nr, not
  pinned hz0788dx; Best Buy HERO13 $749.99 is a lens bundle;
  Scheels Edge 850 live $499.99 ($599.99 struck list); B&H Technics
  AZ100 live $147.99; Best Buy Stealth Pro II is the PlayStation
  version; Walmart Xbox Series X / DJI Pocket 3 / Lift / Magic
  Keyboard all marketplace, Oura $499 is Stealth Size 9. Five rows
  unverified (fetch carried no price/stock; one HP 429); blocks not
  worked around. Apple patrol: all 57 Apple models checked on
  apple.com, no price or stock change vs 2026-12-08; same 3
  delisted (iPad mini A17 Pro — Dec 12 snapshot Apple row $599 is
  stale — AirPods 4 ANC, Watch Ultra 3); all 16 new Macs live at
  list; Magic Keyboard Touch ID MPN flag stands (MXCK3LL/A 404,
  live MJLY4LL/A $149); list-only candidates AirPods 5 Wireless
  Charging $149, Vision Pro $3,699, Magic Keyboard iPad Pro 11
  $299. Price history: 37 days, 5,930 points, 192 models; Dec 13
  reconstruction equals the merged snapshot exactly (191 models,
  212 offers). Tests 66 passed.
- Daily refresh 2026-12-12: 45 price moves (20 cuts, 25 rises; 30
  over $5) after verification rebuild, 482 new quotes, 487
  disappeared; snapshot 2,465 offers, 518 models with quotes (prev
  2,492 / 514). Meta sweep 606/606 OK in four parallel shards, 0
  failed, 12,114 raw listings. Identified stream: 69 models, 80
  offers, 5 skipped, 2 price moves (Samsung Buds4 Datavision
  $179.99 → $129.00, Buds4 Pro $249.99 → $199.99); verified ranking
  unchanged (191 models, 212 matched). Page-confirmed cuts: ASUS
  ZenWiFi BT8 2-pack ASUS $599.99 → $449.99, Sony ULT Tower 9
  Electronic Express $899.99 → $698.00, GoPro HERO13 Black Gomacstar
  $649.99 → $429.99, ASUS ROG Strix Scope II 96 Best Buy $271.60 →
  $125.00, JBL Tour Pro 3 Scheels $329.95 → $229.95, Logitech G915 X
  Tactile Lenovo/Best Buy $259.99 → $159.99, Logitech G515 Tactile
  Lenovo $159.99 → $89.99, Lenovo ThinkPad E16 Gen 3 B&H $1,249.00 →
  $1,152.95, WHOOP 5.0 Peak Best Buy $239.00 → $203.00.
  Page-confirmed rises: MacBook Pro 16 PROLED M5 Max Best Buy
  $4,799.00 (yesterday's $539 feed row was noise), Bose Lifestyle
  Ultra Best Buy $1,698.00 → $2,346.00, JBL Tour One M3 Best Buy
  $179.95 → $399.00, Galaxy Tab S10 Lite Best Buy $299.99 → $399.99,
  PULSE Explore Best Buy $119.99 → $159.99 (sale ended), Echo Hub
  Best Buy $149.99 → $179.99. Falsified (+28 KNOWN_BAD across title
  triage, the 44-row browser batch and 10 Walmart connector checks):
  B&H Mac Studio $3,299 is 36GB/2TB, not pinned 36GB/512GB; CDW
  ThinkPad T14 Gen 5 is call-for-price; Macy's ThinkPad T16 Gen 4
  sold by Velztorm; Dick's Forerunner 965 live $449.99 ($599.99 is
  struck list); Scheels Oura $499 is Stealth (Silver $399); Scheels
  Charge 6 Black live $139.95; Oakley SI login-only pricing; Best
  Buy HERO LIT sold by Abe's Electronics; ASUS Harpe II Ace page is
  White; Lenovo MX Anywhere 3S is Black, not Graphite; Walmart
  Xbox Series X / Series S / Tune 770NC / DeathAdder / G733 / G335 /
  G502 HERO all marketplace. One row unverified (Target Odyssey G9
  press-and-hold; page text hints Beach Camera marketplace); block
  not worked around. Small-brands patrol: Shokz OpenRun Grey back
  on sale $129.95 → $89.95, Harman Kardon Onyx Studio 9 back in
  stock $284.95, Hisense M7 75" Best Buy $499.99 → $529.99; Marshall
  Monitor III Cream, TCL Q6CH and Insta360 Ace Pro 2 bundle not
  freshly verifiable. Price history: 36 days, 5,739 points, 192
  models; Dec 12 reconstruction equals the merged snapshot exactly
  (191 models, 212 offers). Tests 66 passed.
- Daily refresh 2026-12-11: 95 price moves (54 cuts, 41 rises; 61
  over $5), 423 new quotes, 447 disappeared; snapshot 2,492 offers,
  514 models with quotes (prev 2,497 / 515). First refresh on the
  606-model catalog (16 Macs added, 10 phones removed earlier the
  same day): the Meta sweep ran 606/606 OK in four parallel shards,
  0 failed, 12,116 raw listings. Identified stream: 69 models, 80
  offers, 5 skipped (the usual four plus ShopCGX Xbox Series X 404 —
  that identified quote is gone), 0 price moves. 12 of the 16 new
  Macs gained Meta-feed (suspected) quotes; none has an identified
  quote yet, so the verified ranking is unchanged (191 models, 212
  matched offers). Page-confirmed cuts: Sonos Arc Ultra Crutchfield
  $1,099.00 → $849.00, Bose Smart Soundbar 600 Best Buy $786.99 →
  $599.95, ASUS ZenWiFi BT10 2-pack ASUS $689.99 → $579.99, Meta
  Quest 3S 256GB B&H $449.99 → $404.00, Sony WF-1000XM5 P.C. Richard
  $329.95 → $248.00, Soundcore AeroFit 2 Velotric $259.98 → $129.99,
  Keychron K2 HE Special Keychron $199.99 → $139.99, Sony PULSE
  Explore Best Buy $159.99 → $119.99, Amazon Echo Show 8 Best Buy
  $181.99 → $99.99, HyperX SoloCast 2 Walmart $70.39 → $49.47
  (Walmart.com direct), Garmin tactix 8 AMOLED 47mm Bass Pro
  $1,149.98 → $1,049.98. Page-confirmed rises: Lenovo
  ThinkPad E16 Gen 3 B&H $1,152.95 → $1,249.00 (holiday price
  ended), Logitech Astro A50 Gen 5 Ultimateears $230.89 → $299.99,
  Sony MDR-MV1 Vintage King $369.99 → $419.99, Razer Huntsman V3
  Pro Walmart $209.99 → $249.99 (Walmart.com direct). Falsified
  (+28 KNOWN_BAD across title/URL triage, the 32-row browser batch
  and 4 Walmart connector checks): B&H Mac Studio $2,799 is the
  36GB/1TB config, not pinned 36GB/512GB; Best Buy JBL Bar 500
  live $422.99, not $199.99; Scheels Boombox 4 live $549.95, not
  $429.95; P.C. Richard Echo Show 8 live $99.99 (feed reversed the
  move); Macy's EAH-AZ100 sold by Panasonic; Anker MagGo $209.98
  is a 10K+25K bundle; Sunglassworld HSTN $479 is Transitions
  Grey (pinned Black/Clear $399); stage-checkout.corsair.com is a
  staging storefront; Target Anker dock and WH-CH520 are
  marketplace rows; Walmart Inspire 3 (POD TECH) and INZONE Buds
  (Video & Audio Center) are marketplace rows. Three rows
  unverified (Urban Outfitters DataDome CAPTCHA, Target Kindle
  Paperwhite press-and-hold, Summit Racing blank page); blocks
  not worked around. Logitech patrol (42 models): 21 price
  changes vs 2026-12-04 — G915 X $259.99 → $159.99, G915 X TKL
  $229.99 → $139.99, G515 Tactile back in stock at $89.99 (daily
  deal), MX Master 4 $119.99 → $99.99; G Yeti GX $89.99 → $169.99
  and Astro A50 Gen 5 $229.99 → $299.99 (sales ended); K380 still
  not found, G435 still out of stock. Price history: 35 days,
  5,548 points, 192 models; Dec 11 reconstruction equals the
  merged snapshot exactly (191 models, 212 offers). Tests 66
  passed.
- Daily refresh 2026-12-10: 94 price moves (59 cuts, 35 rises; 66
  over $5), 359 new quotes, 396 disappeared; snapshot 2,497 offers,
  515 models with quotes (prev 2,543 / 515). The Meta sweep ran
  405/600 on the first pass (26 CLI timeouts at 180 s each) before a
  runtime restart interrupted it; the resume fetched the remaining
  195, 0 failed — 600/600 OK, 11,994 raw listings. Identified stream
  ran before the sweep: 70 models, 81 offers, 4 skipped (same
  404/bundle set as 12-03), 2 moves — Bose SoundLink Max Beach
  Camera $309.00 → $299.00 and Meta Quest 3S 128GB Beach Camera
  $349.99 → $314.99, both page-verified. The Samy's Pocket 3 carry
  ($373) and $439 KNOWN_BAD entry were removed as scheduled (the
  -$66 rebate expired 12/09); the feed now shows $439 at Samy's,
  Djinyc and Unique Photo, page-confirmed at Samy's and Unique
  Photo. Page-confirmed cuts: Meta Quest 3S 256GB Beach Camera
  $449.99 → $404.99, Meta Quest 3S 128GB Abt $349.99 → $314.99
  (Beach Camera row already confirmed via the identified stream),
  Sony WH-1000XM4C Sony $198.00 → $178.00, Oakley Meta HSTN Meta
  $399.00 → $299.25, Ray-Ban Meta Skyler Gen 2 Meta $379.00 →
  $284.25, Ray-Ban Meta Wayfarer Gen 2 Meta $379.00 → $306.75,
  Shokz OpenDots 2 Shokz $199.95 → $139.95, Shokz OpenDots Air
  Shokz $129.95 → $89.95, Google Fitbit Charge 6 BrandsMart USA
  $159.95 → $99.95, Sony DualSense Edge RC Willey $199.99 →
  $169.00, Amazon Echo Show 8 P.C. Richard $199.99 → $99.99, Logitech
  G733 Best Buy $89.99 → $79.99, Corsair Scimitar Elite SE Best Buy
  $139.99 → $124.99, Lenovo ThinkPad E16 Gen 3 B&H Photo $1,249.00
  → $1,152.95 (MFR 21TF001HUS, the pinned config), Garmin tactix 8
  47mm AMOLED Cabela's $1,349.98 → $1,049.98 (the $1,349.98 was the
  51mm variant; $1,049.98 is the correct 47mm price). Page-confirmed
  rises: JBL Boombox 4 Scheels $429.95 → $549.95. Falsified by merchant-page checks
  (+19 KNOWN_BAD): Macy's Lifestyle Ultra $1,698.00 (sold/shipped by
  Adorama, marketplace), Macy's ULT Tower 9 $960.95 (Offer Express,
  marketplace), Walt's Bar 1300X MK2 $1,399.95 (live $1,349.95),
  CDW Echo Show 8 $245.99 (Graphite, not Glacier White), Abt Quest
  3S 128GB $314.99 (no longer available), Shokz OpenRun Air 2
  $99.95 (feed URL pins the Ice Blue variant), Bose QC Ultra 2
  $349.00 (Bose sale URL 404s), Anker MagGo $79.99 (Aurora White
  variant; Black Stone is $79.86), Macy's Echo Time $169.99 (404),
  BrandsMart Inspire 3 $69.95 (Morning Glow, not Midnight Zen),
  Kohl's DualSense $54.99 (page $74.99, two-tone design), and eight
  Walmart rows via the Walmart connector (all marketplace sellers):
  Xbox Series X $1,099.99 (Ozeal Electronics), Tour One M3 $399.00
  (Abe's Electronics Center, Blue variant), Alarmo $84.99
  (Gamechest), WH-1000XM4C $178.00 (Video & Audio Center), PartyBox
  130 $349.95 (Walts TV), Lift $55.90 (Good Guys Electronics),
  Haste 2 $69.99 (HP via the marketplace), Charge 6 $99.95 (Heart
  Rate Monitors USA; live price $109.95). Two Target rows
  unverified (Echo Show 8 $199.99, WH-CH520 $113.99 — "Press & hold"
  bot check). Corrections: Best Buy Pixel 10 Pro carrier rows
  blocked (Verizon $699.99, AT&T $749.99 — the AT&T page shows MPN
  GA09885-US, not the pinned unlocked GA09887-US), so the lowest is
  now Victra $1,009.99; ar-lb.com (Lebanon) and jbl-ca.com (Canada)
  added to the host blocklist (13 rows), plus secure.mdg.com
  (Canada) and sukasa.com (Ecuador, Spanish-language storefront).
  Nintendo patrol: 18 models, 16 verified — Switch Lite Turquoise
  back in stock, Switch Pro Controller now sold out at Nintendo
  direct, N64/GameCube controllers still NSO-gated, Alarmo Black
  variant still not confirmable on the page, both Switch 2 carrying
  cases still not found. Ranking unchanged (193 models, 214 matched
  offers). Price history: 34 days, 5,395 points; Dec 10
  reconstruction equals the merged snapshot exactly (193 models,
  214 offers). Tests 66 passed.
- Daily refresh 2026-12-09: 77 price moves (36 cuts, 41 rises; 56
  over $5), 353 new quotes, 331 disappeared; snapshot 2,543 offers,
  515 models with quotes (prev 2,521 / 516). The Meta sweep ran
  594/600 on the first pass (6 CLI timeouts: ROG Strix Scope II 96
  Wireless, ZenWiFi BT8 3-pack, ZenWiFi BT10 1-pack, TUF Gaming M3
  Gen II, 8BitDo SN30 Pro Hall Effect, Xbox Forza Horizon 6
  controller); the resume fetched all 6, 0 failed — 600/600 OK,
  11,990 raw listings. Identified stream ran before the sweep: 70
  models, 81 offers, 4 skipped (same 404/bundle set as 12-03), 0
  moves. Page-confirmed cuts: Sony ULT Tower 10 Sony $1,199.99 →
  $998.00, JBL PartyBox 130 JBL $449.95 → $349.95, Amazon Echo Time
  Home Depot $199.99 → $99.99, DJI Osmo Pocket 3 Unique Photo
  $439.00 → $373.00, JBL Bar 1000 MK2 Walt's $979.99 → $899.95,
  Technics EAH-AZ100 B&H Photo $197.99 → $147.99, HP OmniBook 3 HP
  $499.99 → $449.99. Page-confirmed rises: Samsung HW-Q800F BuyDig
  $897.99 → $1,199.99, Samsung HW-Q600F Abt $397.99 → $597.99,
  Samsung S90H 65 ThinkEdu $1,452.99 → $1,538.99, Oakley Meta HSTN
  Lensabl $399.00 → $479.00, Corsair K65 Pro Mini Corsair $99.99 →
  $149.99, Google Pixel 10 Pro Best Buy $699.99 → $749.99, Samsung
  Odyssey G9 B&H Photo $950.38 → $999.99, Razer DeathAdder V4 Pro
  NFM $126.99 → $169.00. Falsified by merchant-page checks (+11
  KNOWN_BAD): Sonos Arc Ultra $1,457.00 (Era 100 pair surround set;
  standalone is $1,099.00), Best Buy S90H 65 $1,597.99 (TV + 2-Year
  Amber Protection Plan bundle), Macy's Bose Smart Ultra $599.00
  (shipped and sold by Beach Camera, marketplace), Pro Bike Supply
  Venu 3S $549.99 (French Grey, not Pebble Gray), Bass Pro HSTN
  $399.00 (Prizm Dark Golf Mirror, not Clear/Black), ASUS ROG Harpe
  Ace Extreme live $229.99 (not $289.99), ASUS ROG Azoth X live
  $228.99 White (not $213.99 Black), and four Walmart rows via the
  Walmart connector (all marketplace sellers): JBL PartyBox 130
  $280.32 (Cowboy Joe's), JBL Bar 1300X MK2 $1,449.90 (Walts TV,
  Amber plan bundle), Sony ULT Tower 7 $448.00 (Datavision), Xbox
  Series X $1,119.00 (Hooray Store, Digital Edition). Sony patrol:
  55 models, 8 changes at Sony Electronics (WF-1000XM5 $198.00
  sale, ULT Field 7 $349.99, ULT Tower 9 $699.99, ULT Tower 7
  $449.99, ULT Tower 10 $998.00, INZONE Mouse-A $99.99, INZONE
  KBD-H75 $219.99, BRAVIA Theatre Bar 9 sale ended at $1,499.99
  list); PlayStation Direct unchanged, Portal still sign-in-gated.
  Price history: 33 days, 5,202 points; Dec 9 reconstruction equals
  the merged snapshot exactly (193 models, 214 offers). Tests 66
  passed.
- Daily refresh 2026-12-08: 77 price moves (38 cuts, 21 rises over
  $5), 416 new quotes, 363 disappeared; snapshot 2,521 offers, 516
  models with quotes (prev 2,468 / 516). The Meta sweep stalled at
  478/600 (pending_user_confirmation on the Microsoft Surface
  Laptop 13 Ocean entry; one empty raw file deleted before the
  resume, which fetched the remaining 122, 0 failed — 600/600 OK,
  11,992 raw listings). Identified stream: 70 models, 81 offers,
  4 skipped (same 404/bundle set as 12-03: Beach Camera Kraken V4
  Pro, Silarius Buds3 FE pack, Heart Rate Monitors USA Vivoactive 6,
  Datavision Tab S10 FE+). The collector crashed twice on
  `http.client.RemoteDisconnected` — an uncaught exception that
  killed the whole sweep — and a third attempt was cut short by a
  runtime restart at 54/85 entries; fixed by catching
  `http.client.HTTPException`/`OSError` as a per-entry skip, and the
  fourth attempt completed 81 OK / 4 skipped. One identified move:
  HyperX QuadCast 2 S HyperX $149.99 → $119.00, but its barcode
  does not match the catalog's verified identifier, so it stays
  suspected and out of the verified ranking. Page-confirmed cuts:
  Sony WF-1000XM5 Sony $329.99 → $198.00, Garmin Forerunner 265
  Road Runner Sports $449.99 → $299.99, Sony ULT Field 5
  ShopMyExchange $299.00 → $179.00, Garmin Forerunner 570 Scheels
  $549.99 → $449.99, Garmin Forerunner 970 Road Runner Sports
  $749.99 → $649.99, Oura Ring 5 Scheels $499.00 → $399.00,
  Technics EAH-AZ100 Best Buy $299.99 → $199.99. Page-confirmed
  rises (mostly Cyber Monday sales ending): Samsung Odyssey G9
  NFM $649.99 → $999.99, Samsung HW-Q600F NFM $397.99 → $699.99,
  Garmin Forerunner 965 Huckberry $450.00 → $600.00, Sony Pulse
  Elite Ar Lb $120.00 → $199.00. Two suspicious new-low quotes
  checked out as real standalone prices: Garmin Forerunner 965
  Pollysgallery $114.68 and Nintendo Switch 2 Lumea Stores $376.00.
  Falsified by merchant-page checks (+8 KNOWN_BAD): Meta Quest 3S
  Nycmbeshop $821.97 (256GB Batman variant), Sony ULT Tower 9
  ShopMyExchange $548.00 (Exchange Plus Partner third-party),
  Samsung Tab S10 Lite NFM $398.99 (live $394.99 — the old $394.99
  block was removed since that is now the live price), JBL Charge 6
  AcousticSoundDesign $139.95 (Red variant), Shokz OpenDots 2
  Marathon Sports $199.95 (Grey variant), Garmin Forerunner 165
  Bluesky Endurance $299.99 (Turquoise variant), Garmin tactix 8
  Scheels $1,399.99 (51mm at $1,149.99), Xbox Series X Walmart
  $1,119.88 (marketplace seller Hooray Store). Apple patrol: 44
  models, no Apple.com price changed; 21 models in stock on
  apple.com with no Apple.com row in the feed; iPad mini A17 Pro,
  AirPods 4 ANC and Watch Ultra 3 are no longer sold new on
  apple.com. Ranking unchanged (193 models, 214 matched offers);
  price history extended to 32 days, 5,009 points.
- Daily refresh 2026-12-07: 165 price moves (56 cuts, 109 rises),
  354 new quotes, 417 disappeared; snapshot 2,468 offers, 516
  models with quotes (prev 2,521 / 519). The Meta sweep stalled at
  530/600 (2 CLI timeouts, 180 s each: DJI Osmo Pocket 3 Creator
  Combo, Insta360 Ace Pro 2 Xplorer Bundle Costco); one raw file
  (Lenovo Yoga 7i) was empty and was deleted before the resume
  pass so it would be re-fetched; the resume fetched the
  remaining 70, 0 failed — 600/600 OK, 11,989 raw listings.
  Identified stream: 70 models, 81 offers, 4 skipped (same
  404/bundle set as 12-03: Beach Camera Kraken V4 Pro, Silarius
  Buds3 FE pack, Heart Rate Monitors USA Vivoactive 6, Datavision
  Tab S10 FE+). Two identified-stream moves: JBL Flip 7 Datavision
  $149.95 → $99.95 (page-confirmed) and Sony LinkBuds Clip
  Datavision $228.00 → $198.00 (FALSIFIED — the $198.00 is the
  WFLC900/B-CPS27 bundle with a 27-month Axiom Device Care
  Program, not the standalone earbuds; added to
  EXCLUDED_IDENTIFIED). Page-confirmed cuts: Sony ULT FIELD 7
  Best Buy $448.00 → $348.00, Sony ULT TOWER 9 Abt $648.00 →
  $548.00, Google Pixel Buds Pro 2 B&H $229.99 → $179.99, Sony
  ULT TOWER 7 Sony $499.99 → $449.99, JBL Flip 7 Datavision
  $149.95 → $99.95. Page-confirmed rises (mostly Cyber Monday
  sales ending): JBL Bar 1300XMK2 JBL $1,199.95 → $1,349.95,
  Razer Kraken V4 Pro Razer $299.99 → $399.99, Samsung Odyssey G9
  G91F B&H $649.99 → $999.99, Samsung HW-Q600F Lowes $399.99 →
  $699.99, Logitech G502 X Best Buy $99.99 → $159.99, Samsung M70F
  B&H $399.99 → $499.99, Shokz OpenRun Air 2 Thefeed $99.95 →
  $129.95, Razer BlackShark V3 Pro Razer $199.99 → $249.99.
  Falsified by merchant-page checks (+7 KNOWN_BAD, +1
  EXCLUDED_IDENTIFIED, one rebuild): Dell AW2725D $269.99 (page
  is the AW2725DM variant), Handandhide Kindle Scribe $284.00
  (leather tablet case, not the e-reader), Macy's PS5 1TB
  $1,504.99 (marketplace Velztorm + extra-controller bundle),
  Grays WH-1000XM5 $130.00 (auction, no fixed price), Walmart
  Xbox Wireless Headset $60.19 (Blast Off HC-S2036, marketplace
  UnbeatableSale Local), Nemixram Legion Pro 5 $1,218.99 (64GB
  RAM kit, not the laptop), Walmart DualSense White $84.00
  (live White $67.61/$84.88; $84.00 is Icon Blue, out of stock),
  Fleetfeet Forerunner 965 $449.99 (pinned variant is Amp Yellow,
  not Black), Dell Switch 2 $449.99 (live $499.99), Walmart Quest
  3 512GB $599.00 (GOLF+ bundle) and $749.99 (marketplace
  SquarElectronix), NFM Superlight 2 $119.99 (page is the
  Superlight 2c), Datavision LinkBuds Clip $198.00 (care-plan
  bundle, see above). Unverified (block not worked around):
  Corsair VOID Wireless v2 "Revival Series" $59.99 (staging
  checkout page loads blank) — stays feed-reported. Ranking
  unchanged (193 models, 214 matched offers). Price history
  extended to 31 days, 4,816 points; the Dec 7 reconstruction
  equals the merged snapshot exactly (193 models, 214 offers);
  the three history tests re-pinned to Dec 7. Small-brands patrol
  (38 models, 21 brands, via page fetches, no blocks): 13 changes
  — Shokz OpenRun Gray Standard $77.95 → $129.95 (sale ended),
  Shokz OpenFit 2 SE Costco $149.99 now OutOfStock, Marshall
  Monitor III ANC Cream $199.99 → $379.99, OnePlus 15 12GB/256GB
  Infinite Black DELISTED from the US store, TCL Q6CH Costco
  $199.99 → $299.99, Harman Kardon Onyx Studio 9 $299.95 but
  OutOfStock, Harman Kardon Onyx Studio 8 $99.99 (new verified
  official price), Beats Solo Buds Orange $69.99 (Best Buy), Beats
  Studio Buds+ Ivory $169.99 (Apple.com), GoPro HERO13 Black
  $429.99 (gopro.com), Hisense M7 75" $499.99 (Best Buy), Oura
  Ring 5 Silver size 8 official $399 confirmed (ouraring.com),
  Insta360 Ace Pro 2 Xplorer Bundle Costco $309.99. Pending-item
  rotation: MX Master 4 retailer hunt stays PAUSED (user-nodded
  2026-11-18); M6 UPC resolved 2026-11-07; DualSense White UPC —
  no new evidence, not re-searched. Next patrol: Apple.

- Daily refresh 2026-12-06: 106 price moves (33 cuts, 73 rises),
  343 new quotes, 275 disappeared; snapshot 2,521 offers, 519
  models with quotes (prev 2,450 / 515). The Meta sweep was
  interrupted by a runtime restart at 544/600 (8 CLI timeouts,
  180 s each); one raw file (Skullcandy Crusher ANC 2) was empty
  and was deleted before the resume pass so it would be
  re-fetched; the resume fetched the remaining 56, 0 failed —
  600/600 OK, 11,993 raw listings. Identified stream ran BEFORE
  the sweep: 70 models, 81 offers, 4 skipped (same 404/bundle set
  as 12-03: Beach Camera Kraken V4 Pro, Silarius Buds3 FE pack,
  Heart Rate Monitors USA Vivoactive 6, Datavision Tab S10 FE+) —
  full recovery from 12-05's 429-degraded 56/58; the 23 "new"
  identified quotes are those rows returning. Five identified-
  stream moves, all page-confirmed: HyperX OMEN OLED 27Q $499.99
  → $399.99, HyperX Cloud III S Wireless $109.99 → $179.99, JBL
  Flip 7 Datavision $99.95 → $149.95, JBL Xtreme 4 Rock & Soul
  $269.95 → $289.95, HyperX QuadCast 2 S $139.99 → $149.99.
  Page-confirmed cuts: Ray-Ban Meta Gen 2 Wayfarer Lensabl $459.00
  → $379.00 (Shiny Black), Amazon Echo Time Graphite $199.99 →
  $99.99 (NFM, Lowes), Amazon Echo Dot Max Graphite $119.99 →
  $49.99 (NFM). Page-confirmed rises (mostly Cyber Monday sales
  ending): JBL Bar 1300XMK2 $1,199.95 → $1,349.95 (RC Willey,
  Crutchfield), JBL PartyBox 330 $499.95 → $549.95 (Sweetwater,
  B&H, Abt) and $629.99 (Downeycamera), JBL PartyBox 130 $319.99
  → $449.99 (Target, only 4 left) and $449.95 (Abt), Razer Kraken
  V4 Pro Best Buy $299.99 → $399.99, Oakley Meta HSTN Clear
  Lensabl $399.00 → $479.00, JBL Tour Pro 3 B&H $169.95 →
  $229.95. Falsified by merchant-page checks (+8 KNOWN_BAD, one
  rebuild): Dell AW2725D $549.99 (page Dell Price $349.99; $549.99
  is the "Estimated Value"), Walt's S90H 65 $1,689.99 (TV + HDMI
  cable bundle), Walmart JBL Bar 1300XMK2 $1,719.90 (Amber plan
  bundle, marketplace Walts TV), Best Buy Echo Time $99.99
  (Cosmic Lime variant, not pinned Graphite), Ulta Oura Ring 5
  $399.00 (Stealth, not pinned Silver), BrandsMart HT-A5000
  $348.00 (SA-RS3S rear speakers, not the soundbar), Oakleysi
  HSTN $479.00 (Transitions Amethyst variant, members-only
  pricing), Walmart Wolverine V3 Pro $197.99 (marketplace Schwarz
  Partners Packaging). Unverified (block not worked around):
  Nintendo Switch 2 Boolchand $788.00 (Cloudflare block) — stays
  feed-reported. Ranking unchanged (193 models, 214 matched
  offers). Price history extended to 30 days, 4,623 points; the
  Dec 6 reconstruction equals the merged snapshot exactly (193
  models, 214 offers); the three history tests re-pinned to Dec 6.
  Sony patrol (live browser, 10:56–11:02 AM PST), all 55 models,
  no blocks: one change — DualSense White $54.00 sale ended a day
  early, back to $74.00 and Currently Unavailable. All other 54
  Sony models unchanged; PlayStation Portal still unverifiable
  without sign-in. Pending-item rotation: MX Master 4 retailer
  hunt stays PAUSED (user-nodded 2026-11-18); M6 UPC resolved
  2026-11-07; DualSense White UPC — no new evidence, not
  re-searched. Next patrol: small brands.

- Daily refresh 2026-12-05: 20 price moves (13 cuts, 7 rises),
  449 new quotes, 492 disappeared; snapshot 2,450 offers, 515
  models with quotes (prev 2,493 / 517). The Meta sweep was
  interrupted by a runtime restart at 513/600 (3 CLI timeouts,
  180 s each); one raw file (Motorola Moto G Stylus 2025) was
  empty and re-fetched by hand (20 products); the resume pass
  fetched the remaining 87, 0 failed — 600/600 OK, 11,991 raw
  listings. Identified stream ran BEFORE the sweep this time:
  56 models, 58 offers, 27 skipped (429s at Audio46, Keychron
  and others; Datavision Tab S10 FE+ 404) — much better than
  12-04's 12, and the site snapshot unions identified rows with
  no expiry, so skipped rows persist from earlier files. Two
  identified-stream moves, both page-confirmed: Bose QC Ultra
  Headphones (2nd Gen) Beach Camera $369.00 → $349.00 and Sony
  LinkBuds Clip Datavision $198.00 → $228.00.
  Page-confirmed cuts: Apple Mac mini M6 NFM $898.00 → $778.00
  (pre-order, in stock in Omaha), Garmin Venu 3 Vital Outdoors
  $449.99 → $359.99, Logitech PRO X2 SuperStrike Lunar Eclipse
  $179.99 → $149.99 (Abt) and $159.99 → $149.99 (NFM, Electronic
  Express — all three merchants at $149.99), Logitech MX Keys S
  Staples $129.99 → $109.99, Razer DeathAdder V4 Pro Electronic
  Express $149.99 → $129.99, ASUS RT-BE86U B&H $248.99 →
  $233.99. Page-confirmed rises: Motorola Edge 2026 Motorola
  direct $399.99 → $599.99 (sale ended), Sony ULT FIELD 7 RC
  Willey $348.00 → $499.99, Logitech ASTRO A50 X Abt $299.99 →
  $399.99, Razer Viper V3 Pro Electronic Express $119.99 →
  $159.99. Falsified by merchant-page checks (+11 KNOWN_BAD,
  one rebuild): Macy's S90H 65 $1,709.95 (marketplace Walts TV,
  live $1,397.99), both Walmart Xbox Series X rows $1,328.00
  (marketplace Ozeal Electronics, live $1,119.99) and $1,299.00
  (marketplace 25 Trading LLC, live $1,249.99), Walmart Beats
  Studio Buds+ $89.95 (Clear/Transparent colorway; Ivory is
  $149.00), Macy's Xbox Series S $796.99 and PS5 1TB $1,506.99
  (marketplace Velztorm), Walmart G733 $79.96 (marketplace
  Cowboy Joe's Discount City), Walmart Buds3 FE $149.99
  (marketplace DealClock; live main $140.16), Walmart Google TV
  Streamer $141.99 (live $149.99, Walmart direct), Macy's Viper
  V3 HyperSpeed $42.99 (marketplace Offer Express), Walmart
  HyperX QuadCast 2 $129.00 (marketplace Twine, Fulfilled by
  Walmart). Unverified (blocks not worked around): Target Pulse
  Explore $119.99 (human-verification block), Bose Sport Open
  Earbuds $159.00 (CloudFront 403) — both stay feed-reported,
  not confirmed. Ranking unchanged (193 models, 214 matched
  offers). Price history extended to 29 days, 4,430 points; the
  three history tests re-pinned to Dec 5. Apple patrol (live
  browser, 10:57–11:07 AM PST), all 44 models, no blocks: NO
  price changes. Stock changes: Watch SE 3 40mm Midnight exact
  SKU unavailable; iPhone 17 Pro Silver and iPhone 17 Pro Max
  Cosmic Orange unavailable (17 Pro line replaced by iPhone 18
  Pro on the shop page). MacBook Neo newly listed at apple.com
  $699 (was zero offers anywhere). New apple.com rows at list
  price: Watch Series 12 46mm Dark Bronze $449, Magic Mouse
  $79, Magic Trackpad $129, Magic Keyboard $99, Touch ID +
  Numeric Keypad $179, MacBook Air 13 M5 $1,299, 15 M5 $1,499,
  MacBook Pro 14 PROLED XDR $2,899, Mac mini M6 $899, Mac Studio
  $2,499, iMac M6 $1,499, iPad A16 $449, iPad Air 13 $949, iPad
  Pro 11 $1,199, 13 $1,499, iPad mini A20 $699, AirTag $29 /
  4-pack $99, 140W adapter $99, 35W adapter $59. Unavailable at
  apple.com: AirPods 4 ANC, Watch Ultra 3, Magic Keyboard with
  Touch ID (no numpad), iPad mini A17 Pro. Pending-item rotation:
  MX Master 4 retailer hunt stays PAUSED (user-nodded
  2026-11-18); M6 UPC resolved 2026-11-07; DualSense White UPC —
  no new evidence, not re-searched. Next patrol: Sony.

- Daily refresh 2026-12-04: 52 price moves (20 cuts, 32 rises),
  421 new quotes, 395 disappeared; snapshot 2,493 offers, 517
  models with quotes (prev 2,485 / 517). The Meta sweep was
  interrupted by a runtime restart at 517/600 (29 CLI timeouts,
  180 s each); one raw file (Lenovo Yoga Slim 7x) was empty and
  deleted; the resume pass fetched the remaining 83, 0 failed —
  600/600 OK, 11,991 raw listings. Identified stream DEGRADED:
  12 models, 12 offers, 73 skipped — a near-total HTTP 429 wave
  from Shopify storefronts (Expercom, Datavision, Beach Camera
  10 each, plus Keychron, JustPressPlay and others), likely
  tripped by the concurrent Meta sweep sharing the egress IP.
  Logged, not retried, no workaround; the site snapshot unions
  identified rows with no expiry, so the 12-03 offers persist
  and the ranking is unaffected. The 12 collected rows are
  byte-identical to 12-03 (0 identified-stream moves).
  Page-confirmed cuts: Garmin Forerunner 970 $749.99 → $649.99
  (Portland Running, Carbon Gray DLC Titanium, 1 in stock),
  Logitech Astro A50 Gen 5 $299.99 → $229.99 (B&H Photo,
  939-002217, in stock), Keychron K8 HE Special $199.99 →
  $139.99 (Keychron direct, Lime switch in stock; Gateron
  version sold out), Sonos Era 100 $189.00 → $179.00 (Best Buy,
  E10G1US1BLK — not the mic-less SL). Page-confirmed rises:
  Sony WF-1000XM5 $178.99 → $329.95 (P.C. Richard, WF1000XM5/B,
  in stock), Xbox Elite Series 2 $159.99 → $199.99 (Best Buy,
  FST-00001, Best Buy itself), Google TV Streamer 4K $140.00 →
  $149.99 (Walmart itself, Porcelain). Falsified by title/URL
  and page checks (+26 KNOWN_BAD, two rebuilds): JBL Bar 1300X
  MK2 Walmart $1,299.90 (Amber warranty bundles), Adorama
  Soundbar 600 $948.00 and $1,197.00 (bundles), B&H 140W $54.95
  (Rocstor, wrong brand), Best Buy Pixel Buds 2a $110.99 (Berry,
  Hazel is $129.00), Bose Flex 2nd Gen $89.00 (Twilight Blue
  URL, Black is $99.00), HyperX Cloud III Wireless $57.99
  (Black-Red variant) and $109.99 (Cloud III S, a different
  model), Walmart Switch Lite $229.99 (Japan Version import),
  Walmart Series X $1,058.00 (Digital Edition), Target MX Brio
  $249.00 (MPN 960-001558, sold by Beach Camera), ASUS ROG Pelta
  $104.99 (rog.asus.com/ca-en Canada pages), B&H Mac Studio
  $2,499.00 (36GB/1TB, not pinned MHL64LL/A) and $3,099.00
  (48GB/40-core GPU, page-verified), Logitech MX Anywhere 3S
  $69.99 at Logitech and B&H (910-006928 is BLACK — Graphite is
  910-006925 at $89.99; see below), Apple AirPods 5 $100.00
  (page shows $129.00), Dell Alienware 16 $4,649.99 (290HX Plus
  / RTX 5080 / 1TB config, not pinned 5070 Ti / 2TB), Macy's
  ThinkPad T16 $2,179.00 (marketplace PCOnline US), Roadrunner
  Forerunner 965 $449.99 (Amp Yellow/Black, not Black), Walmart
  Surface Laptop 13 $1,049.99 (Platinum, marketplace antonline),
  Macy's Technics AZ100 $149.99 (marketplace Panasonic), CDW
  Watch Ultra 4 $899.00 (Milanese Loop S, not Sand Trail Loop
  M/L), Best Buy G309 $59.99 (live price $49.99, not hand-added),
  Walmart Lift $52.20 (marketplace Incodes Distributor; Walmart
  itself $59.99, not hand-added), Walmart QuadCast 2 $118.87
  (marketplace IOT Warehouse; Walmart itself $150.00). Three
  myshopify hosts blocked (flowcartplugin, voltivaastore,
  sendoso-marketplace) and the "ca-en" locale segment added.
  Unverified: NFM Tab S10 Lite $294.99 (blank page), ASUS ROG
  Delta II $185.99 (no price on page, spec says Black),
  ShopMyExchange PULSE Explore $199.00 and Switch 2 Pro
  Controller $69.95 (prices behind sign-in, not attempted).
  Ranking unchanged (194 models, 215 matched offers). Logitech
  patrol: MX Master 4 Graphite $109.99 → $119.99 and Lift
  Graphite $52.24 → $59.99 at logitech.com (sales ended); 4 out
  of stock (G502 X wired, G515 TKL Tactile Black, G733, G435);
  K380 Dark Grey has no live listing on logitech.com US
  (possible retirement — watch item). Price history extended to
  28 days, 4,238 points; the three history tests re-pinned to
  Dec 4. CATALOG FLAG (not changed — user decision needed):
  the MX Anywhere 3S Graphite pinned MPN 910-006928 is the
  Black variant on both Logitech and B&H; Graphite is
  910-006925 ($89.99 at logitech.com, patrol-verified).
  G502 X PLUS page now describes a HERO 44K sensor (pinned
  variant says HERO 25K) — possible silent revision, watch item.

- Daily refresh 2026-12-03: 90 price moves (40 cuts, 50 rises),
  241 new quotes, 207 disappeared; snapshot 2,485 offers, 517
  models with quotes (prev 2,462 / 513). The Meta sweep was
  interrupted by a runtime restart at 495/600 (5 CLI timeouts);
  the resume pass fetched the remaining 105, 0 failed — 600/600
  OK, 11,990 raw listings. One raw file (ASUS TUF Gaming M4
  Air) was empty and re-fetched by hand (20 products). Identified
  stream: 70 models, 81 offers, 4 skipped (same 4 as 12-02:
  Beach Camera Kraken V4 Pro 404, Silarius Buds3 FE bundle
  title, Heart Rate Monitors USA Vivoactive 6 404, Datavision
  Tab S10 FE+ 404); one move, page-confirmed: Bose Ultra Open
  Earbuds 2nd Gen $279.00 → $269.00 (Beach Camera, in stock).
  Page-confirmed cuts: QVC Bose Lifestyle Ultra $1,099.00 →
  $899.98, B&H Mac Studio M5 Max $2,399.00 → $2,299.00
  (MHL64LL/A, in stock), B&H Beats Solo 4 $199.95 → $130.00
  (Holiday Savings $70), Best Buy PS5 Slim 1TB $1,349.00 →
  $1,199.00 (standalone console, Model 1000049888, Best Buy
  itself). Page-confirmed rises: ASUS Zenbook A14 $1,199.99 →
  $1,599.99 (ASUS direct, pinned UX3407QA-PS76), NFM Mac Studio
  M5 Max $2,298.00 → $2,498.00 (pre-order, est. 12/11), NFM
  Mac mini M6 $778.00 → $898.00 (pre-order), Merlin's TV
  Samsung S90H 65 $1,399.99 → $1,599.99, NFM Galaxy Z Flip8
  $969.99 → $1,129.99, Corsair VIRTUOSO MAX $189.99 → $299.99
  (Corsair direct), NFM Studio Display $1,385.01 → $1,484.01
  (MFEX4LL/A, Only 3 Left). Falsified by page checks (+6
  KNOWN_BAD): Walmart IdeaPad 5 2-in-1 $1,089.99 (marketplace
  Hubitx, Cosmic Blue 14AGP11 bundle, not Luna Grey 83GH000AUS),
  Scheels tactix 8 $1,599.99 (AB Elite 51mm page, not standard
  47mm), Athletic Annex Fenix 9 $999.99 (URL variant is 43mm Fog
  Gray, not 47mm Pebble Gray), Macy's PS5 $1,240.99 (marketplace
  Velztorm 3-controller bundle, page $1,221.99), Best Buy
  ThinkPad E16 $1,631.75 (marketplace Merchant Expo LLC),
  Corsair K70 PRO TKL $169.99 (page sells CH-911951G-NA, not
  pinned CH-911911G-NA). Almacenesjapon is Almacenes Japón,
  ECUADOR — host blocked, its ULT Tower Max rows removed.
  Unverified: ShopMyExchange PULSE Explore $299.00 (price
  behind sign-in), Target MX Brio $175.99 (bot check; page
  showed marketplace antonline first). Ranking unchanged (194
  models, 215 matched offers). Nintendo patrol: no price
  changes; Switch Lite Turquoise went out of stock at Nintendo
  ($229.99). Price history extended to 27 days, 4,044 points;
  the three history tests re-pinned to Dec 3.

- Daily refresh 2026-12-02: 120 price moves (43 cuts, 77 rises),
  428 new quotes, 435 disappeared; snapshot 2,462 offers, 513
  models with quotes (prev 2,469 / 512). The Meta sweep was
  interrupted by a runtime restart at 467/600 (2 CLI timeouts);
  the resume pass fetched the remaining 133, then one empty raw
  file (Huntsman V3 Pro Mini, killed mid-write) was re-fetched
  — 600/600 OK, 11,993 raw listings. Identified stream: 70
  models, 81 offers, 4 skipped (same 4 as 12-01: Beach Camera
  Kraken V4 Pro 404, Silarius Buds3 FE bundle title, Heart Rate
  Monitors USA Vivoactive 6 404, Datavision Tab S10 FE+ 404).
  Page-confirmed cuts: Focus Camera WH-1000XM5 $398.00 →
  $248.00 (identified stream, in stock), Skullcandy Crusher
  ANC 2 $259.99 → $149.99 (Skullcandy direct, True Black in
  stock), Logitech G Pro X Superlight 2 DEX $159.99 → $149.99
  (Logitech direct, in stock), Logitech G Pro X3 $249.99 →
  $209.99 (Best Buy, sold by Best Buy), Razer BlackWidow V4
  75% $199.99 → $129.99 (Abt, rebate ends 12/05), LG C6 65
  $1,699.99 → $1,399.99 (RC Willey, in stock), NFM Surface
  Laptop 13 $1,579.00 → $1,198.99 (comp $1,699.99). Page-
  confirmed rises (Cyber Monday promos ending): HyperX OMEN
  OLED 27Q $299.99 → $499.99 (HyperX direct, out of stock
  both days), Sonos Arc Ultra $849.00 → $1,099.00 (Sonos
  direct), NFM ULT Tower Max $998.00 → $1,499.99, Samsung S90H
  65 $1,399.99 → $1,599.99 (Samsung direct, in stock), Best
  Buy WHOOP 5.0 Peak $199.00 → $239.00, Target Turtle Beach
  Stealth Pro II $249.99 → $349.99, Home Depot Echo Time
  $99.99 → $199.99 (list price, Black Friday deal ended).
  Falsified by page checks (+15 KNOWN_BAD, one rebuild): Dell
  XPS 13 $2,199.99 is the configurator's top config, not the
  pinned 5960; Sonos Era 100 $189 sits on the Era 100 SL page
  (real Era 100 is $219); Best Buy ThinkPad E16 $1,199.99 /
  $1,299.99 are IST Computers marketplace rows (resealed,
  upgraded); Best Buy Quest 3S $549 is EZ Tech marketplace;
  Best Buy Ray-Ban Skyler $349.99 is Fulfillio marketplace;
  Macy's Music Frame $297.99 is Walts TV marketplace; Macy's
  PS5 Pro page says $1,820.99, not $1,912.99; Fleetfeet Garmin
  rows are wrong (Venu 3S page $299.99, Forerunner 965 page
  $449.99, Venu 4 sale $449.99 — feed took the list price);
  Abt S90H $1,397.99 is the 55" price on the 65" page; B&H
  G515 $79.99 is the White GL Linear variant, not pinned
  Tactile Black; Fleetfeet Fenix 9 $1,049.99 URL is the Fenix
  13 product; CSO Descent Mk3 $1,299.99 is the 51mm variant
  (pinned 43mm Steel/Fog Gray is $899.99). Unverified: three
  Walmart rows (bot check — ROG Strix G16 $2,297, Oura Ring 5
  $299, Quest 3 512GB $749.99), CDW ThinkPad E16 $1,153.99
  and NFM Q600F $397.99 (no price on the page), Fleetfeet
  Fenix 9 $999.99 (24-day-stale page copy). Sony patrol (live
  browser, all 55 models): ULT FIELD 7 $349.99 → $449.99
  (sale, list $499.99), ULT FIELD 5 $179.99 → $189.99,
  WF-C700N $119.99 → $78.00 sale but still out of stock,
  DualSense White back in stock at $54.00 sale (list $74.00,
  deal ends 12/07; no UPC on the page), WH-CH720N Black in
  stock $179.99; PS5 Pro / Slim Digital / Slim 1TB still
  Currently Unavailable; PlayStation Portal stock not
  verifiable without sign-in. Ranking unchanged: 194 models,
  215 matched. Price history extended to 26 days (3,850
  points); history tests re-pinned Dec 1 → Dec 2. Tests 66
  passed.
- Daily refresh 2026-12-01: 192 price moves (29 cuts, 163 rises —
  Cyber Monday promos ending), 358 new quotes, 338 disappeared;
  snapshot 2,469 offers, 512 models with quotes (prev 2,441 /
  512). The Meta sweep was interrupted by a runtime restart at
  428/600 (8 CLI timeouts); the resume pass fetched the remaining
  171, then one empty raw file (Brio 500, killed mid-write) was
  re-fetched by hand — 600/600 OK. Identified stream: 70 models,
  81 offers, 4 skipped (Beach Camera Kraken V4 Pro 404, Silarius
  Buds3 FE bundle title, Heart Rate Monitors USA Vivoactive 6
  404, Datavision Tab S10 FE+ 404). Page-confirmed cuts: JBL
  Xtreme 4 $379.95 → $269.95 (Electronics Expo, Black in stock),
  Logitech G309 $89.99 → $59.99 (Logitech direct, in stock), Bose
  Smart Soundbar 600 $399.00 → $369.00 (Beach Camera, in stock).
  Page-confirmed rises: Mac Studio M5 Max 36GB/512GB $2,299.00 →
  $2,449.00 (B&H, MHL64LL/A, $50 holiday coupon), Technics
  AZ100 $149.99 → $299.99 (Best Buy, Cyber Monday price ended).
  Falsified by page checks (+18 KNOWN_BAD): B&H Studio Display
  $1,999 is the tilt-and-height MFEW4LL/A, not the pinned
  tilt-only (page: tilt-only $1,599); NFM Beats Solo 4 page
  $199.95, not $99.95; BuyDig U4025QW page $1,599, not $1,549;
  RC Willey S90H 65 page $1,599.99, not $1,899.99; HyperX Cloud
  Alpha Wireless $59.99 is the wired Cloud Alpha page; Bose
  Smart Ultra $899 row points at the Lifestyle Ultra page;
  Walmart ULT Tower Max $1,498 is marketplace seller Datavision;
  Walmart Pixel 10a $399.99 is a refurbished unit from
  marketplace seller YYWireless (New out of stock); Best Buy
  Pixel 10a $549 is the Fog colorway; Best Buy OmniBook 3
  $799.99 is sold by HP Inc (marketplace); B&H OmniBook 3 $499
  is config 14-hz0288nr and ThinkEdu $599.99 is 14-hz0188nr,
  neither the pinned 14-hz0788dx. Three poisoned prev-median
  anchors fixed (junk-only 11-30 rows dropped every real row
  today): Watch Ultra 3 Thinlinesanctuary $9.99, Cobra Pro
  Zeroedincontroller $14.99 thumbsticks, Pixel 10a's five case
  rows — after the fix, Ultra 3 regained a $799 row, Cobra Pro
  its Razer-direct $129.99, Pixel 10a its real phone rows.
  Ranking unchanged (194, matched 215). Apple patrol: 15 of 18
  Apple-direct rows live at feed prices; AirPods 4 ANC, iPhone
  17 Pro and iPhone 17 Pro Max are delisted at apple.com
  (iPhone 17 Pro newly gone; successors iPhone 18 Pro from
  $1,199). Samy's Pocket 3 rebate was EXTENDED to 12/09/2026 —
  payable still $373.00, so the $373 carry and $439 KNOWN_BAD
  entry stay until 2026-12-10, not removed today as planned.
- Daily refresh 2026-11-30: 53 price moves (after KNOWN_BAD
  rebuild), 345 new quotes, 374 disappeared; snapshot 2,441
  offers, 512 models with quotes (prev 2,491 / 518). The Meta
  sweep was SIGTERM'd at 363/600 after ~21 min (runtime kill, no
  CLI failures); the resume pass fetched the remaining 237,
  600/600 OK, 0 failed. Page-confirmed cuts: Sony WF-1000XM5
  $329.95 → $178.99 (P.C. Richard, price confirmed, OutOfStock),
  Samsung Smart Monitor M70F 43" $514.99 → $411.99 (Target) and
  $499.99 → $399.99 (Beach Camera), Garmin Venu 4 $549.99 →
  $449.99 (Fleet Feet), iPhone 17 Pro Max $1,149.99 → $1,099.99
  (Best Buy, unlocked "connect later"; carrier-activated
  $999.99), HP 920 mouse $114.99 → $64.99 (HP), Soundcore
  Liberty 4 NC $99.99 → $69.99 (Soundcore, black variant,
  carried), Razer Kraken V4 $149.99 → $129 (NFM), Bose
  SoundLink Micro 2nd Gen $99.99 → $79.99 (HSN, price confirmed,
  sold out), Anker Nano Charger 70W $39.99 → $25.99 (Anker,
  price confirmed, sold out), GoPro Hero13 $666.41 → $626.84
  (Tecisoft; part CHDHX-131-TH, -TH suffix unchecked).
  Page-confirmed rises: JBL PartyBox Club 120 $279.95 → $449.99
  (Downey Camera), Technics AZ100 $150 → $299.95 (ListenUp),
  GoPro LIT Hero $169.99 → $269.99 (BrandsMart, back to list)
  and $169.99 → $197 (B&H, Holiday Savings), Samsung Smart
  Monitor M70F 32" $299.99 → $399.99 (Samsung), Sony BRAVIA
  Bar 9 $1,398 → $1,498 (Audio Advice), Sony ULT Tower 9 $648
  → $748 (Crutchfield), Oakley Meta HSTN $359.20 → $449
  (Bigdogtackle), Razer BlackWidow V4 75 $129.99 → $199.99
  (Abt), HyperX Cloud Alpha Wireless $44.99 → $108.99 (HyperX;
  $44.99 was another variant), Anker Prime Power Bank 20K
  $119.99 → $179.99 (Anker, stock wording conflicts), Shokz
  OpenDots 2 $139.95 → $199.95 (Confluence Running), Pixel 10
  Pro $699.99 → $749.99 (Best Buy, AT&T activation price),
  Samsung Buds4 Pro $219.99 → $259.99 (Target), Razer Huntsman
  V3 Pro $149.99 → $184.99 (NFM), Logitech G309 $59.99 → $89.99
  (Logitech), Shokz OpenRun Air 2 $99.95 → $129.95 (Confluence
  Running), Corsair K65 Pro Mini $79.99 → $99.99 (Best Buy),
  Sony MDR-7506 $99.99 → $114.99 (Glazer's Camera), Sony
  LinkBuds Open $228 → $239.99 (Beach Camera), Soundcore Space
  Q45 $139.99 → $149.99 (Soundcore, price confirmed, sold out),
  Logitech MX Mechanical $136.89 → $142.99 (Ultimate Ears).
  Unverified (sign-in gates, no workaround): Razer Wolverine V3
  Pro $179 → $299 (ShopMyExchange, login for Exchange pricing),
  Oakley Meta HSTN $479 → $449 (Oakley SI, members-only pricing).
  Identified-stream: 0 moves, 1 disappeared (Razer Kraken V4 Pro
  Beach Camera — product JSON now 404s); 81 offers, 70 models
  (prev 82 / 71). Feed rows proven wrong: 36 new KNOWN_BAD
  entries — all five Walmart rows are marketplace sellers (HP 920
  sold by HP; Surface Laptop 13 by antonline, Platinum not Ocean;
  Alarmo by Gamechest, Multicolor; Legion Go 2 by GreatDeals;
  Xbox Stereo Headset by TechEase, 20th Anniversary SE), Lenovo
  Legion Pro 7 $4,419.99 (configurator), Sonos Era 100 $358
  (2-speaker pair), Walt's Bar 500 $474.99 (warranty bundle),
  Technics AZ100 $299.99 (live $149.99 OOS), Focus Camera XM5
  $328 (Silver variant), MusicArts MDR-MV1 $399.99 (live
  $329.99), Target Anker Docking Station $299.99 (live $239.99
  sale), Keychron K2 HE $159.99 (Resin Edition), Abt G309 $89.99
  (live $59.99 rebate), Macy's Colorsoft $279.99 (live $259.99)
  and $289.99 (second listing, marketplace-fulfillment note),
  HyperX Cloud III Black-Red $67.11 (White variant), Adorama
  Bose TV Speaker $264.99 (wall-mount kit) and $299.99
  (universal-mounts bundle), HP OmniBook 3 $519.99 (hz0188nr),
  $879.99 (hz0388nr), $1,179.99 (hz0688nr) and B&H $399
  (hz0488nr), Corsair Scimitar $59.99 (Revival Series), Target
  Xbox controller $56.27 (Beach Camera via Target Plus),
  Westenditstore Pro X TKL $226.56 (White variant), T-Mobile
  Clip 5 $49.99 (live $79.99), ASUS Scope II 96 $96 (live
  $131.99, both colors), Crutchfield MDR-MV1 $298.62 (live new
  $328), Samy's Pocket 3 $439 (live payable $373, rebate expires
  11/30 — carry and KNOWN_BAD entry must be removed 2026-12-01),
  Soundcore Liberty 4 NC $79.99 (Clear White variant; black
  $69.99 carried), NFM Tab S10 Lite $394.99 (live $294.99), NFM
  Wolverine V3 Pro $166.99 (live $132.99), Kits HSTN $449
  (black-polarized, not clear), Electronics Expo Tour One M3
  $199.95 (Blue variant; black $149.95 carried). Nintendo
  patrol: 18 models, no price changes; 14 in stock; N64 and
  GameCube controllers NSO sign-in gated; Switch 2 Carrying Case
  and All-in-One Carrying Case have no live plain listing (only
  a sold-out Zelda edition case); Alarmo lists red only, no
  black variant; Switch 2 + Mario Kart World bundle $499.99
  (was $549.99) Black Friday, no end date; Adventure Awaits sale
  ends 12/2 (digital games only).
- Daily refresh 2026-11-29: 50 price moves (after KNOWN_BAD
  rebuild), 317 new quotes, 340 disappeared; snapshot 2,491
  offers, 518 models with quotes (prev 2,508 / 517). The Meta
  sweep stalled at 520/600 (8 consecutive 180 s CLI timeouts,
  child processes blocked on Unix sockets); killed and re-ran in
  a fresh session, 600/600 OK. Page-confirmed cuts: HP OMEN
  Transcend 32 $1,299.99 → $599.99 (HP and HyperX, JSON-LD
  InStock), JBL Authentics 300 $499.95 → $279.95 (Urban
  Outfitters), Bose QC Headphones 2nd Gen $359 → $219
  (Crutchfield), Kindle Colorsoft $289.99 → $169.99 (Target),
  GoPro LIT Hero $269.99 → $169.99 (BrandsMart), Oura Ring 5
  Size 8 Silver $399 → $299 (Target), Sony WH-CH720N $178 →
  $99.99 (Focus Camera), Sony ULT Tower 10 $799.99 → $749.99
  (Best Buy), JBL Vibe Beam 2 $64.95 → $39.95 (Nordstrom),
  Oakley Meta HSTN Clear $479 → $399 (Lensabl, pinned Clear
  variant), Sony ULT FIELD 3 $144.95 → $129.99 (Sony direct,
  patrol-verified), JBL PartyBox Encore Essential 2 $329.99 →
  $199.99 (T-Mobile), Sony WH1000XM4C $248 → $198 (BuyDig),
  Logitech G502 X $99.99 → $49.99 (Electronic Express), Bose
  Sport Open Earbuds $199 → $189 (Beach Camera and BuyDig), JBL
  Xtreme 4 $279.95 → $269.95 (Rock & Soul), Logitech G Pro X
  Superlight 2C $161.49 → $153.99 (Best Buy), HP OMEN 27QS G2
  $229.99 → $224 (Best Buy), HyperX Cloud III Black-Red $67.11
  → $57.99 (HyperX, correct variant), HyperX QuadCast 2 S
  $149.99 → $145 (HP); DJI Osmo Pocket 3 $439 → $373 (Samy's,
  price confirmed but Temporarily Out of Stock, rebate expires
  11/30); Logitech Pro X3 $249.99 → $209.99 (NFM, price
  confirmed, OutOfStock), Razer Viper V3 Pro $119.99 → $99.99
  (P.C. Richard, price confirmed, OutOfStock), Sony WH-CH520
  $69.95 → $57.98 (P.C. Richard, price confirmed, OutOfStock).
  Page-confirmed rises: Razer Leviathan V2 $99.99 → $249.99
  (NFM, back to list), iPhone 17 Pro Max $1,099.99 → $1,149.99
  (Best Buy, carrier-activation price; unlocked $1,049.99),
  Soundcore Space A40 $79.99 → $99.99 (back to list and sold
  out), Shokz OpenDots Air $69.99 → $89.99 (NFM), Razer
  Basilisk V3 X $40.99 → $59.98 (NFM), ASUS ROG Strix Scope II
  96 Wireless $113.99 → $129.99 feed ($131.99 live), Razer
  Kraken V4 $149.99 → $159.99 (Best Buy). Identified-stream: 4
  moves (HyperX OMEN OLED 27Q $399.99 → $499.99; Tab A11+
  Datavision $219.99 → $234.99; Ultra Open Earbuds 2nd Gen
  Beach Camera $289 → $279; Xtreme 4 Rock & Soul $279.95 →
  $269.95). Feed rows proven wrong: 37 new KNOWN_BAD entries —
  Walt's JBL Bar 1300X MK2 $1,349.90 and Bar 1000 MK2 $1,239.99
  (warranty bundles), Walt's Bar 500 $449.95 (BAR-500-MK2 page),
  Abt BlackShark V3 Pro $219.99 (Xbox variant), Macy's
  Lifestyle Ultra $1,998 / Smart Ultra $999 / TV Speaker $299
  (marketplace), Macy's QC Ultra Earbuds $299 (Plum, Adorama
  marketplace), Summit Racing Fenix 8 $1,071.99 (51mm case),
  Best Buy Moto G Stylus $472.60 (wrong colorway, SpaceBound
  marketplace) and $512.37 (antonline marketplace), ASUS
  ZenWiFi BT8 $699.99 and $849.99 (3-pack page), B&H Mac Studio
  $3,799 (64GB/1TB config), Best Buy Huntsman V3 Pro $249.99
  (SPA LLC marketplace), Logitech Zone Vibe 100 $99.99 (list
  price; live $75.99), Bloomingdale's LinkBuds Fit $228
  (third-party seller), Best Buy Galaxy Buds3 Pro $179.97
  (Reliant Cellular marketplace), Shokz OpenRun $89.95 (Blue
  variant), BrandsMart OmniBook 3 $799.99 (wrong config), ASUS
  Scope II 96 RX $179.99 (live $113.99 OOS), P.C. Richard
  BlackWidow V4 X $89.99 (Minecraft Edition), Corsair K70 CORE
  TKL $69.99 (wireless Revival), B&H OmniBook 3 $429 / $519 /
  $699 (wrong configs), HyperX Cloud III Black $57.99
  (Black-Red variant), Best Buy Superlight 2 $153.99 (2C page),
  Crutchfield Bose Smart Ultra $679 (live $749), Crutchfield
  Garmin Edge 850 $599.99 (live $499.99 was-price), Crutchfield
  HW-Q990H $1,423.09 (open-box; new $1,497.99), Dell Pop Keys
  $89.99 (live $99.99), Walmart Xbox Series X $1,249 / $1,298 /
  $1,348 (marketplace sellers BTP Beauty / PrimeGear Tech /
  VoltHeavenAMZ; the $1,298 listing is the Digital Edition),
  Walmart Momentum TW4 $249.95 (Buy Top Tech marketplace),
  Walmart HyperX QuadCast 2 $118.49 (IOT Warehouse marketplace).
  Sony patrol: 55 models, 49 in stock; ULT FIELD 5 $189.99 →
  $179.99 sale, ULT FIELD 3 $129.99 sale, DualSense White $74
  (sale ended) and Currently Unavailable at PlayStation Direct,
  PULSE Elite $109 sale but still unavailable, PS5 Pro / Slim
  Digital / Slim 1TB still unavailable.
- Daily refresh 2026-11-28: 41 price moves (after KNOWN_BAD
  rebuild), 392 new quotes, 332 disappeared; snapshot 2,508
  offers, 517 models with quotes (prev 2,454 / 508). The scheduled
  10:52 PT run was killed mid-way by a runtime restart (SIGTERM)
  with 314/600 raw files fetched; the resume pass fetched the
  remaining 286, 600/600 OK. Page-confirmed cuts: Edge 1050
  $699.99 → $559.99 (Dannyscycles, JSON-LD InStock), Pixel 10 Pro
  $749.99 → $699.99 (Best Buy, Verizon activation), PartyBox 520
  $699.95 → $649.99 (BrandsMart, JSON-LD InStock), Bose TV Speaker
  $299 → $259 (Sweetwater, $40 off through 2027-01-03), Zone Vibe
  100 $99.99 → $75.99 (Logitech, Special Pricing), Shokz OpenRun
  $89.95 → $77.95 (Grey Standard variant), Xbox Wireless Headset
  $107.99 → $90.61 (Microsoft). Page-confirmed rises: PA279CRV
  $349 → $469 (ASUS, promo ended), LinkBuds Open $205.77 → $228
  (Crutchfield; $205.77 was Scratch & Dent), 35W adapter $69 →
  $89 (Adorama, promo ended), MDR-MV1 $314.34 → $328
  (Crutchfield). Identified-stream: 2 moves (QuadCast 2 S HyperX
  $149.99 → $145.00; Tab A11+ Datavision $234.99 → $219.99),
  HyperX OMEN OLED 27Q $399.99 back after the 429. Feed rows proven
  wrong: Focus Camera MDR-M1 $268 (live $198, feed took the
  was-price), Kohl's Echo Show 8 $199.99 (live $99.99 OOS),
  Fleet Feet Forerunner 265 $449.99 (live $299.99), Silarius BT10
  $441.99 (1-pack, not the pinned 2-pack), House of Scuba Descent
  $1,099.99 (Mk3i, different model), JCPenney Dell Pro 32 $639
  (bundle with cables), Macy's PS5 Pro $1,941.99 (live $1,975.99,
  marketplace-fulfilled), Macy's Portal $299.99 (live $249.99),
  Macy's Pulse Elite $199 (live $0.00 OOS); comandato.com blocked
  as a non-US (Ecuador) store. Apple patrol: Apple-direct rows
  19 → 18; iPhone 17 Pro Max and AirPods 4 ANC confirmed delisted
  at apple.com (superseded by iPhone 18 Pro and AirPods 5);
  Pencil Pro still $129 InStock — feed churn.
- Daily refresh 2026-11-27: 61 price moves (after KNOWN_BAD
  rebuild), 322 new quotes, 434 disappeared; snapshot 2,454
  offers, 508 models with quotes (prev 2,569 / 520). Page-confirmed
  cuts: ULT Wear $249.95 → $148 (P.C. Richard, InStock), WF-1000XM6
  $329.95 → $248 (P.C. Richard, MPN WF1000XM6/B, InStock), Ergo K860
  $198.28 → $113.99 (B&H, Black Friday $36 off $149.99, UPC
  097855151667, InStock), PartyBox 720 $1,099.95 → $899.95
  (Sonicelectronix, LimitedAvailability), PartyBox Club 120 $349.95
  → $279.95 (Sonicelectronix, InStock), ROG Pelta $129.99 → $79.99
  (ASUS direct, InStock), MX Brio $169.99 → $162.89 (Logitech,
  Special Pricing $37.10 off $199.99, Graphite InStock), Fire TV
  Stick 4K Max $84.99 → $44.99 (Home Depot, JSON-LD), MX Keys S
  $109.99 → $104.99 (Staples, Pale Gray 920-011559), Elite Series 2
  Core $149.99 → $144.99 (Beach Camera, InStock), MX Mechanical
  $142.99 → $136.89 (Ultimate Ears, Special Pricing $136.89–$142.99,
  was $179.99). Page-confirmed rises: Magic Keyboard Touch ID
  numeric $161.99 → $179.99 (Best Buy, sold by Best Buy, back to
  list), WH-CH720N $124.60 → $178 (Focus Camera, above $149.99
  list), MDR-MV1 $286.20 → $328 (Focus Camera, was $418, 21% off),
  MDR-M1 $171.20 → $198 (Focus Camera, was $268, 26% off), ZenWiFi
  BT10 2-pack $441.99 → $749.99 (Silarius, InStock — but ASUS direct
  has the 2-pack at $449.99, so Silarius is not the deal).
  Identified-stream: 0 moves; HyperX OMEN OLED 27Q row gone (HyperX
  returned HTTP 429 today). Feed rows proven wrong: B&H Mac Studio
  $3,499 (64GB/40-core config, not pinned 36GB/512GB), B&H Mac mini
  $949 (24GB config, not pinned 16GB MHQK4LL/A — carried at $779),
  Microsoft Adaptive $29.99 (Xbox Adaptive Joystick, not the
  Controller), Razer BlackShark V3 $79.99 (V3 X HyperSpeed
  RZ04-05420100-R3U1, not V3), Anker MagGo $67 (bulk-custom variant,
  min 100 pieces, sold out; standard is $79.99), Best Buy G335
  $95.69 (marketplace IPC-STORE), Best Buy TUF M4 Air $44.99
  (marketplace Velztorm), Macy's Bose Smart Ultra $712.59 (live
  $679.00), Macy's Xbox Series S $564.99 (live $619.99, marketplace
  Velztorm), QVC GoPro $229.98 (camera + tripod bundle, not the
  standalone LIT HERO 4K), ASUS BT10 $359.99 (1-pack BT10(W-1-PK),
  not the 2-pack). Unverified: AZ100 Crutchfield $149.99 (21-day-old
  crawl shows $299.99), NFM Mac Studio $2,298 (no price in page
  text), Dell Watch8 40/44mm $319.99 (Dell URL redirects to a
  generic accessories page; both rows share the 40mm SM-L320 URL),
  ShopMyExchange Buds3 FE $299 / BlackShark V3 $299 (pages return no
  price in text), all Walmart moves (bot wall, not re-attempted
  today), Target Kindle Colorsoft $289.99 / ULT Wear $149.99 (Target
  bot-check on prior days, not re-attempted), NFM Z Flip8 $934.99 /
  OpenDots Air $69.99 (no price in page text), Crutchfield MDR-MV1
  $314.34 (stale crawl). Config/carrier churn, not real moves:
  Alienware 16 Aurora Dell $2,649.99 → $1,749.99 (two Dell URLs,
  different configs), ThinkPad E16 Best Buy $1,199.99 → $1,631.75
  (configurator), Legion Pro 7 Lenovo $3,230.13 → $3,099.99 (two
  model numbers 83ru0002us vs 83ructo1wwus1), Pixel 10 Pro Best Buy
  $699.99 → $749.99 (AT&T activation vs yesterday's Verizon;
  unlocked $869.99), Switch 2 Walmart $499 → $675 (bundle title,
  "With Super Mario Odyssey"), OMENBook 3 B&H/HP $519
  (configurator), OpenRun Shokz $77.95 → $89.95 (color rotation;
  Grey Standard still $77.95), Ray-Ban Meta Lensabl $379 (Large
  Size vs Sunglass variant). Ranking unchanged at 194, matched 211.
  +11 KNOWN_BAD, +1 CARRIED (Mac mini B&H $779). Keychron patrol
  (small brands): Keychron-direct rows 22 → 23; K2 Max live $78.74
  at keychron.com (was $104.99, SKU K2M-O3Z, InStock) — the $78.74
  Meta row and the $86.24 identified row (EAN 4895248880271) are
  different variants, both in stock; K8 hot-swappable red variant
  $69.99 → $76.99; Q6 HE gained a $219.99 variant row; K8 Max Brown
  and V6 Max still no rows. Logitech Lift feed $54.14 → $52.24 now
  matches live Logitech $52.24 (yesterday's staleness resolved).
- Daily refresh 2026-11-25: 71 price moves (after KNOWN_BAD
  rebuild), 288 new quotes, 327 disappeared; snapshot 2,548
  offers, 520 models with quotes (prev 2,599 / 514). Page-confirmed
  cuts: Music Frame $397.99 → $297.99 (P.C. Richard), ProArt
  PA279CRV $429 → $349 (ASUS), Access Controller $99.99 → $59.99
  (Best Buy, Black Friday Deal, sold by Best Buy), WH-CH720N $178 →
  $124.60 (Focus Camera, 30% off), Echo Time $149.99 → $99.99
  (NFM), Echo Dot Max $84.99 → $49.99 (NFM), MDR-MV1 $328 →
  $286.20 (Focus Camera, 31% off), K70 Pro TKL $129.99 → $79.99
  (Corsair; page also shows a "Sold out" label against InStock
  metadata — stock state ambiguous). Identified-stream moves
  (all merchant-JSON re-verified): QC Ultra 2 $388 → $369, SoundLink
  Flex 2 $159 → $149, SoundLink Max $339 → $319 (all Beach Camera),
  Edge 850 $599.99 → $499.99 (Incycle; Contender Bicycles also
  $499.99), Tab A11+ $249.99 → $209 and Tab S10 FE $429 → $399
  (both Datavision). Feed rows proven wrong: Bose Micro 2nd Gen
  $19.99 (replacement-strap accessory), Kaystore Tab A11+ $335
  (256GB variant in URL), Best Buy Wolverine V3 Pro $122.99 (8K PC
  variant SKU 6689395, not pinned RZ06-05200100-R3U1), Pelacase
  Pixel 10a $75 (a phone case), Altezzagameshop SN30 Pro $49.95
  (N64 controller page), Sweetwater PartyBox 720 $999.90 (speaker +
  mics bundle; standalone $899.95, carried), Macy's ULT Tower 7
  $548 (live $448), Nordstrom ULT Tower 7 $448 (live $548, sold by
  marketplace World Wide Stereo), PGA Approach S70 $699.99 (live
  $599.99, carried), Carolinasportsmanoutfitters Descent Mk3
  $1,499.99 (51mm variant; 43mm Steel is $1,099.99), T-Mobile
  iPhone 17 Pro $1,499.99 (1TB tier price, not 256GB). Unverified:
  Walmart Series X $1,199.99 (bot wall), Dolby Bar 1000 MK2
  $899.95 (dolby.com page 404s). Ranking unchanged at 194, matched
  211. +11 KNOWN_BAD, +2 CARRIED. Nintendo patrol: Nintendo-direct
  rows 13 → 13, all unchanged (Switch 2 $499.99, OLED $399.99,
  Lite $229.99 at retail, Pro Controller $79.99); Mario Kart World
  bundle $499.99 through Dec 5, Zelda 40th Anniversary Edition
  $519.99 is a separate edition — list-only, nothing added. Sweep:
  two runtime restarts interrupted it (69/600, then 544/600);
  resumed from raw files, 600/600 OK (11,975 raw listings); 17 CLI
  calls hit the 180 s timeout and succeeded on retry; one 0-byte
  raw file (Echo Time) re-fetched cleanly.

- Daily refresh 2026-11-24: 74 price moves (after KNOWN_BAD
  rebuild), 417 new quotes, 343 disappeared; snapshot 2,599
  offers, 514 models with quotes (prev 2,510 / 511). Page-confirmed
  cuts: ULT Tower MAX $1,498 → $998 (Focus Camera), Zenbook A14
  $1,599.99 → $1,199.99 (ASUS), Mac mini M6 $949 → $779 (B&H,
  MHQK4LL/A), ULT FIELD 7 $498 → $348 (Focus Camera) and $499.99 →
  $348 (RC Willey), OMEN 27qs G2 $236.99 → $167.99 (HyperX), Beats
  Solo 4 $199.99 → $99.95 (NFM), Wolverine V3 Pro $122.99 → $236.95
  (Best Buy, pinned RZ06-05200100-R3U1), ULT Tower 5 $448 → $298,
  ULT Tower 7 $648 → $448 and ULT Tower 9 $748 → $648 (all Focus
  Camera), PULSE Explore $159.99 → $129.99 (Best Buy), AW2725Q
  $1,600 → $1,200 (Cybermoa; other Cybermoa rows also exactly -25%,
  a sitewide-sale pattern). Identified-stream move: Samsung Buds4
  Pro $199 → $189.99 (Datavision, merchant JSON verified, UPC
  198957273582, 64 in stock). Feed rows proven wrong: NFM ULT
  Tower 7 $649.99 (comp value; live $448, carried), Macy's
  PartyBox 720 $1,099.95 (was-price; live $899.95 is marketplace
  World Wide Stereo), Macy's Xbox Series S $562.99 / $625.99 (live
  $619.99 marketplace Velztorm), Best Buy INZONE H3 $58
  (marketplace Focus Camera), Walmart Technics AZ100 $149.99
  (marketplace Panasonic USA), Uncharted Instinct 3 $399.99 (50mm
  Tactical; pinned 45mm AMOLED Black $249.99, carried), B&H
  ThinkPad E16 $1,329 (no such config; live $1,349 Intel), HyperX
  Alloy Rise $29.99 (badge-pack accessory), Abt Kindle $169.99
  (Colorsoft, not base Kindle), ASUS BT8 $279.99 / $329.99 (1-pack
  rows; pinned 2-pack $449.99 — the diff's $329.99 → $449.99 is
  that exclusion, not a rise). Ranking unchanged at 194, matched
  211. +12 KNOWN_BAD, +2 CARRIED. Sony patrol: all 55 checked;
  Black Friday sale live at Sony direct (WH-1000XM5 $198,
  WH-1000XM6 $348, WF-1000XM6 $248, ULT FIELD 7 $349.99); PS5 Pro
  / PS5 Slim Digital 825GB / PS5 Slim 1TB Currently Unavailable at
  PlayStation Direct; PULSE Elite unavailable; WF-C700N out of
  stock at Sony direct; XM6 list prices up ($459.99 / $329.99 vs
  $449.99 / $299.99). Sweep: a runtime restart interrupted it at
  478/600; resumed from raw files, 600/600 OK (11,997 raw
  listings); five CLI calls hit the 180 s timeout and succeeded on
  retry — the new TimeoutExpired guard kept the run alive.

- Daily refresh 2026-11-23: 125 price moves (after KNOWN_BAD
  rebuild), 256 new quotes, 282 disappeared; page-confirmed cuts
  OMEN 32X $839.99 → $362.99 and OMEN 27qs G2 $499.99 → $236.99
  (both HP direct, in stock), Mac Studio M5 Max $2,499 → $2,299
  and Mac mini M6 $779 → $949 (both B&H, in stock), HyperX Alloy
  Rise $199.99 → $99.99 (HP), Samsung Smart Monitor M70F 43"
  $499.99 → $399.99 (B&H), Corsair K65 Pro Mini $149.99 → $79.99
  (Best Buy). Identified-stream moves confirmed: Alloy Rise 75
  $99.99 → $84.99 (HyperX), QC Ultra 2 $399 → $388 (Beach
  Camera), INZONE H5 $128 → $118 (Datavision and Focus Camera).
  Feed rows proven wrong: ULT Field 7 BuyDig $996 (pair bundle,
  not single), ZenWiFi BT8 ASUS $170 (1-pack→2-pack price step,
  not a pack price; live 2-pack $449.99), ULT Tower Max Macy's
  $1,499.99 (page "This item is unavailable"). Target's Oura Ring
  5 $299 and Echo Show 8 $99.99 moves unverified (Target bot
  check). Ranking unchanged at 194, matched 211. +3 KNOWN_BAD.
  Apple patrol: MacBook Pro 14 M6 from $1,999, AirPods Pro 3
  $249, Mac mini M6 from $899, Mac Studio from $2,499 all listed
  at apple.com; iPhone 17 Pro Max and Watch Ultra 3 no longer
  listed (superseded by iPhone 18 Pro / Watch Ultra 4). See
  BUILD_LOG 150.

- Catalog hygiene: the 47 EvalProduct entries that relied on the
  dataclass default now carry an explicit status="pending" (47
  insertions, 0 deletions). No count changed — catalogue 600,
  verified 257, ranked 194, matched 211. See BUILD_LOG 149.

- Batch 8 URL backfill: 4 of the 5 blank merchant URLs left over from
  the hand-row writes now recovered on live merchant pages and written
  in (SoundSticks 5, Neo 2 drone-only, BT8 3-pack on B&H; Legion Pro 7
  on Adorama). No price, stock or ranking change — catalogue 600,
  verified 257, ranked 194, matched 211. Only the Forza controller
  Walmart link is still blank (Walmart's robot check blocks Muse).
  See BUILD_LOG 147.

### Added

- Batch 8 hand rows (supplement): 2 live-browser-verified rows written
  (2026-11-21 16:50–17:01 PT, read-only re-probe of the buy box):
  Watch Ultra 3 Best Buy $549.00 and iPhone 17 Pro Max Best Buy
  $1,099.99 — the two models whose UPCs were verified in DECISIONS
  090 but whose price rows were held. Ranking 192 → 194, matched
  209 → 211, total offers 2,422 → 2,424. Not written: G73SH Costco
  (fresh browser still cannot verify — Costco search data silently
  withheld, neither confirmed nor falsified); QD7 Costco (stock
  confirmed in stock, model still pending — no row). See DECISIONS
  091, BUILD_LOG 146.

- Batch 8 hand rows: 23 live-browser-verified rows written
  (2026-11-21 16:37–16:49 PT, read-only Add to Cart check), all 23
  models confirmed status=verified in the catalog first. Ranking
  169 → 192, matched 186 → 209, total offers 2,399 → 2,422.
  Watch Ultra 3 UPC 195950484311 and iPhone 17 Pro Max UPC
  195950638004 verified on Best Buy spec pages ("See all
  specifications" > Other) — pending → verified, identifiers only,
  no price rows yet (buy-box re-probe pending). Price corrections:
  Alienware 16 Aurora AntOnline $2,149.99 → B&H $1,549.00;
  X6 B&H $699.99 → $629.99. Held: G73SH Costco (robot wall),
  Pixel 10 Pro $749 signal falsified (live $999), HERO13 B&H
  Temporarily OOS (ETA Dec 07). 5 product URLs left blank
  (merger-tolerated) to backfill later. Verified identifiers
  255 → 257, pending 345 → 343. See DECISIONS 090, BUILD_LOG 145.

- Batch 8: 50 models added (550 → 600), user-approved draft
  (data/candidates_batch8_600.md, commit 8a10051); 1 new category
  (drones: Mini 5 Pro, Neo 2) and the Forza Horizon 6 Limited
  Edition controller included per approval. Add-time re-verification
  downgraded 2 MPNs (Keris II Ace White BMUA10, TUF M3 Gen II
  BMAA00 — both hit US/APAC suffix conflicts), falsified 1 UPC lead
  (M3 Gen II 195553909112 belongs to non-US BMUA00), and upgraded
  2 UPCs (Galaxy Z Flip8, WHOOP 5.0 Peak); UPC verified 24/50 as
  drafted → 26/50 as added, MPN verified 44/50 → 42/50. Verified
  identifiers 229 → 255, pending 321 → 345. Price corrections:
  X6 B&H $699.99 → $629.99; Echo Time Best Buy $199.99 → $99.99;
  Nothing Headphone (1) Pro $399 list → Best Buy US $319.00;
  Alienware 16 Aurora AntOnline $2,149.99 → B&H $1,549.00.
  Held rows: Onyx Studio 9 Newegg $219.50 (marketplace + used),
  OnePlus 15 $799.00 (oneplus.com US store closed). No hand rows
  written this round (live-browser Add to Cart check is a separate
  step); ranking 169, matched 186, total offers 2,399 unchanged.
  See DECISIONS 089, BUILD_LOG 144.

- Batch 7: 50 models added (500 → 550), user-approved draft
  (data/candidates_batch7_550.md, commit 7398d32); 3 new categories
  (tvs, phones, action-cameras). Add-time re-verification downgraded
  2 UPCs (OpenRun Air 2, XG27UCG) and upgraded 2 (Smart Monitor M70F,
  IdeaPad 5); UPC/EAN verified 18/50 as added, MPN verified 39/50.
  Verified identifiers 211 → 229, pending 289 → 321. No hand rows
  written this round (live-browser Add to Cart check is a separate
  step); ranking 151, matched 168, total offers 2,381 unchanged.
  8 rows held (4 out of stock / warehouse-only, 1 CDW unopenable,
  3 marketplace). See DECISIONS 087, BUILD_LOG 142.

- Batch 7 hand rows: 18 live-browser-verified rows written
  (2026-11-21 14:14–14:22 PT, read-only Add to Cart check), all 18
  models confirmed status=verified in the catalog first. Ranking
  151 → 169, matched 168 → 186, total offers 2,381 → 2,399.
  Price corrections: OpenRun Gray $64.95 code price unconfirmed
  (code absent from the page) → live $77.95 written; Era 100 B&H
  $219.00 → $179.00; LIT Hero B&H $269.99 → $199.00. B&H Sabbath
  notice recorded on all 11 B&H rows (Add to Cart clickable).
  See DECISIONS 088, BUILD_LOG 143.

- Daily refresh 2026-11-22: 77 price moves (after KNOWN_BAD
  rebuild), 539 new quotes (mostly first quotes for the batch-7/8
  models), 251 disappeared; page-confirmed cuts OMEN 32X $839.99 →
  $362.99 and OMEN 27qs G2 $499.99 → $236.99 (both HyperX, struck-
  through list prices), Anker Prime Docking Station $299.99 →
  $239.99 and Fire TV Stick 4K Max $84.99 → $44.99 (both Target).
  Feed rows proven wrong: Bass Module 700 Macy's $961.95 (live
  $699, carried), PartyBox Club 120 Best Buy $449 (marketplace
  Wingmoon; Best Buy's own $279.95 gone), ULT Tower Max Macy's
  $998 (page OutOfStock), ThinkPad T16 Macy's $1,409.99 (Intel
  config, not the pinned AMD 21QN005XUS). Ranking unchanged at
  194, matched 211. +17 KNOWN_BAD, +1 CARRIED (Bass Module 700
  Macy's $699.00). Anker patrol: Prime 100W $69.99 → $45.99
  PreOrder on anker.com (feed still $69.99). See BUILD_LOG 148.

- Daily refresh 2026-11-21: 65 price moves (after KNOWN_BAD
  rebuild), 291 new quotes, 265 disappeared; page-confirmed
  cuts Bose Smart Ultra $999 → $629 (P.C. Richard), JBL
  PartyBox Club 120 $449 → $279.95 (Best Buy, JBL Store) and
  Logitech G915 X TKL $209.99 → $139.99 (Staples); promo-ended
  rises ULT Tower 7 $448 → $548 (Macy's) and Pixel Buds Pro 2
  $99 → $169 (Best Buy). Ranking unchanged at 151, matched 168.
  +13 KNOWN_BAD (incl. three marketplace rows at Best Buy and
  the B&H higher-config Mac rows), −1 CARRIED (HyperX Haste 2
  Wireless $59.99 was the wired model's price; wireless is
  $89.99). See BUILD_LOG 141.

- Four verified hand rows (2026-11-21): Dell S2725QC $249.99 (Best
  Buy) + HP 920 $64.99 (HP direct) + Logitech G915 X $159.99
  (Lenovo, eCoupon LOGIDEAL shown alongside price) + Samsung Music
  Frame $399.99 (Samsung direct), user-approved ("四行都加"), all
  live-browser verified minutes before the add. Ranking 148 → 151,
  matched 164 → 168. Music Frame's $299.99 feed row is a confirmed
  bad quote and clears at the next refresh via KNOWN_BAD. See
  DECISIONS 086.

- Catalog batch 6 (2026-11-20): 50 models added (450 → 500), user-approved reworked draft; 17 UPC/EAN verified, 33 pending. Two add-time UPC downgrades: TUF Gaming M4 Air (distributor + distributor, user-approved) and ZenWiFi BT10 (Best Buy spec panel did not confirm). Models only — no price rows; ranking 148 / matched 164 unchanged. See DECISIONS 085.

- Catalog batch 5 (2026-11-20): 50 models added (400 → 450),
  user-approved as drafted; 21 UPC/EAN verified, 29 pending. New
  category: routers (ASUS RT-BE58U). Both add-time weak items kept
  on fresh live evidence (Razer Nommo V2 Pro — Razer US InStock
  $449.99; Dell U3425WE — Dell.com InStock $984.99). Models only —
  no price rows; ranking 148 / matched 164 unchanged. See
  DECISIONS 084.

- Two verified hand rows (2026-11-19): Bose Smart Ultra Soundbar
  $699.00 (Sweetwater) + Sony BRAVIA Theatre Rear 8 $399.99 (Sony
  direct), user-approved ("两行都加"), both live-browser verified
  minutes before the add. Ranking 146 → 148, matched 162 → 164.
  See DECISIONS 083.

- Catalog batch 4 (2026-11-18): 50 models added (350 → 400),
  user-approved as drafted, no swaps; 23 UPC/EAN verified, 27
  pending. Add-time re-verification 23/23 clean (0 corrections,
  0 downgrades); thin cases resolved at add time (Enduro 3 UPC
  gains Botach, Inspire 3 UPC gains eWirelessGear as second
  sources). Models only — no price rows; ranking 127 / matched
  143 unchanged. See DECISIONS 081.

- Batch-4 hand rows (2026-11-18): 19 verified rows added for
  batch-4 models, user-approved ("按推荐加 19 行"), all 19 landed,
  0 held. Ranking 127 → 146, matched 143 → 162, total offers
  1,533 → 1,552. Add-time re-verification corrected one price
  (PartyBox 720 live $899.95, not probe's $899.99) and one list
  price (Enduro 3 list $799.99, not draft's $899.99); G515 / Zone
  Vibe 100 buy boxes re-confirmed at add time. See DECISIONS 082.

- Catalog batch 3 (2026-11-16): 50 models added (300 → 350),
  user-approved; 15 UPC verified, 35 pending. Echo Show 8 swapped
  out for Reserve JBL Live Flex 3; new category streaming-devices
  (Apple TV 4K). Add-time re-verification corrected 5 draft
  identifiers (G502 X LIGHTSPEED, K70 PRO TKL, K70 CORE TKL, Apple
  TV 4K 4th gen, AirTag 2nd gen) and demoted 4 to pending (HomePod
  mini 2, HomePod 2nd gen UPC, G309 UPC, Live Flex 3 UPC) — see
  DECISIONS 076.

- Batch-3 verified-unranked hand rows (2026-11-17): 13 of 14
  approved rows landed, ranking 114 → 127, matched 130 → 143.
  Bose QC Headphones 2nd Gen dropped — Abt $359.00 Add to Cart
  never verified live, Best Buy $299.00 backup confirmed
  marketplace (WackyJacky). See DECISIONS 077.

- QC 2nd Gen Crutchfield row held (2026-11-17): live
  re-verification could not be completed — no fresh copy of the
  Crutchfield page was obtainable at add time (only the
  2026-11-15 crawl, In stock + Add to cart, $359.00). Row not
  written; model stays unranked. See DECISIONS 078.

- QC 2nd Gen Crutchfield row added at live $219.00
  (2026-11-17): live browser verification ~22:49 PT (In stock +
  Add to cart, MFR # 895491-0100, Item # 018QCHG2BK) resolved
  the DECISIONS 078 hold; ranking 127 → 128, matched 143 → 144.
  Price correction: the 2026-11-15 crawl's $359.00 was already
  stale — the live page shows $219.00 with $359.00 struck
  through (Save $140.00). See DECISIONS 079.

### Fixed

- Snapshot builder (2026-11-20): 5 new known-bad rows —
  Best Buy ULT Wear $248 (the WHULT900NB-CA1W bundle with
  wireless audio adapter, sold & shipped by Focus Camera, not
  Best Buy's own standalone ULT Wear; Nordstrom $148 is the
  standalone price), Best Buy WF-1000XM6 $249.99 (the
  WF1000XM6B-IC bundle with 3-in-1 portable accessory, sold &
  shipped by Focus Camera, not Best Buy's own standalone XM6;
  the standalone is $248 at Datavision / ListenUp in the
  identified stream), HyperX Pulsefire Haste 2 Wireless $37.99
  (the White variant — HyperX's variant table shows White
  $37.99, Black $59.99) and $149.99 (the Haste 2 S, a different
  model), Uncharted Tactix 8 $1,349.99 (the 51mm Solar AB Elite
  variant; the pinned 47mm AMOLED is $1,049.99 — yesterday's
  $1,349.99 row was the wrong variant, not a price the model
  ever had). Carried row: HyperX Pulsefire Haste 2 Wireless
  Black $59.99 (HyperX variant table, fresh crawl, InStock;
  re-check next refresh). Validation: 98 price moves; snapshot
  2,194 offers, 442 models with quotes (first full 500-model
  sweep).

- Identified collector (2026-11-20): 82 offers / 71 models, 3
  skips — Silarius Buds3 FE 10-pack (bundle guard holds) and
  the 2 known 404s (Heart Rate Monitors USA vivoactive-6,
  Datavision Tab S10 FE+). ListenUp WF1000XM6 recovered from
  yesterday's HTTP 429 and collected $248. Matched-price moves:
  iMac M6 24" Expercom $1,499 → $1,429, Quest 3S Meta Store
  Official $349.99 → $296.99, Buds4 Pro Datavision $249.99 →
  $199.00, iPad mini A20 Expercom $699 → $669, Cloud III S
  Wireless HyperX $129.90 → $109.99. Site 2,345 offers, 164
  matched, 148 verified rankings (unchanged). Tests 57 pass.

- Snapshot builder (2026-11-19): 13 new known-bad rows —
  460Estore Tab S10 Lite $402 / $504 (both the 256GB variant;
  feed URL pins attribute_pa_storage=256gb, catalog pins 128GB;
  the raw title is null so the config check is blind to it),
  CDW MX Keys S $129.99 / $218.99 (MPN 920-011558 on the CDW
  page title, not the pinned Pale Grey 920-011559), Walmart
  Xbox Series X $1,039 (marketplace seller Hooray Store, live
  browser), Walmart Switch Pro Controller $69.99 (marketplace
  seller Piranha Performance, Fulfilled by Walmart, live
  browser), NFM Tab A11+ $294.99 (live page $196.99), Electronic
  Express BRAVIA Theatre Bar 9 $1,498 (live page $1,398),
  CDW Pixel Watch 4 41mm $439.99 (LTE model GA06001-US; catalog
  pins the Wi-Fi GA09958-US), Abt Lifestyle Ultra $899 (page
  $1,099; the Crutchfield / Focus Camera / QVC $899 rows were
  not page-checked and stay feed-reported), Galaxy Ring
  Samsungpartsusa $99,999 (placeholder price — it also poisoned
  the in-build median and dropped the good Heyupnow $399.99
  row; builder gap, see BUILD_LOG 135), Samsungparts $85.68
  (Galaxy Ring charging cradle, not the ring) and Walmart
  $214.44 (Size 5; catalog pins Size 9). Carried rows: NFM Tab
  A11+ $196.99 (model SM-X230NZAIXAR / UPC 198957270390 match
  the pinned Wi-Fi variant), Electronic Express BRAVIA Bar 9
  $1,398 (UPC 027242929555 matches), Walmart Switch Pro
  Controller $79.00 (Walmart's own offer on the product page;
  MPN not shown in page text — second-source check pending).
  Validation: 146 price moves; snapshot 1,639 offers, 346
  models with quotes.

- Identified collector (2026-11-19): 81 offers / 71 models, 4
  skips — Silarius Buds3 FE 10-pack (bundle guard holds),
  ListenUp WF1000XM6 HTTP 429 (rate-limit; logged, not worked
  around — yesterday's $328 row persists in the site union),
  and the 2 known 404s (Heart Rate Monitors USA vivoactive-6,
  Datavision Tab S10 FE+). Matched-price moves: Beach Camera
  Bose drops (QC Ultra 2 $449 → $399, SoundLink Max $399 →
  $339, SoundLink Plus $269 → $219, Ultra Open Earbuds 2nd Gen
  $299 → $289), Keychron drops (K2 HE / K8 HE $139.99 →
  $111.99, Q1 Max $229.99 → $203.99, K2 Max $114.99 → $86.24),
  Datavision LinkBuds Clip $198 → $159 and WF1000XM6 $298 →
  $248, Audio46 WH1000XM6 $379.99 → $349.99. Site 1,792
  offers, 162 matched, 146 verified rankings (unchanged).
  Tests 57 pass.

- Snapshot builder (2026-11-18): 13 new known-bad rows — iPad
  Pro M5 AT&T $47.23 (monthly installment; the >=3 price-sanity
  check never ran because the model had only 2 candidates),
  JBL Live Beam 3 $49.99 (single replacement earbud, not the
  full earbuds), Studio Display B&H $1,939 (tilt-&-height stand
  config; catalog pins tilt-only $1,549), Venu 4 RoadRunner
  $549.99 (page JSON-LD $449.99), ROG Azoth ASUS $162.99 (White
  BKAA32), $189.99 / $219.99 (stale feed prices for the
  rog.asus.com model page, live $249.99) and $228.99 (Azoth X, a
  different model), Keris II Ace ThinkEdu $181.99 (White variant),
  Wolverine V3 Pro Razer $199.99 and Best Buy $199.99 (8K PC
  variant RZ06-05540100-R3U1; catalog pins RZ06-05200100-R3U1),
  Boom 2 Target $91.98 (Target Plus marketplace bundle), Idea
  Tab Luna Abt $257.67 (page JSON-LD $289.99), Huntsman V3 Pro
  Electronic Express $179.99 (live page $149.99), Alarmo Walmart
  $79.99 (marketplace seller Rare Games Worldwide). Carried row:
  Dell U4025QW $1,749.99 (live-browser verified; feed $2,399.99
  was wrong). Validation: 37 price moves remain, all page-checked
  or feed corrections; snapshot 1,401 offers, 300 models with
  quotes.

- Identified collector (2026-11-18): the bundle guard now also
  checks the product title, and "pack of" joins BUNDLE_WORDS.
  Silarius had converted its Galaxy Buds3 FE listing to a 10-pack
  ($1,499.90, "Sold as a pack of 10", tag moq-pack-2026-11) while
  keeping the standalone MPN/SKU, so the old guard — handle and
  variant title only — let the pack price through as a matched
  quote. The row is now skipped (3 skips today, incl. the 2 known
  404s); the site snapshot still shows the 2026-11-17 $195.99
  Silarius row because the identified stream unions across files
  with no expiry — watch item, not a live price. Tests 56 pass.

- Snapshot builder (2026-11-18): stale Silarius Galaxy Buds3 FE
  $195.99 matched row removed. Silarius now sells only a 10-pack
  ($1,499.90), so the 11-17 single-unit row was unbuyable; the
  identified stream unions across files with no expiry, so the
  merge gains EXCLUDED_IDENTIFIED (model, merchant, normalized
  identifier) as its exclusion path — KNOWN_BAD only filters Meta
  rows. The Best Buy $125.99 replacement row is NOT added yet:
  it still needs live-browser verification (spec-panel UPC,
  sold-by, main buy box). See DECISIONS 080.

- Snapshot builder (2026-11-16): 19 new known-bad rows — 13
  wrong-variant rows (ASUS Japan ¥169,800 read as USD, Legion Go S
  32GB/1TB, Vivosmart 5 Large band, Mac mini 1TB, Studio Display
  nano-glass, Kindle Paperwhite on the base Kindle, MX Keys S
  for-Mac, door-access hardware, Old Skool N64 controller, G502 X
  wireless, two unnamed myshopify storefronts), 4 Best Buy feed rows
  proven to be marketplace sellers on their own pages (G915 X,
  Switch 2 Camera, Pulse Elite, OMEN 27QS G2), the wired HP Haste 2
  $59.99 row, and a 2-pack ULT FIELD 7 bundle. The prev-median
  sanity anchor now skips known-bad rows — the ASUS Japan row had
  poisoned Ally X's prev median and dropped the good $999.99 US
  row. New title guards: bare country-code path segment, "t" as a
  TB alias, "nano glass", "kindle paper", Logitech-only for-Mac,
  wired/wireless. Validation: rebuilding 2026-11-15 changes only
  11 rows, all correct exclusions.

- Snapshot builder (2026-11-17): 9 new known-bad rows — Target
  MDR-M1 $198 (sold by Focus Camera), Macy's DualSense Edge
  $169.99 and MDR-MV1 $328 (both "will not ship in Macy's
  packaging"), Bose SoundLink Micro 2nd Gen $79 Twilight Blue /
  $129 Sandstone / $232 2-pack set (catalog pins Black), HyperX
  Cloud III S $129.99 Black-Blue (catalog pins Black-Red),
  Macy's Lifestyle Ultra $1,798 (marketplace, 2x list), Apple
  HomePod mini 2 $129 (1st-gen MTJT3LL/A; mini 2 Midnight is
  MGHJ4AM/A, $149 confirmed). threadfellows.com blocked as a
  promo/corporate-gift channel (6-piece minimum). Validation:
  rebuilding 2026-11-16 changes 7 rows, all correct exclusions.
  First full 350-model sweep: 1,414 offers, 301 models with
  quotes, 38 price moves; site 1,536 offers, 130 matched, 114
  verified rankings. Tests 56 pass.

- Snapshot builder (2026-11-15): new variant guards in `title_matches`
  — LTE (Pixel Watch 4 / Watch9 LTE rows), Scribe and Paperwhite
  titles vs non-Scribe / non-Paperwhite models, Touch ID and numeric
  keypad vs models pinning neither — plus 27 known-bad rows, two
  non-US hosts blocked, and three color words (`matcha`, `quartz`,
  `camoflage`). Removes wrong-variant rows that had been matching
  (e.g. Best Buy Pixel Watch 4 LTE $449.99, Kindle Paperwhite $199.99
  on the base Kindle, Magic Keyboard Touch ID $149 on the no-Touch-ID
  model). Rebuilding 2026-11-14 with the new builder changes only
  those 7 rows, all correct exclusions; a first-draft Touch ID check
  that falsely dropped the numeric-keypad model's rows was caught by
  the same validation and narrowed before use.

### Added

- Nine hand-verified rows for the 11 newly verified batch-2 models
  (user-approved 2026-11-16): ULT FIELD 7 Best Buy $499.99, ULT
  FIELD 3 Best Buy $209.99, ULT FIELD 5 Best Buy $349.99, Boombox 4
  Best Buy $399.95, PartyBox 330 B&H $499.95, Apple Pencil USB-C
  B&H $79.00, Live Buds 3 B&H $99.95, Liberty 5 Pro Best Buy
  $169.99, AW2725Q Best Buy $899.99 — all in_stock, verified
  rankings 105→114, matched offers 121→130. Two rows dropped on
  price moves since the probe: Bose Smart Ultra Soundbar ($649→$999
  new) and Logitech G915 X TKL ($209.99→$229.99). Tests 56 pass.
- Second 50-model expansion batch (user-approved 2026-11-14):
  catalog 250→300 models, 11 UPC verified / 39 pending, 18 brands,
  new categories accessories / cameras / docks (DECISIONS 075,
  BUILD_LOG 121). Overlap re-verified by script (0 collisions);
  all 11 verified UPCs re-verified with a second source. Kindle
  16GB 2024 added as drafted (UPC pending, MPN B0CNV9F72P):
  ad-supported variant pinned, $149.99 confirmed as the current
  price (Aug 2026 hike from the $109.99 launch MSRP) — no Reserve
  swap. Flag re-checks: ULT FIELD 7 B&H stock conflict unresolved
  (no B&H row); ULT FIELD 5 Best Buy $349.99 InStock, Tune Beam 2
  Black JBL.com $109.95 InStock, Q5 Max Red keychron.com Available,
  AW2725DM Dell US $199.99, U4025QW Dell US $1,749.99 (MPN
  corrected to K1VW5) all confirmed. Matched offers 121 and
  verified rankings 105 unchanged (new models have no quotes yet);
  total offers 1,133. Site rebuilt (303 pages). Tests 56 pass.
- Two hand-verified rows for the Bose SoundLink Flex 2nd Gen black
  (user-approved 2026-11-14): B&H Photo $99.00 and Abt $99.00, both
  in_stock, lowest matched price $159.00→$99.00, matched offers
  119→121, rankings unchanged at 105 (BUILD_LOG 120). B&H spec
  column prints UPC 017817852470; Abt ties via MPN 887612-0100 in
  title and JSON-LD. Both are promo prices (B&H Holiday Savings $60;
  Abt manufacturer rebate to 12/27/2026). Bose's own $99 row not
  added — its page is still blocked. No identifier change.
- Two hand-verified rows for the Sony INZONE H9 white (user-approved
  2026-11-13): Crutchfield $178.00 and Sweetwater $178.00, both
  in_stock, matched offers 117→119, rankings unchanged at 105
  (BUILD_LOG 118). Model tie is MPN WHG900N/W (neither page shows a
  UPC); the catalog UPC 027242923522 was already verified
  (BUILD_LOG 116, DECISIONS 074), so no identifier change.
- Identifier-bearing quote source (DECISIONS 059): Shopify public
  product JSON (tier 1) via new `price_agent/collect_identified.py`
  + `data/shopify_handles.json` (31 pinned-variant entries), and
  hand-verified retailer spec-page rows (tier 4) for the Apple
  cluster. New identified snapshot stream
  `data/eval_snapshots_identified_YYYY-MM-DD.json`; the merge
  (`price_agent/build_site_snapshot.py`) admits an offer into the
  verified ranking only when its identifier matches the catalog
  entry's verified MPN/UPC, with matched-only supersede and a
  build-failing guard against matched offers on pending models.
  Result: 31 identified offers across 29 models, 11 matched offers
  in 11 verified rankings (AirPods Pro 3, K8 Ultra 8K, Xbox
  controller, WF-1000XM6, Buds3 FE, Quest 3, Joy-Con 2, LinkBuds
  Fit, Magic Trackpad, Xbox Series X, JBL Xtreme 4); 20 rows stayed
  suspected, all correctly (14 pending models, 6 verified models
  with non-matching identifiers). Site rebuilt (470 offers);
  home/method/coverage copy now reflects the populated rankings.
  No catalog identifier changes, no rule relaxation, no spending,
  no registrations, no Amazon.

- Shopify expansion (DECISIONS 061): 50 new pinned variants across
  44 models added to `data/shopify_handles.json` (31 → 81 entries,
  25 merchants — Expercom, Datavision, Beach Camera, Focus Camera,
  Audio46, Heart Rate Monitors USA, Contender Bicycles, Incycle,
  Recovery For Athletes, CompTechDirect, 6ave, Keychron, HyperX).
  Main sweep collected 55 offers (26 skipped on rate-limits); a
  30 s-pace retry recovered 29 more. Result: verified ranking
  11 → 53 of 200 models, 58 matched offers, 517 total offers; all
  11 prior rankings intact; identifiers unchanged (98 verified /
  102 pending). Two rulings: Shopify Collective counts as
  brand-direct when the vendor of record is the brand's own
  official store (Meta Quest 3S); 7 out-of-stock pins held, not
  ingested (the renderer shows no out-of-stock label). Process
  fix: hand-verified rows now live in a separate
  `eval_snapshots_identified_hand_*.json` file the collector never
  overwrites (the B&H AirPods Pro 3 row was rescued from git after
  a sweep overwrote it). Still unranked: PS5 consoles, Logitech
  MX / Nintendo hardware, Google Pixel Buds, Razer DeathAdder V4
  Pro, Bose QC Earbuds / QC Headphones.

- Generic retailer JSON-LD parser ruled out (DECISIONS 060): raw
  fetch of 27 retailer pages found zero JSON-LD blocks (Target
  genuinely negative — client-side data via the redsky API; B&H,
  Best Buy, Newegg, Adorama, Walmart all bot-block raw fetches),
  and a live-browser check of 22 URLs verified exactly one
  JSON-LD Product block (Walmart MX Vertical, gtin13
  097855144461, $94). No parser built: no reliable automatable
  collection route exists (curl and text-fetch both hit Walmart's
  bot-check page, the W3C validator is flaky, no public product
  JSON endpoint, the affiliate API needs a key + registration).
  The Walmart MX Vertical row is a candidate 12th verified ranking
  but is NOT counted — its identifiers match the catalog exactly,
  but the seller was never verified. Coverage unchanged: 11 of 200
  models with a verified ranking. No code, catalog, or snapshot
  changes; record only.

- M6 UPC verified + Kindle re-pinned to the US code (DECISIONS 062):
  MacBook Pro 14 M6 (MHWT4LL/A) UPC 195951080291 confirmed by three
  independent retailers (B&H Photo $1,999.00, Adorama $1,999.00,
  Micro Center $1,999.99) and upgraded to verified on user
  confirmation; identifiers 98 → 99 verified / 101 pending.
  Kindle Paperwhite 16GB (2024) re-pinned from the non-US code
  B0CFPL6CFY / UPC 840268942847 to the US code B0CFPJYX7P / UPC
  840268989538 (NFM + CamelCamelCamel agree on the UPC; Best Buy
  US, Dell US, TrustedReviews, pricehistory.app confirm the US
  code); the old non-US pin is retired, never reused. No new
  verified rankings yet (no identifier-bearing M6 or Kindle quotes
  exist); site rebuilt, 54 models with a verified ranking, 650
  offers. Test count guard updated (98 → 99) and the pending-model
  fixture switched from the M6 to the DualSense Edge; 52 tests pass.

- M6 first verified ranking (hand row, DECISIONS 059 mechanism):
  B&H Photo $1,999.00 for the MacBook Pro 14 M6 (UPC 195951080291,
  in stock, price + UPC on the same spec page, re-verified
  2026-11-07 before ingest) added to the hand-identified file.
  Verified ranking 54 → 55 of 200 models, matched offers 60 → 61.

- Target redsky API ruled out (DECISIONS 063): one plain request
  returned HTTP 435 (PerimeterX captcha, no data); Target's terms
  ban commercial collection of listings/prices and automated
  tools, and redsky's robots.txt disallows everything. No
  collector built. Opportunity cost is real — Target carries 28
  of the 42 unranked priority models (lift would have been 23–28)
  — but unattainable via this route. Target hand rows need a fresh
  compliance call and are not cleared here.

- WF-C510 + InZone H5 identifiers verified (DECISIONS 064):
  WF-C510 UPC 027242930339 (B&H spec page + Abt agree); InZone H5
  UPC 027242927919 (Datavision + Focus Camera public product JSON
  agree at $128). Both upgraded to verified on user confirmation;
  identifiers 99 → 101 verified / 99 pending. Rankings 73 → 74
  (InZone H5 gains Datavision + Focus Camera $128). WF-C510 has no
  identifier-bearing quote yet, so its ranking stays empty.

- WF-C510 first verified ranking (hand row, DECISIONS 059 mechanism):
  B&H Photo $58.00 for the Sony WF-C510 (UPC 027242930339, in stock,
  price + UPC on the same spec page, re-verified 2026-11-08 before
  ingest) added to the hand-identified file. Verified ranking
  74 → 75 of 200 models, matched offers 82 → 83.

- Coverage round 5 (Micro Center): 0 new rows — the strict same-page
  bar (price + catalog UPC + In Stock on one page) cannot be met
  through text reads at Micro Center: /product/ pages show price +
  availability but never the specs table, while quickView pages show
  the specs (UPC/MPN) but never price or stock. Split evidence
  (same product ID) exists for 6 models and is held pending a
  decision on whether it counts: Joy-Con Neon $89.99, Portal
  $249.99, Switch Neon $339.99, Xbox Elite 2 $199.99, Dell S3225QS
  $329.99, Tab S10 FE+ $699.99 (accepting them would take the
  ranking 76 → 82; a live-browser check of the specs tab is the
  alternative that keeps the bar intact). Ranking stays 76/200.

- Switch neon MPN corrected HADSKABAA → HADSKABAH (DECISIONS 065):
  UPC 045496883775 belongs to HADSKABAH per Abt, Amazon and Best
  Buy; the old HADSKABAA barcode 045496882174 is the 2017
  revision. UPC unchanged; no ranking change.

- Identified-stream merge bug fixed (DECISIONS 066): the identified
  stream now unions across files per model instead of taking the
  latest file per model. Latest-per-model had silently dropped the
  Switch 2 Micro Center hand row (the hand file's meta timestamp
  is stale, so retry3's mismatched BrandsMart row won) and the
  Edge 850 Incycle row lost to a 429 in round 2. Live-browser
  verification of the 10 Micro Center/Abt pages confirmed 7 rows
  (Joy-Con $89.99, Portal $249.99, Switch Neon $339.99, Dell
  S3225QS $329.99, Tab S10 FE+ $699.99, Switch OLED White $399.99,
  Switch 2 $499.99, all Micro Center, Tustin in stock); Xbox Elite
  2 has no Micro Center listing at all and Watch SE 3's Micro
  Center page is the Midnight variant (different UPC/MPN), so
  neither got a row. Ranking 76 → 83, matched offers 84 → 92.
  Regression test added.

- DeathAdder V4 Pro first verified ranking (hand row, DECISIONS 059
  mechanism): Abt $169.99 for the Razer DeathAdder V4 Pro Black
  (UPC 840272920718, MPN RZ01-05330100-R3U1, price + UPC + MPN on
  the product page, live-browser verified 2026-11-08). Stock
  evidence is ADD TO CART available plus Abt's search listing
  showing "In Stock"; added on user approval. Verified ranking
  83 → 84 of 200 models, matched offers 92 → 93.

- PS5 Digital 825GB corrected per DECISIONS 067 (user approved
  option B): variant MPN CFI-2015 → "CFI-2100 model group";
  UPC 711719541035 returned to pending (evidence points to the
  2020 launch CFI-1015B, not the Slim); status verified → pending.
  Model name and prices unchanged. Verified identifiers 101 → 100;
  verified ranking unchanged (model was never ranked).

- Out-of-stock annotation on offer tables (stabilization,
  DECISIONS 068): both product-page tables gained a Stock column
  ("In stock", or "Out of stock" in red bold). It surfaced two
  rows that were silently out of stock in the ranking: XM5 @ Focus
  Camera $198.00 and Xbox Series X 1TB @ ShopCGX $799.99. Counts
  unchanged; rows stay ranked, now labeled.

- Two Best Buy hand rows (live-browser verified 2026-11-08, spec
  pages carry UPC): Xbox Stereo Headset Black @ Best Buy $59.99
  (UPC 889842748031; snapshot feed price was $74.99) and Pixel
  Buds 2a Hazel @ Best Buy $129.00 (UPC 840353930506; Hazel page
  SKU 6642707). Verified ranking 84 → 86 of 200, matched offers
  93 → 95. Not added: WF-1000XM5 (marketplace seller),
  MX Master 4 graphite (no Best Buy listing found), Kindle
  Paperwhite (clean page but the "Amazon exclusive, skip" note
  needs a separate user decision).

- Price history page deferred to early December (DECISIONS 069):
  only 3 days of daily snapshots exist; the dated snapshots in git
  already are the complete record. Merged snapshot renamed to the
  rolling `data/site_snapshot.json` (was dated 2026-11-06 but
  overwritten every rebuild).

- Coverage round 4 — Abt hand rows (1 new ranking, 75 → 76):
  Logitech G Pro X Superlight 2 Black @ Abt $159.99 (UPC
  097855177797, InStock, price + UPC on the same page,
  re-verified 2026-11-08 before ingest) added to the
  hand-identified file. The other 24 models failed at Abt: mostly
  not carried or discontinued; PS5 Digital ($599.99) and
  PlayStation Portal ($249.99) are in stock and priced but their
  UPCs do not surface in the fetched page text; Switch 2 ($499.99
  InStock) fails the MPN rule (Abt's MPN is BEESKB6AA, not
  BEE-001). Switch neon evidence recorded (Abt page shows
  HADSKABAH + UPC 045496883775) — catalog pairing still open.

- Coverage round 3 (2026-11-07, BUILD_LOG 086): the 26
  verified-but-unranked models were re-checked against fresh
  B&H/Adorama pages — 0 new hand rows. The models are mostly not
  carried or discontinued at those two retailers; where in stock,
  the UPC does not surface in the page text (G Pro X Superlight 2,
  Lift). Closest near-misses: Bose QC Headphones @ Adorama $359
  (UPC confirmed, no "In Stock" wording) and Boom 2 @ B&H (UPC
  confirmed, still out of stock). Ranking stays 75/200, matched
  offers 83. No snapshot or site change.

- Coverage round 2 (Shopify + hand rows): verified ranking 55 → 73
  of 200 models, matched offers 61 → 80. Four new JustPressPlay
  pins (Switch 2 Pro Controller $89.99, Switch Pro Controller
  $79.99, Switch OLED Neon $399.99, Switch Lite Turquoise $229.99)
  and 16 hand-verified rows across 14 models (14 B&H + 2 Adorama).
  A full-sweep overwrite dropped 2 rankings while 28 pins were
  rate-limited; a 30 s-pace retry recovered all but Edge 850 @
  Incycle (still 429). No catalog identifier changes (99/101).
  Identifier evidence collected as proposals only (strongest:
  WF-C510, InZone H5).

- Phase 2 website v1 (DECISIONS 058, ROADMAP §3.2 M1.3): pure static
  site — home + search across the 200 models, one compare page per
  model, a method-and-principles page, and a coverage-and-gaps page.
  New `price_agent/build_site_snapshot.py` merges all 46 eval snapshots
  into `data/site_snapshot_2026-11-06.json` (200 models, 98 verified /
  102 pending identifiers, 448 offers, 182 models with offers); new
  `price_agent/build_site.py` renders `site/` (203 pages). Honest by
  construction: snapshot offers carry no identifier, so the verified
  ranking is empty on every product page and all offers appear only in
  a clearly labeled title-matched table; prices older than 24h are
  labeled "Needs re-check". Excluded from this build (M1.4, later):
  alert subscription, read-only API, price history, Apple showcase.

- Expansion batch 26 (DECISIONS 048, continuous expansion per
  DECISIONS 027): eval set 150 → 155 models, verified identifiers
  stay 74 (0 of 5 new identifiers verified — all pending; no UPC
  surfaced for any of the five Lenovo part numbers). New: Lenovo
  Legion Tab Gen 3 8.8-inch Gaming Tablet, Eclipse Black
  (ZAEF0068US, UPC pending — no code surfaced; $549.99 at Lenovo
  direct, InStock — the first Lenovo tablet and first Android
  gaming tablet in the set), Lenovo Tab Plus Gen 2 12.1-inch
  Tablet, Celestial White (ZAHT0078US, UPC pending — no code
  surfaced; $469.99 at Lenovo direct, $299.99 at Newegg — the
  current $469.99 supersedes the stale $269.99–$299.99 sale
  prices), Lenovo Idea Tab Pro Gen 2 13-inch Tablet, Cloud Grey
  (ZAHD0826US, UPC pending — no code surfaced; $399.99 sale vs
  $549.99 list at Lenovo direct, $527.99 at Newegg — bundle
  contents conflicted: feed says folio case + pen included,
  droidgadgets says neither), Lenovo Tab One 8.7-inch Tablet,
  Luna Grey (ZAF00008US, UPC pending — no code surfaced; $149.99
  sale vs $199.99 est. value at Lenovo direct — Best Buy's
  $99.99 is a different part, ZAF00067US, and was not used),
  Lenovo Yoga Tab Plus Gen 2 13-inch Tablet, Cosmic Blue
  (ZAHX0159US, UPC pending — no code surfaced; $799.99 sale vs
  $999.99 list at Lenovo direct — the flagship creator tablet).
  Lenovo is a new brand in the set; the Lenovo US store was
  readable again this round after being unreadable in the
  previous round. Not added: the remaining Lenovo candidates
  (Legion Tab Gen 5, Yoga Tab Gen 2, Idea Tab, Idea Tab Plus,
  Tab P12) stay list-only for later batches.
- Expansion batch 27 (DECISIONS 049, continuous expansion per
  DECISIONS 027): eval set 155 → 160 models, verified identifiers
  74 → 76 (2 of 5 new identifiers verified). New: Xbox Series X
  1TB Disc Edition, Black (RRT-00001, UPC 889842640724 —
  Micro Center + marknet agree; $799.99 at Microsoft direct,
  the Aug 1, 2026 list price — the set's first Xbox console;
  stock caveat: OutOfStock at Micro Center and ShopCGX),
  Xbox Series S 512GB All-Digital, Robot White (UPC pending —
  part numbers conflict: Micro Center EP2-10050 / UPC
  196388421343 vs eBay RRS-00001 / UPC 0889842651317; $499.99
  at Microsoft direct), Xbox Wireless Headset, 2024 refresh,
  Black (identifiers pending — no MPN/UPC surfaced; $110.99 at
  Microsoft direct, $1 above the $109.99 launch — the stale
  $99.99 feed row is the 2021-model price), Xbox Stereo
  Headset, Black (8LI-00001, UPC 889842748031 — Ubuy + eBay
  agree; $59.99 at Microsoft direct and Verizon, unchanged
  since the Sep 2021 launch), Surface Laptop, 13.8-inch
  (8th Edition), Snapdragon X2 Plus 10-core / 16GB / 512GB,
  Platinum (EP2-59028, identifiers pending — MPN single AU
  source only; $1,299.99 sale vs $1,599.99 list at Microsoft
  direct, Best Buy $1,199.99 reported — the set's first Surface
  device and first Microsoft laptop). Microsoft grows from 4 to
  9 entries. Not added: Surface Slim Pen 2 (MPN 8WV-00001 vs
  8WX-00001 conflict), Xbox Rechargeable Battery + USB-C Cable
  SXW-00001 (UPC single source), Surface Pro 11th Edition (base
  config price not pinned cleanly), Xbox Series X 2TB Galaxy
  Black (sunset Aug 2026) and Xbox Series X25 Limited Edition
  ($899.99, launches Nov 13) — all stay list-only for later
  batches.
- Expansion batch 28 (DECISIONS 050, continuous expansion per
  DECISIONS 027): eval set 160 → 165 models, verified identifiers
  76 → 80 (4 of 5 new identifiers verified). New: Garmin
  vívoactive 6, Slate with Black silicone band (010-02985-00,
  UPC 753759342807 — Petra + HeartRateMonitorsUSA agree;
  $299.99 at Garmin direct, Dell Temporarily Out of Stock —
  the set's first Garmin entry), Garmin Venu 4 45mm, Silver
  stainless steel bezel with Silver Gray silicone band
  (010-03014-01, UPC 753759342883 — Petra +
  HeartRateMonitorsUSA agree; $549.99 at Garmin direct, Dell
  $499.99 sale — the set's first Venu), Garmin Forerunner 570
  42mm, Raspberry Aluminum with Translucent Bone/Mango band
  (010-02970-02, UPC 753759349820 — Target US + Selenal.lv
  agree; $549.99 at Garmin direct and Target, In Stock — the
  set's first Forerunner), Garmin Edge 1050 cycling computer,
  device only, Black (010-02890-00, UPC 753759336288 —
  HeartRateMonitorsUSA + 6ave + Pro's Closet + SunnySports
  agree; $699.99 at Garmin direct — the set's first cycling
  computer and first entry in the new "cycling-computers"
  category; the Edge 1060 launched Oct 20, 2026 at $799.99
  but the 1050 is still sold at $699.99, not discontinued),
  Garmin fēnix 9 47mm, Titanium with Pebble Gray silicone
  band (010-04762-00, identifiers pending — MPN confirmed by
  Garmin US + Abt + RA Cycles, no UPC surfaced; $999.99 at
  Garmin direct, Abt and NFM — the set's first fēnix).
  Garmin is a new brand in the set (0 → 5 entries). Not
  added: Forerunner 970 47mm Carbon Gray DLC Titanium
  010-02969-00 ($749.99 — UPC conflicted: Amazon + Snapklik
  753759349929 vs a single eBay listing 753759349899, and the
  -01 variant is likewise conflicted; needs a dedicated
  tiebreak), Edge 1060 ($799.99, too new for UPC
  verification), Fenix 8 47mm AMOLED (superseded by the
  fēnix 9, now discounted last-gen), Instinct 3, Forerunner
  165, Edge 850 and Garmin dash cams (not yet swept) — all
  stay list-only for later batches.
- Expansion batch 29 (DECISIONS 051, continuous expansion per
  DECISIONS 027): eval set 165 → 170 models, verified identifiers
  80 → 81 (1 of 5 new identifiers verified). New: Lenovo Legion
  Tab Gen 5 8.8-inch Gaming Tablet, Eclipse Black (ZAH20126US,
  UPC 199275342448 — B&H Photo + TempDeals/edealinfo agree;
  $699.99 sale vs $899.99 list at Lenovo direct, $799.99 sale
  at B&H — the set's flagship Lenovo gaming tablet), Lenovo Yoga
  Tab Gen 2 11.1-inch Tablet, Cosmic Blue (ZAJ00250US, UPC
  pending — no code surfaced; $599.99 sale vs $729.99 list at
  Lenovo direct, pen + keyboard included — the set's mid-size
  Lenovo creator tablet), Lenovo Idea Tab 11-inch Tablet, Luna
  Grey (ZAFR0923US, UPC pending — no code surfaced for this
  part; the Amazon UPCs for ZAFR0920US/ZAFR0925US/ZAFR0928US
  are different parts and were not copied; $269.99 at Lenovo
  direct — the set's entry-level Lenovo student tablet), Lenovo
  Idea Tab Plus 12.1-inch Tablet, Cloud Grey (ZAG71084US, UPC
  pending — no code surfaced; $369.99 at Lenovo direct, $279.00
  at Newegg — the current Lenovo-direct part is the 6GB config,
  not the earlier-reported 8GB $339.99), ASUS ROG Swift OLED
  PG27UCDM 27-inch 4K 240Hz Gaming Monitor, Black
  (90LM0B30-B019B2, UPC pending — candidate 197105815193 is
  tied to the EU part, not the US part; $1,099 at ASUS eShop
  USA and Newegg — the set's 27-inch 4K Tandem QD-OLED
  flagship). Lenovo grows 5 → 9 entries, ASUS 10 → 11. Not
  added: Lenovo Tab P12 (2023 tablet — no longer sold at
  Lenovo US, effectively discontinued in the US), Lenovo Yoga
  Tab Gen 1 ZAG60266US ($659.99 — superseded by the Yoga Tab
  Gen 2), ASUS ROG Harpe Mini Core (already in the set, batch
  25 — duplicate catch), ThinkPad Universal USB-C Dock
  40AY0090US (no Lenovo US direct price; reseller prices
  $148.99–$309 conflict), Alienware AW720M (2022 mouse, Dell
  US price unconfirmed, no UPC), ASUS ROG Delta original (no
  current ASUS row) — all stay list-only for later batches.
- Expansion batch 30 (DECISIONS 052, continuous expansion per
  DECISIONS 027): eval set 170 → 175 models, verified identifiers
  81 → 84 (3 of 5 new identifiers verified). New: Samsung Galaxy
  Watch9 40mm Bluetooth, Graphite (SM-L340NZKAXAA, UPC pending —
  candidate 198957310546 is Samsung-MSRP-list-only, no second
  source; $379.99 at Samsung direct, Best Buy and Abt — the
  first Samsung wearable in the set and its current mainstream
  smartwatch), Samsung Galaxy Watch8 Classic 46mm Wi-Fi/Bluetooth,
  Black (SM-L500NZKAXAA, UPC 198957093562 — Samsung Wearables
  MSRP lists ×4 editions + eBay GTIN agree; $499.99 at Samsung
  direct and Best Buy — the still-current Classic, no Watch9
  Classic exists), Samsung Galaxy Watch Ultra2 47mm LTE, Titanium
  Silver (SM-L715UZSAXAA, UPC 198957393730 — Samsung Wearables
  MSRP list + T-Mobile URL sku agree; $699.99 at Samsung direct,
  Best Buy and Abt — the rugged flagship), Samsung Galaxy Tab S11
  11-inch 128GB Wi-Fi, Gray (SM-X730NZAAXAR, UPC pending — no
  code surfaced for the exact pinned US part; $999.99 at Samsung
  direct and Best Buy, $899.99 at Macy's — the first Samsung
  tablet in the set and its flagship 11-inch tablet), Samsung
  Galaxy Tab S10 FE 10.9-inch 128GB Wi-Fi, Gray (SM-X520NZAAXAR,
  UPC 887276992266 — Samsung tablet MSRP lists ×6 editions +
  manuals.plus mirror agree; $549.99 at Samsung direct and Best
  Buy, $529.99 at BJ's — the mid-range FE tablet). Samsung grows
  3 → 8 entries; no phones and no TVs added (new categories, out
  of scope). Not added: Galaxy Buds3 Pro (out of the Samsung US
  catalog, superseded by the Buds4 Pro), Galaxy Buds Core (not
  sold in the US — LatAm/MEA stock only), Galaxy Watch8 40mm
  (superseded by the Watch9), Tab S11 Ultra / Tab A11+ / Tab S10
  FE+ (held for later batches) — all stay list-only.
- Expansion batch 31 (DECISIONS 053, continuous expansion per
  DECISIONS 027): eval set 175 → 180 models, verified identifiers
  84 → 88 (4 of 5 new identifiers verified). New: Samsung Galaxy
  Tab S11 Ultra 14.6-inch 256GB Wi-Fi, Gray (SM-X930NZAAXAR, UPC
  pending — candidate 198957230080 is Samsung-MSRP-list-only, no
  second source; $1,299.99 at Samsung direct and Best Buy,
  $1,320.99 out of stock at Quill — the flagship 14.6-inch
  tablet), Samsung Galaxy Tab A11+ 11-inch 128GB Wi-Fi, Gray
  (SM-X230NZAIXAR, UPC 198957270390 — Samsung tablet MSRP lists
  ×2 editions + eBay agree; $299.99 at Samsung direct, Best Buy
  and Walmart — the entry-level 11-inch tablet), Samsung Galaxy
  Tab S10 FE+ 13.1-inch 128GB Wi-Fi, Gray (SM-X620NZAAXAR, UPC
  887276992563 — Samsung tablet MSRP lists ×7 editions +
  manuals.plus mirror agree; $699.99 at Samsung direct, Best Buy
  and bkstr — the big-screen FE tablet), Garmin Forerunner 165
  43mm, Black/Slate Gray, non-Music (010-02863-20, UPC
  753759326593 — Snapklik + Cycle Superstore + Evolution Bikes
  agree; $249.99 at Garmin direct, Crutchfield and Running
  Warehouse — Garmin's entry-level AMOLED running watch), Garmin
  Edge 850 (010-03023-00, UPC 753759356644 —
  HeartRateMonitorsUSA + The Pro's Closet agree; $599.99 at
  Garmin direct, Best Buy and BikeTiresDirect — the compact
  mid-tier Edge). Samsung grows 8 → 11 entries, Garmin 5 → 7.
  Not added: Galaxy Buds3 base, Tab S9 FE and Tab A9+ (all three
  Samsung US buy pages now redirect to their successors — out of
  the current catalog), Galaxy Buds3 Pro and Buds Core (still
  out / not sold in the US), Galaxy Watch8 40mm (superseded),
  Garmin Instinct 3 (held for a later batch) — all stay
  list-only.
- Expansion batch 35 (DECISIONS 057, continuous expansion per
  DECISIONS 027) — FINAL batch of the 175 → 200 leg: eval set
  195 → 200 models, verified identifiers 97 → 98 (1 of 5 new
  identifiers verified). New: JBL Xtreme 4, Black
  (JBLXTREME4BLKAM, UPC 050036398190 — Amazon US + Ubuy agree,
  GTIN 11200130008129 on both, Best Buy US confirms the MPN;
  $379.95 list / $309.95 sale at JBL direct, $379.99 at Target
  and Rock & Soul — JBL's mainstream large portable speaker
  beside the set's Flip 7 and Charge 6; the feed's Best Buy
  $299.99 row was sold by Simple Cell, Inc, a marketplace seller,
  and was excluded), Razer Basilisk V3 Pro 35K, Black
  (RZ01-05240100-R3U1, identifiers pending — no US UPC found,
  EU EAN 8886419334606 not used; $159.99 at Razer direct,
  $159.99 / $99.99 sale at Macy's, $167.99 at CDW, $127.00 at
  ShopMyExchange — Razer's ergonomic flagship mouse beside the
  set's Viper V4 Pro and DeathAdder V4 Pro), Garmin Forerunner
  265, Black — Black Bezel and Case with Black/Powder Gray
  Silicone Band, 46mm (010-02810-00, identifiers pending — no UPC
  found for the -00 suffix, 753759313715 belongs to the -10
  suffix; $449.99 at Abt, Kohl's, BikeTiresDirect, BuyDig and
  Sportsman's — Garmin's mainstream 46mm AMOLED running watch
  beside the set's Venu 3/4, Forerunner 570 and fēnix 9), Corsair
  K70 CORE RGB, Black, no palm rest (CH-910971E-NA, identifiers
  pending — no UPC found, the palm-rest variant's 840006665762
  not used; $99.99 list / $79.99 sale at Corsair direct, the only
  clean quote — the feed's Newegg $99.99 / $79.99 row is the
  Steel Gray and was excluded as the wrong color — Corsair's
  mainstream full-size wired keyboard beside the set's K65 Plus
  Wireless), ASUS ROG Keris II Ace, Black (90MP03N0-BMAA00,
  identifiers pending — no US UPC found, EU BMUA00 EAN
  4711387394571 not used; $109.99 sale at ASUS eShop US,
  $159.99 list / $118.99 sale at MicroCenter — the retry of the
  batch 34 hold, whose reason is gone now that a clean
  ASUS-direct Black row exists; the ultralight 54 g ergonomic
  mouse beside the set's ROG Gladius IV Ace and Harpe Mini Core).
  JBL grows 6 → 7 entries, Razer 6 → 7, Garmin 9 → 10, Corsair
  5 → 6, ASUS 12 → 13. The eval set reaches exactly 200 models —
  the target set by DECISIONS 027 — and expansion stops here.
  Not added: Anker Soundcore Boom 2 Plus Black (no clean
  single-color US row pinned), Microsoft Bluetooth Ergonomic
  Mouse and Dell UltraSharp U3425WE (carried over, still messy /
  bundle-only) — all stay list-only.
- Expansion batch 34 (DECISIONS 056, continuous expansion per
  DECISIONS 027): eval set 190 → 195 models, verified identifiers
  94 → 97 (3 of 5 new identifiers verified). New: JBL Charge 6,
  Black (JBLCHARGE6BLKAM, identifiers pending — candidate UPC
  050036407441 is Amazon US + Canex CA, needs a second US
  non-Amazon source; $199.95 list / $149.95 Early Black Friday
  sale at JBL direct, T-Mobile and Dell, $149.95 at Sweetwater
  and Crutchfield — JBL's mainstream portable speaker with a
  built-in powerbank; the Best Buy $149.95 row was sold by
  Electronic Express, a marketplace seller, and was excluded),
  Razer DeathAdder V4 Pro, Black (RZ01-05330100-R3U1, UPC
  840272920718 — Amazon US + Layup agree, Best Buy US confirms
  the MPN; $169.99 at Razer direct, Newegg, Abt and Best Buy,
  $166.99 at NFM — Razer's ergonomic esports flagship beside the
  set's Viper V4 Pro), Anker Soundcore Boom 2, Phantom Black
  (UPC 194644188276 — B&H + Romanian importer label agree; MPN
  not recorded, B&H states A3138011 while Target US states
  A3138012; $129.99 at soundcore direct — page-read fresh,
  superseding the feed's stale $139.99 anker.com rows — $99.99
  sale at Target, $139.99 at Newegg — the first Anker/Soundcore
  speaker in the set), Garmin Venu 3, Black — Slate Stainless
  Steel Bezel (010-02784-01, UPC 753759314743 — Petra US
  distributor + PB Tech NZ + HeartRateMonitorsUSA table agree;
  $449.99 at Kohl's, Best Buy and Cabela's, $449.99 list /
  $299.99 Dell sale — the previous-generation 45mm AMOLED health
  watch beside the set's Venu 4), Keychron Q1 Max, Carbon Black
  / Gateron Jupiter Brown (Q1M-M3, identifiers pending — barcode
  4895248870609 is Keychron-store-only, no second source; $229.99
  at Keychron direct and Best Buy — the retry of the batch 33
  hold, whose reason is gone now that Keychron-direct + Best Buy
  rows exist). JBL grows 5 → 6 entries, Razer 5 → 6, Anker
  6 → 7, Garmin 8 → 9, Keychron 8 → 9. Not added: ASUS ROG
  Keris II Ace Black (no clean brand_direct Black row), Samsung
  Galaxy Buds Core (Latin American stock and marketplace rows
  only, no clean US row), Keychron K3 Max (no feed row at all),
  Corsair HS80 MAX Black (no Black variant exists — White and
  Steel Gray only), Microsoft Bluetooth Ergonomic Mouse and Dell
  UltraSharp U3425WE (carried over from batch 33, still messy /
  bundle-only) — all stay list-only.
- Expansion batch 33 (DECISIONS 055, continuous expansion per
  DECISIONS 027): eval set 185 → 190 models, verified identifiers
  91 → 94 (3 of 5 new identifiers verified). New: Bose SoundLink
  Max, Black (883848-0100, UPC 017817848817 — Adorama spec table
  + Layup agree; $399.00 at Bose direct on sale $329.00, Adorama
  and Abt — the largest Bose portable speaker in the set), Bose
  QuietComfort Headphones (2023), Black (884367-0100, UPC
  017817848961 — Best Buy specs + Reverb + BuyAdvanced GTIN
  agree; $359.00 list, $169.00 Black Friday sale at Bose direct,
  $359.00 at Crutchfield — the standard QC line beside the set's
  QC Ultra 2nd Gen; the Best Buy $225.00 marketplace row was
  excluded), Keychron K2 Max, Black / RGB Backlight Aluminum
  Frame / Keychron Super Banana (K2M-C4, identifiers pending —
  barcode 4895248880271 is Keychron-store-only, no second source;
  $114.99 at Keychron direct, available — the 75% QMK wireless
  board; single quote this round, no second US retailer row for
  the exact variant), ASUS ProArt Display PA279CRV (UPC
  195553951531 / MPN PA279CRV — B&H + EPA ENERGY STAR + EPEAT
  agree; $429.00 at ASUS eShop, B&H and ASUS direct — the retry
  of the batch 32 hold, whose reason is gone now that
  ASUS-direct rows exist; the first ProArt monitor in the set),
  HyperX Cloud III Gaming Headset, Black (727A8AA, identifiers
  pending — candidate UPC 197029008220 is Amazon-lineage only,
  same call as the set's Black-Red Cloud III; $99.99 at HP
  direct, $69.99 Holiday Deal at Best Buy — the all-Black
  colorway of the set's Black-Red Cloud III). Bose grows 6 → 8
  entries, Keychron 7 → 8, ASUS 11 → 12, HyperX 6 → 7. Not
  added: Microsoft Bluetooth Ergonomic Mouse (feed messy after
  Microsoft's accessories exit — Incase rows, a Peach $107.98
  Microsoft row, no clean Black US row to pin), Dell UltraSharp
  34 Curved U3425WE (bundle rows only, no clean standalone
  Dell-direct row), Keychron K3 Max and Q1 Max (no clean feed
  rows) — all stay list-only.
- Expansion batch 32 (DECISIONS 054, continuous expansion per
  DECISIONS 027): eval set 180 → 185 models, verified identifiers
  88 → 91 (3 of 5 new identifiers verified). New: Garmin Instinct
  3 AMOLED 45mm, Black with Black Band (010-02936-00, UPC
  753759339487 — distributor feed row + DID Electrical EAN agree;
  $349.99 at Garmin direct, $332.99 in stock at Abt — the held
  Garmin wearable from batch 31), Bose SoundLink Flex (2nd Gen),
  Black (887612-0100, UPC 017817852470 — B&H + Volza import
  records agree; $159.00 at Bose direct, Abt and B&H — the first
  Bose speaker in the set), Bose SoundLink Plus, Black
  (894040-0100, UPC 017817857932 — B&H + manuals.plus agree;
  $269.00 at Bose direct, $179.00 in stock at B&H and Abt on a
  rebate ending Nov 8 — the new mid-tier speaker, launched Jun
  2025), Keychron K2 HE Special Edition, Black, Nebula Switch V1
  (K2H-F1, identifiers pending — EAN conflict: Keychron store
  JSON 4895248889175 vs B&H 4895248889199, no tiebreak; $139.99
  at Keychron direct, available — the 75% Hall Effect board, a
  2025 CES Innovation Award winner), Dell UltraSharp 27 4K
  Thunderbolt Hub Monitor U2725QE (MPN 95WRG, UPC pending —
  candidate 884116484578 is B&H-only; $849.99 at Dell direct,
  $649.99 at B&H and Adorama — the 27-inch sibling of the set's
  U3225QE). Garmin grows 7 → 8 entries, Bose 4 → 6, Keychron
  6 → 7, Dell 4 → 5. Not added: Garmin Dash Cam 67W (verified on
  its own terms — Garmin direct $259.99, UPC 753759269395 — but
  a dash cam is a camera and DECISIONS 016 defers cameras to the
  category-expansion phase, so no new category is opened
  mid-Phase-1), ASUS ProArt Display PA279CRV (no ASUS-direct
  feed row, street rows thin) — both stay list-only.
- Expansion batch 25 (DECISIONS 047, continuous expansion per
  DECISIONS 027): eval set 145 → 150 models, verified identifiers
  stay 74 (0 of 5 new identifiers verified — all pending). New:
  ASUS ROG Swift OLED PG32UCWM 32-inch 4K 240Hz Gaming Monitor,
  Black (90LM0DN0-B019B1, UPC pending — code 199291571570 is
  B&H-only; $1,399.00 at ASUS direct and B&H, $1,399.99 at
  Newegg — ASUS's 32-inch Tandem RGB OLED flagship monitor, the
  second ASUS monitor in the set), ASUS ROG Swift OLED PG27AQDPR
  27-inch QHD 500Hz Gaming Monitor, Black (UPC pending — no code
  surfaced; $729.00 sale vs $899.00 list at ASUS direct, $999.99
  at Best Buy — ASUS's 500Hz QD-OLED monitor, the third ASUS
  monitor in the set; temporarily out of stock at ASUS direct),
  ASUS ROG Delta USB-C Gaming Headset, Black (90YH01D1-B2UA00,
  UPC pending — no US code surfaced; $149.99 at ASUS direct,
  $102.78 at Newegg — the original 2018 ESS Quad-DAC ROG
  headset, the second ASUS headset in the set; out of stock at
  ASUS direct), ASUS ROG Harpe Mini Core Gaming Mouse, Black
  (90MP04D0-BMAA02, UPC pending — code 199291014046 is B&H-only;
  $44.99 at ASUS direct, $29.99 at B&H, $32.00 at Newegg — the
  52 g value wired mouse, the second ASUS mouse in the set),
  ASUS ROG Pelta Gaming Headset, Black (90YH0410-BHAA00, UPC
  pending — the only code found, 199291069725, is for the
  non-US White part; $104.99 sale vs $129.99 list at ASUS direct
  — the tri-mode wireless headset, the third ASUS headset in the
  set). Not added: the remaining ASUS held candidates stay
  list-only for later batches.

- Expansion batch 24 (DECISIONS 046, continuous expansion per
  DECISIONS 027): eval set 140 → 145 models, verified identifiers
  73 → 74 (1 of 5 new identifiers verified). New: Dell 27 Plus 4K
  Monitor S2725QS, Ash White (T4CNF, UPC pending — code
  884116485117 is Amazon-only; $299.99 at Dell direct, $299.99 at
  Newegg, $284.99 at ThinkEdu — Dell's mainstream 27-inch 4K 120
  Hz monitor, the second Dell monitor in the set), Dell UltraSharp
  32 4K Thunderbolt Hub Monitor U3225QE, Silver (3PVPJ, UPC
  884116484561 verified — B&H Photo + CompTechDirect agree;
  $1,029.99 at Dell direct, $799.99 at Target, $799.00 at Adorama,
  $949.99 at CDW — Dell's flagship 32-inch 4K IPS Black hub
  monitor, the first UltraSharp in the set), Alienware 32 Curved
  Gaming Monitor AW3225DM, Dark Blue (VX89X, UPC pending — only
  the Icecat EAN 5397184962725; $249.99 sale at Dell direct,
  $319.99 at Best Buy — Alienware's budget 32-inch curved QHD
  gaming monitor, the second Alienware monitor in the set),
  Alienware Tri-Mode Wireless Gaming Keyboard AW920K, Dark Side of
  the Moon (6R87M, UPC pending — the only code found, 884116448686,
  is Icecat-only for the Lunar Light colorway; $159.99 at Dell
  direct — Alienware's first tri-mode wireless keyboard, the second
  Alienware keyboard in the set), Dell Pro 7 Webcam 4K WB726, Black
  (G4MYM, UPC pending — only the Icecat EAN 5397321028925 for the
  EMEA part; $199.99 at Dell direct — Dell's flagship AI webcam,
  the first webcam in the set — new category "webcams"). Not added:
  all Dell laptops and desktops (configurable, no retailer-pinned
  base configuration — DECISIONS 015); the remaining Dell held
  candidates stay list-only for later batches.

- Expansion batch 23 (DECISIONS 045, continuous expansion per
  DECISIONS 027): eval set 135 → 140 models, verified identifiers
  stay 73 (0 of 5 new identifiers verified — all pending). New:
  ASUS ROG Swift OLED PG27UCWM 27-inch 4K 240Hz Gaming Monitor,
  Black (UPC pending — code 199291335226 is B&H-only; $1,199.00 at
  ROG US and B&H, temporarily out of stock / coming soon — ASUS's
  flagship Tandem RGB OLED monitor, the first ASUS monitor in the
  set), ASUS ROG Delta II Wireless Gaming Headset, Black
  (90YH03W0-BHAA03, UPC pending — the UK EAN 4711387604847 was not
  carried across regions; $185.99 InStock at ASUS eShop USA,
  $199.99 at Target — ASUS's flagship tri-mode headset, the first
  ASUS headset in the set), ASUS ROG Gladius IV Ace Wireless
  Gaming Mouse, Black (P729 ROG GLADIUS IV ACE/BLK, UPC pending —
  no MPN/UPC surfaced; $169.99 InStock at Best Buy — ASUS's
  flagship 8K esports mouse, the first ASUS mouse in the set),
  ASUS ROG Azoth 96 HE Wireless Gaming Keyboard, Black
  (90MP040H-BKAA20, UPC pending — code 199291008571 is
  Amazon-only; $359.99 InStock at ASUS eShop USA, $339.99 sale at
  Target — ASUS's flagship Hall-effect keyboard, the first ASUS
  keyboard in the set), ASUS ROG Cetra Open Wireless Gaming
  Earbuds, Black (90YH0450-BTAA00, UPC pending — PBTech/LittleBit
  code 199291232747 conflicts with Amazon's 199291232754, neither
  recorded; $229.99 at ASUS eShop USA and Best Buy — ASUS's
  flagship open-ear gaming earbuds, the first ASUS earbuds in the
  set). ASUS is a new brand in the set; no new category enters.
  Not added: all ASUS laptops and desktops (configurable, no
  retailer-pinned base configuration — DECISIONS 015), limited
  20th-anniversary editions, and the remaining ASUS candidates,
  which stay list-only for later batches.

- Expansion batch 22 (DECISIONS 044, continuous expansion per
  DECISIONS 027): eval set 130 → 135 models, verified identifiers
  72 → 73 (1 of 5 new identifiers verified). New: HP OMEN 27k UHD
  144Hz Gaming Monitor, Black (780G8AA#ABA, UPC pending — the HP
  datasheet lists no (ABA) UPC, only (ABB) 197029615961 and (ABU)
  197029615992; $370.32 at HP direct — HP's mainstream 4K 144 Hz
  gaming monitor, the first HP 4K monitor in the set), HyperX OMEN
  OLED 27q QHD 240Hz Gaming Monitor, Black (CH0R2AA#ABA, UPC
  pending — HP datasheet code 199642944442 conflicts with
  Amazon's 199642944428, neither recorded; $399.99 sale at HP
  direct, $379.99 at Best Buy — HyperX's mainstream QD-OLED
  monitor, the first OLED monitor in the set), HyperX Cloud III S
  Wireless Gaming Headset, Black-Red (A59Z0AA, UPC 198415435569
  verified — PBTech retailer listing + trippodo spec database
  agree; $179.99 at HP direct, $129.99 at Best Buy and Target —
  HyperX's flagship wireless headset, the first HyperX wireless
  headset in the set), HyperX Pulsefire Haste 2 Pro 4K Wireless
  Gaming Mouse, Slate Grey (A1KY5AA, UPC pending — code
  198122802432 is Currys UK only; $119.99 at HP direct, $99.99 at
  Best Buy — HyperX's first true-4kHz mouse, the first HyperX
  mouse in the set), HyperX QuadCast 2 S USB Microphone, Black
  (9A273AA, UPC pending — code 197961186741 is HP-manual-only,
  all other sources are Amazon; $149.99 sale at HP direct —
  HyperX's flagship USB streaming mic, the first microphone in
  the set — new category "microphones", decided explicitly in
  DECISIONS 044). Not added: all OMEN / Victus / HP laptops and
  OMEN 35L desktops (configurable, no retailer-pinned base
  configuration — DECISIONS 015) and all HyperX bundles (bundles,
  not standalone lines); the remaining HP candidates stay
  list-only for later batches.

- Expansion batch 21 (DECISIONS 043, continuous expansion per
  DECISIONS 027): eval set 125 → 130 models, verified identifiers
  71 → 72 (1 of 5 new identifiers verified). New: HP OMEN 27s FHD
  240Hz Gaming Monitor, Black (780G5AA#ABA, UPC pending — the US
  (ABA) code 197029615442 is HP-datasheet-only; $389.99 at HP
  direct, $309 at Newegg — HP's mainstream 240 Hz FHD gaming
  monitor, the first HP monitor in the set), HyperX Cloud III
  Gaming Headset, Black-Red (727A9AA, UPC pending — the only UPC
  found, 197029008237, is Amazon-only; $99.99 at HP direct,
  $104.59 at Staples — HyperX's mainstream wired headset, the
  first HyperX headset in the set; the sweep's 4P5M0AA MPN was a
  bundle/upsell code and was not used), HP 920 Ergonomic Vertical
  Mouse, Black (6H1A4AA#ABA, UPC 197029640277 verified — HP
  datasheet + eBay US product catalog agree; $68.99 sale at HP
  direct, $68.99 at Best Buy — HP's ergonomic vertical mouse, the
  first HP mouse in the set), HP OMEN 27q G2 QHD 180Hz Gaming
  Monitor, Black (AV4H6AA#ABA, UPC pending — the HP datasheet
  lists no (ABA) UPC; $203.99 sale at HP direct, $218.99 at
  Newegg — HP's mainstream 180 Hz QHD gaming monitor, the first
  HP QHD monitor in the set), HyperX Alloy Rise 75 Mechanical
  Gaming Keyboard, Black, US Layout, HyperX Red - Linear, wired
  (7G7A4AA#ABA, UPC pending — the US (ABA) code 197192334096 is
  HP-leaflet-only; $84.99 sale at HyperX direct, $84.99 at Best
  Buy and Target — HyperX's flagship customizable 75% board, the
  first HyperX keyboard in the set). Not added: all OMEN / Victus
  / HP laptops and OMEN 35L desktops (configurable, no
  retailer-pinned base configuration — DECISIONS 015) and all
  HyperX bundles (bundles, not standalone lines); the remaining HP
  candidates stay list-only for later batches.

- Expansion batch 20 (DECISIONS 042, continuous expansion per
  DECISIONS 027): eval set 120 → 125 models (the 125-model
  milestone), verified identifiers 69 → 71 (2 of 5 new identifiers
  verified). New: Dell 32 Plus 4K Monitor S3225QS, Ash White
  (F06FR, UPC 884116485131 verified — Icecat datasheet + eBay US
  product catalog agree; $329.99 sale at Dell direct, $379.99 at
  Best Buy, $399.99 at Micro Center — Dell's current mainstream
  32-inch 4K monitor, the first Dell monitor in the set),
  Alienware 27 240Hz QD-OLED Gaming Monitor AW2726DM, Black (JW05F,
  UPC pending — only the EU EAN 5397321030553 on a single Icecat
  datasheet; $319.99 sale at Dell direct, $349.99 at Best Buy —
  Alienware's current budget QD-OLED monitor, the first Alienware
  monitor in the set), Alienware Pro Wireless Gaming Mouse, Dark
  Side of the Moon (PRO-MS-G-DEAM, UPC 884116464914 verified —
  Icecat datasheet + axitech.be Black listing agree; $129.99 sale
  at Dell direct, $160.99 at Newegg — Alienware's flagship pro
  mouse), Alienware Pro Wireless Gaming Keyboard, Dark Side of the
  Moon (WR47C, UPC pending — the only UPC found, 884116464853,
  belongs to the Lunar Light board; $174.99 sale at Dell direct,
  $294.99 at Newegg — Alienware's flagship pro keyboard),
  Alienware Pro Wireless Gaming Headset, Dark Side of the Moon
  (UPC pending — 884116469728 on manuals.plus alone, 884116469759
  is the Lunar Light code; $174.99 sale at Dell direct, $199.99 at
  Best Buy — Alienware's flagship pro headset). Not added: all Dell
  laptops and desktops (configurable, no retailer-pinned base
  configuration — DECISIONS 015; Alienware 16 Aurora featured
  config also Sold Out); the remaining Dell/Alienware candidates
  stay list-only for later batches. All five sale prices should be
  re-checked after the Early Black Friday event ends Nov 8.
- Expansion batch 19 (DECISIONS 041, continuous expansion per
  DECISIONS 027): eval set 115 → 120 models, verified identifiers
  stay 69 (all 5 new Corsair identifiers stay pending on
  single-source-only or no-source codes). New: Corsair M65 RGB
  Ultra, Black, wired (CH-9309411-NA2, UPC pending — 840006657613
  on the Micro Center feed row only; the original CH-9309411-NA
  SKU is Discontinued; $59.99 at Corsair direct and Micro Center,
  $84.99 at CDW — Corsair's flagship wired FPS mouse, the first
  Corsair entry in the set), Corsair K65 Plus Wireless, Midnight
  Grey, MLX Red linear (CH-91D401L-NA, UPC pending — no UPC
  surfaced anywhere; $159.99 at Corsair direct and Best Buy — a
  $129.99 crawl is treated as a lapsed sale; Corsair's current 75%
  wireless keyboard), Corsair Virtuoso Max Wireless, Carbon
  (CA-9011372-WW, UPC pending — 840440484615 on manuals.plus +
  eBay + Amazon only, no retailer or manufacturer listing states
  it; $249.99 at Corsair direct and Best Buy, a holiday sale price
  vs the $299.99 list — Corsair's flagship wireless headset),
  Corsair FRAME 4000D RS ARGB, Black (CC-9011296-WW, UPC pending —
  840440487715 on Amazon.in only; $119.99 at Corsair direct,
  $114.99 at Newegg — suspected, the feed title reads 'Non-LED' —
  the first PC case in the set), Corsair iCUE LINK Titan II 360 RX
  RGB, Black (CW-9061037-WW, UPC pending — GTIN 840440419464 on
  Scan UK only; $179.99 at Corsair direct, Best Buy and Newegg —
  Corsair's current flagship 360 mm AIO, the first CPU cooler in
  the set). Not added: K70 MAX and RM850x (Discontinued); XENEON
  27QHD240 OLED (direct OutOfStock); WARTHOG case (pre-order
  only); Vengeance RGB DDR5 32GB 6000 CL30 (volatile pricing);
  M65 RGB Ultra Wireless and HS80 Max Wireless (list-only for
  later batches). No controller pick — Corsair sells no
  first-party controller on corsair.com US.
- Expansion batch 18 (DECISIONS 040, continuous expansion per
  DECISIONS 027): eval set 110 → 115 models, verified identifiers
  stay 69 (all 5 new Razer identifiers stay pending on
  single-source-only or no-source codes). New: Razer Viper V4 Pro,
  Black (RZ01-05630100-R3U1, UPC pending — no US UPC surfaced;
  the EU EAN 8887910085134 belongs to the R3G1 variant and was not
  copied; $159.99 at Razer direct and Best Buy, $156.99 at NFM —
  Razer's current flagship symmetrical esports mouse, the first
  Razer entry in the set), Razer BlackWidow V4 Pro, Green switches,
  Black (RZ03-04680200-R3U1, UPC pending — 840272903315 on the B&H
  page only; $229.99 at Razer direct, $199.99 at B&H, $267.93 at
  Staples — Razer's flagship full-size keyboard), Razer BlackShark
  V3 Pro, PC version, Black (RZ04-05400100-R3U1, UPC pending —
  840272919484 on Amazon listings only; $249.99 at Razer direct,
  Best Buy and Electronic Express — Razer's flagship esports
  headset), Razer Wolverine V3 Pro, Black (RZ06-05200100-R3U1, UPC
  pending — no UPC surfaced anywhere; $199.99 at Razer direct,
  $169.99 at Best Buy, $166.99 at NFM — Razer's flagship Xbox/PC
  controller), Razer Kraken V4 Pro, Black (RZ04-05160100-R3U1, UPC
  pending — PBTech's 840272909980 is listed against the R3M1
  variant; $399.99 at Razer direct, $299.99 at Best Buy and Beach
  Camera — Razer's flagship haptic lifestyle headset). Not added:
  DeathAdder V4 Pro and Basilisk V4 Pro (both $169.99, list-only
  for later batches); Blade laptops (configurable — no single
  retailer-pinned base config, DECISIONS 015).
- Expansion batch 17 (DECISIONS 039, continuous expansion per
  DECISIONS 027): eval set 105 → 110 models, verified identifiers
  68 → 69 (the Flip 7 Black is verified; the other 4 new
  identifiers stay pending on single-source-only or no-source
  codes). New: JBL Flip 7, Black (JBLFLIP7BLKAM, UPC 050036407342
  verified — JBL/Harman Salsify syndication catalog + eBay
  listing agree; $129.95 sale at JBL direct, $129.99 at Target —
  the first JBL entry and the first portable Bluetooth speaker in
  the set), JBL Tour One M3 Smart Tx, Black (JBLTOM3AVIBLKAM, UPC
  pending — 050036414029 on snapklik + tanotis aggregators only;
  $449.95 at JBL direct, Abt and Best Buy — the $199.95 sale has
  ended; JBL's flagship over-ear ANC headphones, the first JBL
  headphones in the set), JBL Tour Pro 3, Black
  (JBLTOURPRO3BLKAM, UPC pending — 050036402392 on Amazon
  listings only; $329.95 at JBL direct, Crutchfield and Abt —
  JBL's flagship true-wireless earbuds, the first JBL earbuds in
  the set), JBL Bar 1300XMK2, Black (JBLBAR1300XM2BLKAM, UPC
  pending — 050036414869 on Amazon + an eBay refurbished listing
  + Target Plus partner data only; $1,699.95 at JBL direct, Best
  Buy and Abt, $1,199.95 sale at Macy's — the first soundbar in
  the set; the US XMK2 with a 12-inch sub is a different regional
  variant from the non-US 1300MK2), JBL PartyBox Stage 320,
  Black (JBLPBSTAGE320AM, UPC pending — no UPC surfaced
  anywhere; $569.95 at JBL direct, $629.95/$629.99 at Best Buy
  and Target — the first party speaker in the set). Not added:
  the PartyBox 330 (new 2026 successor — US price conflicting,
  $499.95 vs $630, revisit next sweep).

- Expansion batch 16 (DECISIONS 038, continuous expansion per
  DECISIONS 027): eval set 100 → 105 models, verified identifiers
  stay 68 (all 5 new identifiers pending on single-source-only or
  no-source codes). New: Anker MagGo 2 Pro Magnetic Power Bank
  (10K, Qi2 25W, Active Cooling), Phantom Gray (A110R, UPC pending
  — no UPC surfaced anywhere; $109.99 at Anker direct and Newegg
  — Anker's flagship magnetic power bank, the first magnetic power
  bank in the set), Anker Prime Power Bank (26K, 300W), Black
  (A110A, UPC pending — no US UPC on any retailer spec page;
  $199.99 sale at Anker direct, $229.99 at Best Buy — Anker's
  flagship laptop power bank, the first high-capacity power bank in
  the set), Anker Desktop USB-C Hub, 10-in-1 Dual 4K (A210C, UPC
  pending — 194644340506 only on pickoryx, which mirrors the Amazon
  ASIN listing; $79.99 sale at Anker direct — the first USB-C hub in
  the set), Anker Prime Wireless Car Charger (MagGo, AirCool, Pad)
  (A2933, UPC pending — no UPC surfaced anywhere; $89.99 at Anker
  direct and Target — the first car-mount charger in the set; the
  anker.com feed row saying $135 is stale, the live page says
  $89.99), Anker Nano Charger (70W, 3 Ports), Black Stone (B121A,
  UPC pending — 194644241247 for Black on Amazon listings only;
  $39.99 at Anker direct, Newegg and Impulse Cameras — Anker's
  compact 3-port 70W GaN charger; the Anker page says B121A while
  Notebookcheck/Amazon say A121A, the Anker page takes precedence).
  Not added: the Nano Charger (45W, Smart Display, A121D) — two
  different US pages ($34.99 PreOrder vs $39.99 InStock) with no
  color-to-variant mapping stated, so no color can be pinned cleanly;
  the Nano 70W replaces it as this batch's charger pick.

- Expansion batch 15 (DECISIONS 037, continuous expansion per
  DECISIONS 027): eval set 96 → 100 models, verified identifiers
  stay 68 (all 4 new identifiers pending on single-source-only or
  no-source codes). New: Apple Studio Display XDR, Standard glass,
  Tilt- and height-adjustable stand (MFEL4LL/A, UPC pending — the
  B&H UPC 195950527650 belongs to the VESA MFEN4LL/A and was not
  copied; $3,299 confirmed current at Apple direct, Best Buy and
  Abt — the separate mini-LED 120Hz XDR line vs the non-XDR Studio
  Display 2026), Sony MDR-M1, Black (MDRM1, UPC pending —
  027242930612 on the B&H spec page only; $268 at B&H and
  Sweetwater, $269.99 at Vintage King — Sony's modern pro reference
  closed monitor line vs the 1991 MDR-7506), Sony MDR-MV1, Black
  (MDRMV1, UPC pending — 027242926585 in an eBay listing only;
  $339.99 matched no US price, the MSRP is $419.99 and the street
  price is $418–$419.99 at Sweetwater, Macy's, SoundPure, Unique
  Photo and Impulse Cameras — the open-back reference monitor
  sibling of the M1), Keychron B39, 96% Alice, Deep Black (B39-K9,
  UPC pending — SKU on the Keychron page only; $54.99 confirmed
  current at Keychron direct, the only seller — the larger 96%
  sibling of the 75% B40). Sony INZONE H7 was NOT added: it is
  discontinued by Sony and only ListenUp still lists it ($228.00);
  the "~$349.99 launch price" was wrong (it launched in 2022 at
  $229.99 US). New snapshot
  `data/eval_snapshots_batch15_2026-11-06.json` holds 17 quotes
  across the 4 models (Studio Display XDR: 5, MDR-M1: 6, MDR-MV1:
  5, B39: 1). DECISIONS 021 applied to every quote:
  no marketplace/third-party rows, no non-US rows, no Amazon.

- Expansion batch 14 (DECISIONS 036, continuous expansion per
  DECISIONS 027): eval set 92 → 96 models, verified identifiers
  stay 68 (all 4 new identifiers pending on single-source-only or
  no-source codes). New: Sony MDR-7506, Black (MDR7506, no UPC
  surfaced on any US spec page; $114.99 confirmed current at Sony
  direct, $113 at Abt and Sweetwater — the set has no MDR model),
  Sony PlayStation Pulse Wireless Headset, White ($99.99 pre-order,
  launches 2026-11-19, no identifiers published yet — the new base
  planar-magnetic headset below the Elite, not the PULSE 3D),
  Sony LinkBuds Clip, Black (WF-LC900/B, UPC pending —
  027242934054 on the BuyDig spec table only; $229.99 is the launch
  SRP, the current street price is $198 at Best Buy, Sweetwater,
  BuyDig and Abt), Nintendo 64 Controller, Gray (HAC-043, Nintendo
  SKU 128577, UPC pending — 00045496894948 on the Nintendo US page
  only; $49.99 was the 2021 launch price, the current Nintendo
  direct price is $54.99, paid Nintendo Switch Online membership
  required to purchase). Apple Pro Display XDR was NOT added: it
  was discontinued March 3, 2026 and replaced by the Studio Display
  XDR — the $3,299 candidate figure is the Studio Display XDR
  launch price, not a Pro Display XDR configuration; the Studio
  Display XDR itself was not substituted in and is a candidate for
  a future batch. New snapshot
  `data/eval_snapshots_batch14_2026-11-06.json` holds 15 quotes
  across the 4 models (MDR-7506: 8, Pulse: 1, LinkBuds Clip: 5,
  N64 controller: 1). DECISIONS 021 applied to every quote:
  no marketplace/third-party rows, no non-US rows, no Amazon.

- Expansion batch 13 (DECISIONS 035, continuous expansion per
  DECISIONS 027): eval set 87 → 92 models, verified identifiers
  stay 68 (all 5 new identifiers pending on single-source-only
  codes). New: Apple MacBook Pro 14-inch with PROLED XDR Display,
  M5 Pro 15-core/16-core, 24GB/1TB, Space Black, Standard display
  (MJ2K4LL/A, UPC pending — 195951196749 in the Adorama spec table
  only; $2,899 at Apple direct and Best Buy — the base 14-inch runs
  M5 Pro, not M6, and is the distinct touchscreen tandem-OLED line
  vs the M6 and the Liquid Retina M5 Pro), Sony WF-C510 Black
  (WFC510/B, UPC pending — 027242930339 on the B&H spec page only;
  $69.99 is the list price, the current street price is $58 at B&H,
  Abt, Electronic Express and Focus Camera, $59.99 at Best Buy),
  Sony INZONE H5 Black (WHG500/B, UPC pending — 027242927919 in the
  Sony spec sheet via manuals.plus only; the ~$249.99 candidate
  price matches no current US price — the current street price is
  $128 at Focus Camera, Datavision and Abt, comp. value $178),
  Logitech PRO X2 SUPERSTRIKE LIGHTSPEED, Lunar Eclipse
  (910-007700, UPC pending — 097855211309 on the B&H spec page
  only; $179.99 — the candidate note called this a keyboard, it is
  a wireless gaming mouse, and the $199.99 Best Buy row is the newer
  PRO X3 SUPERSTRIKE, a different model), Keychron B40 75% Alice,
  Deep Black (B40-K9, no UPC/EAN found; $49.99 confirmed current at
  Keychron direct, the only colorway sold). New snapshot
  `data/eval_snapshots_batch13_2026-11-06.json` holds 17 quotes
  across the 5 models (PROLED XDR: 2, WF-C510: 6, INZONE H5: 3,
  Superstrike: 5, B40: 1). DECISIONS 021 applied to every quote:
  no marketplace/third-party rows, no non-US rows, no Amazon.

- Expansion batch 12 (DECISIONS 034, continuous expansion per
  DECISIONS 027): eval set 82 → 87 models, 66 → 68 verified
  identifiers. New: Apple Magic Keyboard with Touch ID and Numeric
  Keypad USB-C, US English, White Keys (MJM64LL/A, UPC pending —
  195951258324 stated on the Apple US store page only; $179 at
  Apple direct, $179.99 at Best Buy — the $99–$199 candidate range
  spanned three different models, and the 2026 MJM64LL/A supersedes
  the older MXK73LL/A), Sony WF-C710N Black (WFC710N/B, UPC
  027242931770; $129.99 is the list price while the current
  street/sale price is $98 at Best Buy, Abt, Crutchfield and Beach
  Camera), Sony LinkBuds Open Black (WFL910/B, UPC 027242928695;
  $229.99 confirmed current at Sony direct and Dell — Sony direct
  stock is low, "Only 3 left"), Logitech PRO X TKL LIGHTSPEED GX
  Brown Tactile Black (920-012127, UPC pending — 097855188984 in
  eBay product identifiers only; $219.99 is the current list, launch
  SRP was $199; Logitech G direct US price not confirmed in page
  text), Keychron Q1 Version 2 Fully Assembled Knob, Navy Blue - B,
  Gateron G Pro Red (Q1-O1Z, EAN pending — 4895248817345 in the
  Keychron product JSON only; $89.99 sale, was $189.99 — the
  $229.99–$254.99 candidate range was the Q-line range, the Q1 Max
  is $229.99). New snapshot
  `data/eval_snapshots_batch12_2026-11-06.json` holds 16 quotes
  across the 5 models (Magic Keyboard: 3, WF-C710N: 5, LinkBuds
  Open: 4, PRO X TKL: 3, Q1: 1). DECISIONS 021 applied to every
  quote: no marketplace/third-party rows, no non-US rows, no Amazon.

- Expansion batch 11 (DECISIONS 033, continuous expansion per
  DECISIONS 027): eval set 77 → 82 models, 62 → 66 verified
  identifiers. New: Apple Magic Trackpad USB-C White (MXK93AM/A,
  UPC 195949654305; $129 is the White price — the Black trackpad
  is $149 and is a different colorway), Sony WH-CH720N Black
  (WHCH720N/B, UPC 027242925397; $89.99 is the current Sony direct
  sale price while retailer street price is $178–$180), Logitech
  G915 X LIGHTSPEED full-size Tactile Black (920-012670, UPC
  097855195005; the $129.99 candidate price was an Amazon
  Clicky-switch deal — the standard US Tactile is $259.99, B&H
  $219.99 sale), Microsoft Xbox Adaptive Controller White
  (JMU-00003, UPC pending — 889842295368 vs 889842439038 conflict,
  no US retailer spec page; JMU-00001 is the older listing, no
  longer available new), Keychron K8 hot-swappable Red (K8-G1, UPC
  617748997921; the base K8 starts at $59.99 soldered, the pinned
  hot-swappable Red is $69.99 — K8-G1 stock flips between reads).
  New snapshot `data/eval_snapshots_batch11_2026-11-06.json` holds
  12 quotes across the 5 models (Trackpad: 3, CH720N: 3, G915 X:
  3, Adaptive: 2, K8: 1). DECISIONS 021 applied to every quote:
  no marketplace/third-party rows, no non-US rows, no Amazon.

- Expansion batch 10 (DECISIONS 032, continuous expansion per
  DECISIONS 027): eval set 72 → 77 models, 60 → 62 verified
  identifiers. New: Apple Studio Display (2026) Standard glass,
  Tilt-adjustable stand (MFEX4LL/A, UPC 195950529173 — the current
  Studio Display is the March 2026 refresh with Thunderbolt 5 and
  Desk View, not the 2022 A13 model; B&H $1,549.00 sale, Apple/Abt
  $1,599.00), Sony LinkBuds Fit Black (WFLS910N/B, UPC
  027242929289; list $229.99, current street $198.00–$199.99),
  Sony Access Controller White (retail MPN 1000037579, CFI-ZAC1,
  UPC pending — the only barcode seen, 711719567929, is a UK EAN),
  Logitech POP Keys Cosmos (920-011233, UPC pending — the only UPC
  found, 097855179401, is Amazon-only), Xbox Elite Wireless
  Controller Series 2 – Core White (4IK-00001, UPC pending — the
  only barcodes seen, AU 889842717082 vs LV 889842717075,
  conflict). New snapshot
  `data/eval_snapshots_batch10_2026-11-06.json` holds 15 quotes
  across the 5 models (3 each). DECISIONS 021 applied to every
  quote: no marketplace/third-party rows, no non-US rows, no
  Amazon.

- Expansion batch 9 (DECISIONS 031, continuous expansion per
  DECISIONS 027): eval set 67 → 72 models, 58 → 60 verified
  identifiers. New: Mac Studio M5 Max 36GB/512GB Silver (MHL64LL/A,
  UPC 195951078564 — the current Mac Studio is the M5 Max
  generation, not the M4 Max MU963LL/A at $1,999),
  Sony ULT WEAR Black (WHULT900N/B, UPC 027242928688; list $249.99,
  current street price $148.00 at three retailers), Sony PULSE
  Explore Midnight Black (retail MPN 1000044170, UPC pending — the
  only US UPC seen, 711719587972, is Amazon-only), Logitech Wave
  Keys Graphite (920-011898, UPC pending — 920-012059 is the MK670
  combo, not the standalone keyboard), Bose Sport Open Earbuds
  Black (901149-0010, UPC pending — a new 2026 product, not the
  2021 original 857628-0010). New snapshot
  `data/eval_snapshots_batch9_2026-11-06.json` holds 15 quotes
  across the 5 models (3 each). DECISIONS 021 applied to every
  quote: no marketplace/third-party rows, no non-US rows, no
  Amazon.

- Expansion batch 8 (DECISIONS 030, continuous expansion per
  DECISIONS 027): eval set 62 → 67 models, 55 → 58 verified
  identifiers. New: iMac 24-inch M6 10-core Blue (MH094LL/A, UPC
  195950838091 — the new iMac is M6, not M5, and skips M5 entirely;
  on sale 2026-11-06), Sony WH-1000XM4C Black (WH1000XM4C/B, UPC
  pending — the 2026 M4 refresh, not the XM5/XM6 flagships),
  Sony PULSE Elite Midnight Black (retail MPN 1000044173, UPC
  pending — not CFI-ZWH1, which is the PULSE 3D headset),
  Logitech ERGO K860 Graphite (920-009166, UPC 097855151667;
  current first-party list $149.99, not the Oct 31 Amazon-only
  sale price $119.99), Keychron K8 HE Special Edition Black
  (K8H-F1, EAN 4894979028990 — $139.99 is the Special Edition;
  the $129.99 Standard is currently out of stock at Keychron).
  New snapshot `data/eval_snapshots_batch8_2026-11-06.json` holds
  13 quotes across the 5 models (iMac: 3, XM4C: 3, PULSE Elite: 3,
  K860: 3, K8 HE: 1 — the K8 HE is sold only through Keychron's
  own store). DECISIONS 021 applied to every quote: no
  marketplace/third-party rows, no non-US rows, no Amazon.

- Expansion batch 7 (DECISIONS 029, continuous expansion per
  DECISIONS 027): eval set 57 → 62 models, 51 → 55 verified
  identifiers. New: MacBook Neo 13-inch 256GB Blush (MHFH4LL/A,
  UPC pending — the only Neo UPC found, 195950852745, is Indigo
  MHFF4LL/A's and was not copied across colors), PlayStation 5
  Slim Console 1TB disc (CFI-2100 model group, retail MPN
  1000049888, UPC 711719021452 — not CFI-2016, which is the EU
  disc code), Nintendo Switch Pro Controller Black (HAC-013;
  retail MPN HACAFSSKA, UPC 045496590161), Logitech MX Mechanical
  full-size Tactile Quiet Graphite (920-010547, UPC 097855174659;
  current list $179.99, not the Oct 31 sale price $149.99),
  Xbox Elite Wireless Controller Series 2 Black (FST-00001, UPC
  889842196344). New snapshot
  `data/eval_snapshots_batch7_2026-11-06.json` holds 14 quotes
  across the 5 models (Neo: 2, PS5 1TB: 3, Pro Controller: 3, MX
  Mechanical: 3, Elite Series 2: 3). DECISIONS 021 applied to every
  quote: no marketplace/third-party rows, no non-US rows, no Amazon.

- Expansion batch 6 (DECISIONS 028, continuous expansion per
  DECISIONS 027): eval set 52 → 57 models, 47 → 51 verified
  identifiers. New: iPad Pro 13-inch M5 256GB Wi-Fi Space Black
  (MDYJ4LL/A, UPC 195950398090), PlayStation Portal Remote Player
  White (1000041319, UPC 711719579779), Nintendo Switch Neon
  Blue/Neon Red set (HADSKABAA, UPC 045496883775), Logitech G Pro X
  Superlight 2 DEX Black (910-007328, identifiers pending — UPC not
  found in any US retailer spec page), Bose Ultra Open Earbuds 2nd
  Gen Black (897806-0010, UPC 017817862714). New snapshot
  `data/eval_snapshots_batch6_2026-11-06.json` holds 15 quotes
  across the 5 models (3 each). DECISIONS 021 applied to every
  quote: no marketplace/third-party rows, no non-US rows, no Amazon.

- Continuous expansion authorized (DECISIONS 027, user 2026-11-06):
  eval set expands 52 → 200 models without per-batch approval;
  batches of 5 remain the documentation unit only. Same flow as
  batches 1–5 (expansion skill + DECISIONS 021), first exhausting
  the remaining candidates from the five brand sweeps, then new
  mainstream US electronics brands one at a time.

- Selection and quote-eligibility rules (DECISIONS 021, user
  2026-11-06): no third-party/marketplace sellers for now, no
  non-US-market goods, selection stays each brand's mainstream or
  new products with gradual expansion later. No catalog entry
  changes; the rule bites on quote eligibility only (the Newegg
  $117 Astonlink row is excluded from future snapshots).

- Expansion batch 1 (DECISIONS 022, user 2026-11-06): eval set
  28 → 33 models — Nintendo Switch 2 base system (BEE-001, UPC
  045496885816), Sony WH-1000XM6 Black (WH1000XM6/B, UPC
  027242930698), Apple Watch Series 12 GPS 42mm Black Aluminum
  Black Sport Band S/M (MJEA4LS/A, UPC pending — M6 precedent),
  Logitech MX Anywhere 3S Graphite (910-006928, UPC 097855184030),
  Samsung Galaxy Buds4 Black (SM-R540NZKAXAR, UPC 198957277207).
  New snapshot `data/eval_snapshots_batch1_2026-11-06.json` holds
  16 quotes across the 5 models (Switch 2: 5, XM6: 3, Watch 12: 2,
  Anywhere 3S: 3, Buds4: 3), all DECISIONS 021-clean. Existing 28
  entries untouched; no Amazon touch. Eval: 33 models, 30 verified
  identifiers, 16 quotes, 0 identifier-matched, 16 suspected.

- Expansion batch 2 (DECISIONS 023, user 2026-11-06): eval set
  33 → 38 models — Sony WF-1000XM6 Black (WF1000XM6/B, UPC
  027242933460), Apple Watch Ultra 4 GPS + Cellular 49mm Natural
  Titanium Sand Trail Loop M/L (MJAQ4LS/A, UPC pending — single
  source only, M6 precedent), Nintendo Switch 2 Pro Controller
  Black (BEE-008, UPC 045496885861), Logitech MX Keys Mini Black
  (920-010475, UPC 097855169617), Samsung Galaxy Buds3 FE Black
  (SM-R420NZKAXAR, UPC 0198957213090). New snapshot
  `data/eval_snapshots_batch2_2026-11-06.json` holds 19 quotes
  across the 5 models (WF-1000XM6: 4, Ultra 4: 2, Pro Controller:
  5, MX Keys Mini: 3, Buds3 FE: 5), all DECISIONS 021-clean.
  Existing 33 entries untouched; no Amazon touch. Eval: 38 models,
  34 verified identifiers, 19 quotes, 0 identifier-matched, 19
  suspected. Two direct prices are price-only (stock not confirmed
  in page text): Sony direct WF-1000XM6 $298.00 and Apple direct
  Ultra 4 $799.00.

- Expansion batch 3 (DECISIONS 024, user 2026-11-06): eval set
  38 → 42 models — Sony PlayStation 5 Pro 2TB White
  (1000046529 / CFI-7019B01X, UPC 711719595946), Nintendo Switch
  OLED Model Neon Blue/Neon Red set (HEGSKABAA, SKU 115464, UPC
  045496883409), Logitech Lift Graphite (910-006466, UPC
  097855170927), Meta Quest 3 512GB (899-00583-01, UPC
  815820024071). Apple AirPods 5 was NOT added: already in the
  set since 2026-10-31 as `apple-airpods-5-usbc` (MKFW4LL/A, UPC
  195951378978) — the batch is 4 new models, not 5. New snapshot
  `data/eval_snapshots_batch3_2026-11-06.json` holds 13 quotes
  across the 4 models (PS5 Pro: 4, OLED Neon: 2, Lift: 3,
  Quest 3: 4), all DECISIONS 021-clean. Existing 38 entries
  untouched; no Amazon touch. Eval: 42 models, 38 verified
  identifiers, 13 quotes, 0 identifier-matched, 13 suspected.
  One direct price is price-only (stock not confirmed):
  PlayStation Direct PS5 Pro $899.00 — the console is broadly out
  of stock in the US since mid-September 2026.

- Expansion batch 4 (DECISIONS 025, user 2026-11-06): eval set
  42 → 47 models — Apple iPad mini (A20 Pro) Wi-Fi 128GB Standard
  Glass Starlight (MJ6J4LL/A, UPC 195951205595; released
  2026-11-06), Sony PlayStation 5 Slim Digital Edition 825GB White
  (CFI-2015, UPC 711719541035), Nintendo Joy-Con 2 (L)/(R) Light
  Blue / Light Red pair (BEEAJAAAA, UPC 045496885892), Logitech
  G502 X PLUS Black HERO 25K (910-006160, UPC 097855166951),
  Google Pixel Buds 2a Hazel (GA06155-US, UPC 840353930506).
  Membership check re-run against the 42-model set (BUILD_LOG 041):
  no candidate matched an existing model by name, MPN, or UPC, so
  all five were added — no split, no drop. New snapshot
  `data/eval_snapshots_batch4_2026-11-06.json` holds 15 quotes
  across the 5 models (iPad mini A20: 3, PS5 Digital: 2, Joy-Con 2:
  2, G502 X PLUS: 4, Pixel Buds 2a: 4), all DECISIONS 021-clean.
  Existing 42 entries untouched; no Amazon touch. Eval: 47 models,
  43 verified identifiers, 15 quotes, 0 identifier-matched, 15
  suspected. Three direct prices are price-only (stock not
  confirmed): Apple direct iPad mini $699.00, Logitech direct G502
  X PLUS $159.99 (current PDP defaults to the HERO 44K refresh),
  Google Store Pixel Buds 2a $129. Open items: G502 X PLUS HERO
  44K UPC (part numbers conflict across retailers), PS5 Digital
  UPC second-source strength (PayMore + eBay; Best Buy states no
  UPC).

- Expansion batch 5 (DECISIONS 026, user 2026-11-06): eval set
  47 → 52 models — Apple iPad Air 13-inch (M4) 128GB Wi-Fi Space
  Gray (MH5N4LL/A, UPC 195950797817), Sony DualSense Edge Black &
  White (CFI-ZCP1, UPC pending — three conflicting codes, no two
  independent US sources agree), Nintendo Joy-Con (L)/(R) Neon
  Red/Neon Blue pair (HACAJAEAA, UPC 045496590130), Logitech MX
  Vertical Graphite (910-005447, UPC 097855144461), Bose
  QuietComfort Earbuds (2024) Black (888507-0100, UPC
  017817853460). Membership check re-run against the 47-model set
  (BUILD_LOG 042): no candidate matched an existing model by name,
  MPN, or UPC, so all five were added — no split, no drop. New
  snapshot `data/eval_snapshots_batch5_2026-11-06.json` holds 15
  quotes across the 5 models (iPad Air 13: 2, DualSense Edge: 4,
  Joy-Con pair: 2, MX Vertical: 3, QC Earbuds: 4), all DECISIONS
  021-clean. Existing 47 entries untouched; no Amazon touch. Eval:
  52 models, 47 verified identifiers, 15 quotes, 0
  identifier-matched, 15 suspected. Two direct prices are
  price-only (stock not confirmed): Apple direct iPad Air 13
  $949.00, Bose direct QC Earbuds $119.00 sale (was $179.00, ends
  2026-11-08). Open items: DualSense Edge UPC (711719444190 vs
  711719585552 vs 711719586555); Bose candidate price $129
  corrected (list $179.00); MX Vertical $99.99 is the sale price,
  list $119.99.

- Logitech Lift Graphite hand row (B&H Photo $74.99, In Stock, UPC
  097855170927, live-browser verified 2026-11-09, user-approved):
  matched offers 98→99, verified rankings 86→87. B&H/Adorama
  re-probe of the other 9 verified-unranked models found no addable
  row (5 not listed at either merchant; Watch SE 3 wrong MPN at
  Adorama; Anker Prime 100W page UPC 194644289638 conflicts with
  catalog 194644040635 — flag open; Bose QC 884367-0100
  discontinued at B&H; Boom 2 out of stock at B&H).

- First 50-model expansion batch added (200 → 250 models, DECISIONS
  070, user-approved 2026-11-09): 22 UPC verified / 28 UPC pending
  (identifiers stay empty for pending, leads recorded); reserve
  Corsair HS80 v2 MAX held out; 7 flagged items kept in for
  add-time row verification. New category "handheld-consoles".
  Site copy and tests updated to 250 models / 122 verified / 128
  pending.

- PS5 1TB disc hand row (Best Buy $649.99, UPC 711719021452 /
  MPN 1000049888, live-browser verified 2026-11-10,
  user-approved): matched offers 96→97, verified rankings
  87→88. GameStop lists a different SKU (UPC 711719573364)
  — no row, no catalog change.

- PS5 Digital Slim 825GB UPC found (711719021483, MPN
  1000049898, Best Buy spec page, live-browser verified
  2026-11-10, user-approved): pending→verified, Best Buy
  $599.99 hand row added; verified identifiers 122→123,
  verified rankings 88→89. Closes the DECISIONS 067 open
  item.

- JBL Clip 5 black @ B&H Photo $79.95 hand row added
  (UPC 050036400077, live-browser verified 2026-11-10,
  user-approved): verified rankings 89→90. Four more
  Best Buy rows live-verified the same evening (Kindle
  Scribe $399.99, Tab S10 Lite $399.99, WF-1000XM5
  $199.99, WH-CH520 $57.99) await user approval.

- Four Best Buy hand rows added (live-browser verified
  2026-11-10, user-approved 2026-11-11): Kindle Scribe
  $399.99, Tab S10 Lite $399.99, WF-1000XM5 $199.99
  Holiday Deal, WH-CH520 $57.99 clearance; verified
  rankings 90→94.

- Four more Best Buy hand rows added (live-browser
  verified 2026-11-11, user-approved): WH-1000XM5
  $198.00, ULT FIELD 1 $139.99, Magic Keyboard (USB-C)
  $99.99, Forerunner 965 $599.99; verified rankings
  94→97 (WH-1000XM5 upgrades an out-of-stock row).

- Eight hand rows added (live-browser / page-read verified
  2026-11-11, user-approved): Anker Space One Pro $169.99
  @ B&H Photo; JBL Live Beam 3 $199.99 @ Best Buy +
  $229.95 @ B&H Photo; Garmin Edge 540 $349.99 @ Excel
  Sports; Garmin Lily 2 $249.99 @ Best Buy; Surface Pro 12
  $1,049.99 @ Best Buy; Galaxy Watch8 40mm $299.99 +
  44mm $329.99 @ Best Buy; verified rankings 97→104
  (7 newly ranked models).

- Sony INZONE H9 white UPC verified (027242923522) and two hand
  rows added (user-approved 2026-11-12, BUILD_LOG 116): ListenUp
  $178.00 + Best Buy $179.99; verified rankings 104→105, verified
  identifiers 123→124. White only — black is a different code
  (027242928343), kept separate.

### Changed

- Daily price refresh 2026-11-07: full 200-model Meta Catalog sweep
  (3,984 raw listings, 200/200 calls OK); snapshot
  `data/eval_snapshots_2026-11-07.json` holds 580 quotes across 165
  of 200 models (prev: 192 quotes / 82 of 100 — the set grew to 200
  with the Shopify expansion, so the jump is coverage, not a price
  move). Identified stream: targeted retry of the 3 still-skipped
  products recovered Edge 850 @ Incycle and @ Contender Bicycles
  $599.99 and Forerunner 570 @ Recovery For Athletes $549.99 (all
  UPC-matched); Tab S10 FE+ @ Datavision still 404 (handle resolves
  on www, not the bare domain). Verified ranking 53 → 54 models
  (60 matched offers, 650 total offers in the site snapshot).
  Confirmed moves: PS5 Pro now $899.99 at PlayStation Direct,
  Boolchand and NFM (Sony raised the US list price $200 on Apr 2,
  2026 — the old $749.99 baseline is stale; sold out at major
  retailers ahead of GTA 6 on Nov 19); iPad Air M4 13" Apple
  $949.00 for MH5N4LL/A (apple.com JSON-LD confirms — up from the
  $799 launch price; the feed did not return the row today, so the
  snapshot has no Apple offer for this model); Nintendo Switch neon
  $299.99 at nintendo.com (SKU 117972-3, in stock — the $339.99
  listing is a stale duplicate); Target MX Master 4 Graphite
  $119.99 (browser-verified, Target A-95007381 — retailer hunt
  resolved, carried as a new quote). Feed rows proven wrong and
  excluded: DualSense Edge Macy's $224.95 (all-black variant, and
  the page says "Shipped and sold by Offer Express" — third-party
  marketplace; Macy's own price stays $209.99), DualSense White
  Kohl's $84.99 (page shows Color: Red, not White; Kohl's White
  stays $74.99), Samsung Buds4 Pro Target $219.99 ("Global Model"
  — non-US; US Target price $259.99), B&H MX Master 4 $319.98
  (MX Master 4 + MX Creative bundle). Unverified on the merchant
  page (feed-only): Lift Dell $69.99 / $79.99 (two Dell listings
  for the right-handed Graphite; Dell's page did not render a
  price), PlayStation Portal Macy's $288.99 -> $283.99, Buds4 Pro
  Target $259.99. Builder fixes (snapshot builder, durable copy in
  the goal hidden_files): non-US TLD list completed (.lb, .pa, .uk,
  .ee, .lt, .lv and 60+ more) + country-subdomain check (uy.jbl.com
  is JBL Uruguay — blocked); Shopezio block typo fixed
  ("shopeizio" -> "shopezio"); T-Mobile store-locator pages
  (/stores/pd/) excluded (monthly-installment prices poisoned the
  Watch 9 median — Samsung $379.99 / Best Buy $409.26 now kept);
  color words added (mocha, latte, whitestone, mist, porcelain,
  peony, moonstone) + Pop Keys colorway rule (Cosmos/Mist/
  Heartbreaker/Daydream/Blast); "global model/version" and
  "international model/version" excluded; handedness rule now
  catches "left mouse"; "12-core" spec strip + Unicode-hyphen
  normalization (Datavision Mac mini $898 recovered); "palm rest",
  "lock fit", "headphone cable/cord" excluded; designer-collab
  exclusion (Thom Browne $950 Bose row dropped); Roman-numeral
  suffixes (ii/iii/iv) and CN/UK/DE/FR/JP/KR layouts; title-word
  extra-suffix check (Forerunner 265S rows dropped). Sony patrol:
  WH-1000XM6 in stock at electronics.sony.com, $379.99 sale (was
  $459.99); PULSE 3D not listed on Sony's electronics store (it is
  a PlayStation product; sony.com/en-us/store/search is retired
  and 404s). Zero-quote models (35): feed gaps, not delistings —
  incl. G502 X Plus (feed returned only wrong-color / 44K-sensor
  rows today), PS5 Digital 825GB (original 825GB model
  discontinued), PULSE 3D. M6 Pro UPC 195951080291 confirmed by
  B&H, Adorama and Micro Center (10:00 PT check); catalog entry
  still pending until the user confirms the upgrade to verified.
  Kindle pin unchanged (B0CFPL6CFY). Eval: 580 quotes, 0
  identifier-matched, 580 suspected. 52 tests pass.
- Daily price refresh 2026-11-06 (second run, PM): scope frozen at 100
  models (92 swept at run start + 8 more; expansion batches 16+ join the
  consolidated snapshot tomorrow), 1,987 raw listings; the snapshot
  `data/eval_snapshots_2026-11-06.json` supersedes the morning 28-model
  file and holds 192 quotes across 82 of 100 models. One confirmed
  same-merchant move: Keychron Q1 $89.99 -> $69.99 (keychron.com sale,
  verified). One move unverified: WH-CH720N BJ's $179.99 -> $99.99
  (BJ's shows "Member Only Price", sign-in required; item in stock).
  Five feed rows proven wrong by merchant-page checks and excluded:
  PS5 Digital Best Buy $729 (RYTEK marketplace), Quest 3S Best Buy
  $422.82 (EZ Tech marketplace), Xbox controller Best Buy $89.25
  (IPC-STORE marketplace), Kindle Best Buy $229.99 (marketplace range
  top; Best Buy own price $199.99 carried forward, browser-verified),
  MX Vertical Dell $89.99 (page shows $119.99, carried) and Logitech
  $84.99 (page shows $99.99). Samsung Buds4 $135 was a Panama shop row
  (shop.samsung.com/latin/pa/) and is excluded; US price $179.99.
  PS5 Digital has no seller-direct quotes this round (Best Buy own
  listing out of stock). 18 models hold zero qualifying rows — feed
  gaps, not delistings. MX Master 4 Graphite retailer hunt (Walmart)
  blocked by a bot-check page, no workaround; still only Logitech
  direct $119.99. Apple patrol: no Apple model delisted. M6 Pro UPC
  still unpublished (2026-11-07 10:00 PT check stands). Kindle pin
  unchanged (B0CFPL6CFY). Eval: 192 quotes, 0 identifier-matched,
  192 suspected (catalog gives no UPC — the rule working, not a bug).
- Daily price refresh 2026-11-06 (first daily run): all 28 models
  re-queried through Meta Catalog (549 raw listings, 28 files
  `data/meta_catalog_raw_*_2026-11-06.json`, gitignored); new
  snapshot `data/eval_snapshots_2026-11-06.json` holds 56 quotes
  across 23 of 28 models (prior round: 59 quotes). No
  same-merchant price changed at all — every move is merchant
  churn (quotes appearing/disappearing) or a new merchant at a
  different price. Notable: WF-1000XM5 Black street price down
  (Suncoast $299.99 gone; Best Buy $248 sale, P.C. Richard $248
  sale, FocusCamera $199.99 new — the FocusCamera row is a >$5
  move and is flagged for a merchant-page recheck); MX Keys S
  down (ThinkEdu Pale Grey $138.99 gone from the feed; Staples
  $129.99, Lenovo $129.99, Newegg $117 sale new); Kindle now
  has 5 quotes with a new low of $196.99 (NFM); iPad Air M4
  B&H $699 deal and AirPods Max 2 Best Buy $499 deal are gone
  from the feed. Five models hold zero qualifying rows this
  round — a catalog-feed gap, not a delisting: Watch SE 3,
  MacBook Air 13 M5, MacBook Air 15 M5, iPad A16, iPad Pro M5
  11. MacBook Pro 14 M6 is in stock on launch day (Apple and
  Best Buy $1,999, launch-day browser check — the catalog round
  itself returned no base row); its UPC is still unpublished
  and the 2026-11-07 10:00 PT UPC check stands. MX Master 4
  Graphite still has no US retailer row (B&H also checked:
  no listing). Kindle entry unchanged (still B0CFPL6CFY),
  DualSense identifiers unchanged, no new models, no Amazon
  touch. Eval: 56 quotes, 0 identifier-matched, 56 suspected
  (catalog gives no UPC — the rule working, not a bug).

### Fixed

- Daily refresh 2026-11-14: full 250-model Meta Catalog sweep
  (4,992 raw listings, 250/250 calls OK) + Shopify identified sweep
  (83 offers, 72 models, 0 moves; Datavision Tab S10 FE+ 404
  skipped, same as 2026-11-07–11-13, plus Heart Rate Monitors USA
  vivoactive-6 handle now 404s — was a 301 on 11-13 — so that model
  stays out of the identified stream until the handle is fixed).
  Snapshot `data/eval_snapshots_2026-11-14.json` holds 1,021 quotes
  across 210 of 250 models (prev 1,011/213). Site rebuilt (1,133
  offers, 119 matched, 105 verified rankings — unchanged). 56 tests
  pass.
- Daily refresh 2026-11-13: full 250-model Meta Catalog sweep
  (4,992 raw listings, 250/250 calls OK) + Shopify identified sweep
  (83 offers, 72 models, 10 moves — all Garmin; Datavision Tab S10
  FE+ 404 skipped, same as 2026-11-07/08/09/10/11/12, plus Heart
  Rate Monitors USA vivoactive-6 handle now 301s, so that model
  drops out of the identified stream until the handle is fixed —
  the site merge still carries its 2026-11-12 row). Snapshot
  `data/eval_snapshots_2026-11-13.json` holds 1,011 quotes across
  213 of 250 models (prev 1,035/210). Site rebuilt (1,123 offers,
  117 matched, 105 verified rankings — unchanged). 56 tests pass.
- Big day: a Garmin-wide sale (-$150 on Forerunner 265 / Venu 3 /
  Forerunner 965, -$100 on Edge 1050 / 850, Forerunner 570,
  Instinct 3 and Venu 4, -$50 on Edge 540 / Forerunner 165 /
  Lily 2 / Vivoactive 6) confirmed at Garmin direct (Forerunner
  265 $299.99, JSON-LD)
  and by identifier-matched Shopify rows (Edge 1050 $599.99 at
  Beach Camera / Focus Camera, Venu 3 $299.99 at Focus Camera /
  Heart Rate Monitors USA, Forerunner 165 $199.99, Instinct 3
  $249.99, Venu 4 $449.99). Other confirmed moves (read-only page
  checks, 2026-11-13): Mac mini M6 @ NFM $1,398 -> $898 (InStock,
  pre-order, still $299 over Apple's $599); Surface Laptop 13 @
  Best Buy $1,499 -> $1,169.99 (InStock, Early Black Friday, save
  $430); Corsair Virtuoso Max @ Corsair $147.99 -> $299.99
  (InStock — the $147.99 promo ended); Bose Soundbar 600 @ Beach
  Camera $549 -> $399 (sale, regular $549; BuyDig same price);
  Bose SoundLink Flex 2nd Gen @ B&H $159 -> $99 (InStock, Holiday
  Savings $60; Bose direct page 403-blocked, Abt also $99);
  Logitech K860 @ Dell $119.99 -> $149.99 (Dell direct, MPN
  920-009166); Pixel Watch 4 41mm @ CDW $439.99 -> $341.99
  (expected in stock in 1-3 days); ASUS Keris II Ace @ ASUS
  $109.99 -> $159.99 (InStock — promo ended); G502 X Plus @ B&H
  $159.99 -> $149.99 (InStock, Holiday Savings $40); ROG Pelta @
  ThinkEdu $129.99 -> $148.99 (InStock); Magic Keyboard Touch ID
  + Numeric Keypad @ Best Buy $179.99 -> $161.99 (clearance, sold
  by Best Buy); K2 HE @ Byok $139.99 -> $129.99 (price confirmed,
  but the page shows that variant sold out). One row unverified at
  its own page but confirmed at a retailer: Bose Flex 2nd Gen @
  Bose $99 (bose.com 403, no workaround).
- Thirteen feed rows proven wrong and excluded (KNOWN_BAD): Anker
  Prime 26K @ Anker $329.99 is the with-charging-base bundle
  (SKU B110A), catalog explicitly excludes it; Macy's PS5 Pro
  $1,945.99 is marketplace ("will not ship in Macy's packaging")
  and the page shows $1,897.99 (yesterday's $1,874.99 same
  listing); J&L Game Switch 2 Pro Controller $199.99 is the
  Resident Evil Requiem Edition; GameStop Xbox Wireless Headset
  $64.99 URL is the wired stereo headset; B&H G915 X $199.99 /
  $259.99 is the Clicky 920-012704, catalog pins Tactile
  920-012670; Walmart Switch Pro Controller $43.79 is marketplace
  seller ID EXPRESS TRADING and the page says "First Copy";
  MelroseMac Magic Keyboard $149 is the Touch ID variant
  MXCK3LL/A, catalog pins no-Touch-ID MJLX4LL/A; CDW Watch8
  40mm $399.99 is the 4G LTE variant, catalog pins Bluetooth;
  NFM Colorsoft page shows $269.99, feed says $284.99; J2Games
  N64 $19.99 is the Old Skool third-party controller (genuine
  gray still $29.99); MelroseMac Magic Mouse $99 is the Black
  variant, catalog pins White MXK53AM/A ($79). PS5 Pro UPC note:
  the Macy's listing states UPC 711719024538, a second source
  agreeing with the Best Buy spec page against the catalog's
  711719595946 — catalog unchanged, needs a user decision (the
  Macy's listing is a marketplace seller's copy, so weak
  evidence).
- Rotation: MX Master 4 retailer hunt, Walmart — no listing found
  (search returns no walmart.com row; the feed has no Walmart row
  either; the 2026-11-06 attempt was bot-blocked). Next retailer:
  Micro Center. DualSense White UPC — no new evidence, not
  re-searched. Apple patrol: iPad Air M4 13 @ apple.com $949
  confirmed (its feed row disappearing was churn, not a
  delisting); AirPods Max 2 @ apple.com $549 confirmed. Zero-quote
  models, recorded not smoothed over: iPad Pro M5 11 has zero Meta
  quotes again (ranking still comes from the Expercom identified
  row, $1,139); Watch8 40mm has only an unverified Heyupnow $299
  row in Meta (ranking still from the hand rows); iPad Air M4 13
  has zero Meta quotes again (apple.com $949 confirmed above).
  Anker Prime 100W's Anker-direct row is gone from the feed (was
  $69.99; anker.com confirmed $69.99 InStock on 2026-11-12, so
  feed churn). Kindle pin unchanged (B0CFPL6CFY). No catalog
  identifier changes, no DECISIONS.md changes, no models added,
  no Amazon touch, no spending, no registrations, no purchases.
- Daily refresh 2026-11-12: full 250-model Meta Catalog sweep
  (4,992 raw listings, 250/250 calls OK) + Shopify identified sweep
  (84 offers, 73 models, 0 moves; Datavision Tab S10 FE+ 404 skipped,
  same as 2026-11-07/08/09/10/11). Snapshot
  `data/eval_snapshots_2026-11-12.json` holds 1,035 quotes across 210
  of 250 models (prev 1,013/209). Site rebuilt (1,142 offers, 115
  matched, 104 verified rankings — unchanged). 56 tests pass.
  Service restart mid-run killed the first identified collection
  (~11:21 PT); it was re-run from scratch and completed, and the
  /tmp scratch diffs lost in the restart were re-derived from the
  rebuilt snapshots.
- Nine price moves confirmed on merchant pages (read-only crawls,
  2026-11-12): Sony INZONE H9 @ ListenUp $328 -> $178 (in stock);
  Apple Magic Keyboard (USB-C) @ MelroseMac $199 -> $99 (InStock —
  the $199 was the Touch ID variant on the merged page, the feed row
  now points at the $99 base variant); Garmin Venu 3 @ Thefeed
  $349.99 -> $449.99 (price confirmed, stock not explicitly stated);
  Apple Mac Studio M5 Max @ B&H Photo $2,369 -> $2,299 (InStock,
  $200 Holiday Savings off $2,499); Samsung Galaxy Tab S10 Lite @
  P.C. Richard $349.99 -> $399.99 (InStock); Samsung Galaxy Watch9
  40mm @ Best Buy $409.26 -> $429.99 (InStock, sold by Best Buy);
  Keychron Q1 knob @ Keychron $69.99 -> $89.99 (sale price, was
  $189.99); Corsair M65 RGB Ultra @ Corsair $59.99 -> $79.99
  (InStock); HyperX Cloud III Black @ HyperX $57.99 -> $69.99
  (Available — the Black-Red variant is still $57.99, see below).
  One move unverified: JBL Tune 770NC @ Walmart $149.95 -> $99.95 —
  the Walmart page shows a bot check, so the row stays in suspected
  unconfirmed and was not worked around.
- Nine feed rows proven wrong and excluded (8 KNOWN_BAD + 1 new
  title filter): PS5 Pro @ Best Buy $1,829 is marketplace seller EZ
  Tech, not Best Buy (yesterday's $1,694 marketplace row added too);
  Switch Lite Turquoise @ Best Buy $349 is marketplace seller Ultra
  Discounts Corp AND the Coral colorway, not pinned Turquoise; JBL
  Live 680NC @ Kohl's $159.99 resolves to the White variant page
  (skuid 61603147, JSON-LD OutOfStock), not Black; HyperX Cloud III
  Black-Red @ HyperX $69.99 is a feed variant conflation — the page's
  variants table still lists Black-Red at $57.99; Logitech G502 X
  Plus @ Macy's $179.99 is marketplace seller Focus Camera and the
  page price is $159.99; Xbox Stereo Headset @ Macy's $81.19 is a
  feed error, the page shows $87.11; MacBook Pro 14 PROLED XDR @
  Apple $3,699 is the wrong config — URL product MMF64LL/A (48GB/1TB)
  vs pinned MJ2K4LL/A (24GB/1TB, $2,899); MacBook Neo Blush @
  Gomajik $29.99 is a "(weekly price)" lease row, not a purchase
  price — the builder now excludes "weekly price" titles. Builder gap
  noted: a different MPN in the URL is not checked when the model
  token matches the title (the PROLED XDR case).
- Daily refresh 2026-11-11: full 250-model Meta Catalog sweep
  (4,980 raw listings, 250/250 calls OK) + Shopify identified sweep
  (84 offers, 73 models; Datavision Tab S10 FE+ 404 skipped, same as
  2026-11-07/08/09/10). Snapshot `data/eval_snapshots_2026-11-11.json`
  holds 1,013 quotes across 209 of 250 models (prev 679/205 — the
  jump is feed breadth, not price moves: the feed returned a much
  wider merchant set today, including first-time Target/Best Buy/B&H
  rows for the 2026-11-09 batch models). Site rebuilt (1,108 offers,
  103 matched, 94 verified rankings — unchanged). Builder replica
  check: rebuilding 2026-11-10 from its raw files reproduces the
  snapshot (680 vs 679 offers, 1 diff line), so the jump is a feed
  change, not a builder regression.
- Forty-five feed rows proven wrong and excluded via KNOWN_BAD, plus
  host blocks for aliexpress.com (+ s.click.aliexpress.com,
  marketplace), mundomac.com (Spain), ufostorekh.com (Cambodia) and
  jbl.pr (Puerto Rico storefront — its $149.96/$119.96 prices differ
  from jbl.com US $199.95/$149.95, verified on the pages): AT&T
  installments (iPad Air 13 $30.56, iPad Pro 11 $38.89, Watch8
  40/44mm $15.28 — the last two poisoned yesterday's prev-median
  anchor, so the Watch8 Best Buy $298 row was dropped by the sanity
  check today; the anchor heals tomorrow); B&H for-Mac variants (MX
  Master 4 910-007575, MX Keys S 920-011621, Magic Keyboard MJLY4LL/A
  with Touch ID); ShopMyExchange K860 Business BOLT $198; Nexoltic
  AW3425DWM $475.59; Sam's Club nano-glass Studio Display $1,999;
  CDW Portuguese Magic Keyboard $179; Gamingcomputerfinancing Cloud
  III rows link to Cloud II pages; Lenovo Superlight 2 $149.99 is
  the 2c; Soundbar 600 bundle rows (Macy's $1,098/$1,298.79, Best Buy
  $948/$1,098, BuyDig $1,358.30 — the builder's bundle-word filter
  misses "with Bass Module" titles); live-browser-proven: Macy's
  Soundbar $948 is Adorama marketplace, Meijer Elite 2 $149.99 page
  shows $199.99 out of stock, Bose Micro $99 page shows $129,
  Staples MX Keys Mini $100.99 is the comp value (final $89.99),
  Dell POP Keys $79.99 is a dead Yellow URL (Cosmos $99.99).
- Confirmed moves (live-browser verified): Pixel Watch 4 41mm @ CDW
  $341.99 -> $439.99; SoundLink Plus @ Staples $179 -> $269; Studio
  Display XDR @ B&H $3,239 -> $3,299; SoundLink Micro 2nd Gen @ Bose
  $79 -> $129; Switch neon @ Nintendo $299.99 -> $339.99 (Gray
  $299.99 sold out); Pulsefire Haste 2 @ HyperX $59.99 -> $89.99;
  Pixel Buds Pro 2 Porcelain @ Best Buy $229 -> $209.99 (only 2 left,
  Costa Mesa); Cloud III Black-Red @ HP $69.99 -> $57.99; Buds3 FE @
  Silarius $169.99 -> $195.99 (identified stream, page-verified,
  MPN/UPC match). Price confirmed but out of stock: Pixel Watch 4
  41mm @ Best Buy $349.99 and 45mm @ Best Buy $399.99 (both
  Unavailable). Not confirmed: Silarius webcam $235.99 is special
  order (10-14 business days). Zero-quote models now: Galaxy Watch8
  40mm/44mm and iPad Pro M5 11 (their only rows were the excluded
  AT&T installments — honest gap). Rotation: Logitech patrol — MX
  Master 4 Graphite $119.99 InStock at logitech.com (unchanged), MX
  Vertical $99.99 sale; MX Master 4 retailer hunt — Newegg shows
  only the Black variant, no Graphite row (next: Costco); DualSense
  White UPC — no new evidence, not re-searched. Four low-stock Best
  Buy hand rows rechecked and still live (Scribe $399.99, Tab S10
  Lite $399.99, WF-1000XM5 $199.99, WH-CH520 $57.99). 56 tests pass.
  No catalog identifier changes, no DECISIONS.md changes, no models
  added, no Amazon touch, no spending.

- Daily refresh 2026-11-10: first full 250-model Meta Catalog sweep
  (4,951 raw listings, 250/250 calls OK) + Shopify identified sweep
  (84 offers, 73 models; Datavision Tab S10 FE+ 404 skipped, same as
  2026-11-07/08/09). Twenty-five feed rows proven wrong and excluded
  via KNOWN_BAD, plus a beirutcart.com host block (Lebanon):
  accessories (Keychron Folio Case $29.99, V1 MAX PE Foam $12.00,
  Legion Go S Carry Case $24.99, silicone cover $8.04); wrong
  variant (Corsair M75 AIR (EU) $14.99, Alienware AW3425DWM $349.99,
  Forerunner 965 Whitestone/Powder Grey $599.99, Studio Display XDR
  nano glass $3,599); non-Sony access hardware (Covisec $94.99,
  Proteccontrols $369.50, Uslocksupply $177/$303, Homecontrols
  $168.95 — all Seco-Larm door-access gear); AT&T Galaxy Watch8
  $11.12/$11.95 monthly installments; MelroseMac standard display
  $2,899 is an XDR-priced variant on the merged page; Bose
  SoundLink Max $279 is Citrus, not Black; JBL Flip 7 $134.96 is
  White on jbl.pr/es; marketplace rows confirmed on their pages
  and excluded per DECISIONS 021 (Macy's PS5 $869.99 is Velztorm,
  Macy's XM5 $326.00 is Adorama, Best Buy Watch9 $446.54 is
  SpaceBound; Macy's SoundLink Plus page shows $269.00 from Offer
  Express, not the feed's $179.00; Bose QC Earbuds $119.00 is the
  Chilled Lilac page at $179.00). Confirmed moves (live-browser
  verified): JBL Flip 7 @ JBL $129.95 -> $149.95, Logitech MX
  Vertical @ Sweetwater $119.99 -> $99.99 (only 1 left), HyperX
  Cloud III S @ HyperX $139.99 -> $129.99, Keychron K2 HE @ Byok
  $139.99 -> $129.99. Identified stream: one move, Bose QC Ultra 2
  @ Beach Camera $399 -> $449 (page-verified). Merge fix:
  identified dedupe now collapses on (merchant, identifier)
  keeping the newest read, so stale prices no longer linger as
  second matched rows (QC Ultra 2, Flip 7 Datavision, Cloud III S,
  QuadCast 2 S, Alloy Rise 75); exact dedupe keeps the newest
  read for identical rows (QuadCast $149.99 -> $159.99 -> $149.99).
  Snapshot 679 offers / 205 models with quotes; site 776 offers,
  96 matched, 87 verified rankings (unchanged). PS5 1TB now has
  zero quotes — its only row was a marketplace listing. Tests 56
  pass (2 new regression tests).

- Anker Prime 100W first-row probe, Best Buy / Adorama
  (BUILD_LOG 105): Best Buy spec page matches UPC
  194644040635 and MPN A2688 at $69.99, but the offer is
  sold/shipped by marketplace seller AnkerDirect, so no
  row added; Adorama was bot-blocked and unverifiable.
  Spec-page route exhausted except Adorama.

- Anker Prime 100W first-row probe (BUILD_LOG 104): CDW and
  Newegg spec pages both fail — CDW lists variant A2688141
  with no UPC shown; Newegg shows MPN A2688 but no UPC and
  is an Anker Official Store marketplace listing. Model
  stays unranked; Best Buy / Adorama spec pages unprobed.

- Anker Prime 100W UPC flag closed (BUILD_LOG 103): catalog UPC
  194644040635 vindicated by a fourth source (Amazon AnkerDirect,
  ASIN B0CZ6LXL8R); B&H A2688J41-1 (UPC 194644289638) is a
  different SKU/packaging, so its $69.99 row was not added. No
  catalog change; the model stays unranked.

- Daily refresh 2026-11-09: full 200-model Meta Catalog sweep (3,963
  raw listings, 200/200 calls OK) + Shopify identified sweep (84
  offers, 73 models; Datavision Tab S10 FE+ 404 skipped, same as
  2026-11-07/08). Eighteen feed rows proven wrong on merchant pages
  and excluded via KNOWN_BAD (B&H Mac mini M6 $1,199 is the 24GB/512GB
  MHQM4LL/A and $1,699 the M6 Pro config, catalog pins MHQK4LL/A;
  Lenovo Legion Tab $899.99 — Lenovo's own page still shows $699.99;
  Target Pixel Buds Pro 2 $229.99 is Hazel, not Porcelain; Best Buy
  and Crutchfield Xtreme 4 $379.95 are Camouflage/Camo; Abt SoundLink
  Plus $269 — page still $179; Best Buy MX Master 4 $144.46 is the
  Black 910-007560 from marketplace seller IPC-STORE; T-Mobile Tab
  A11+ $339.99 is the 5G variant; NFM DualSense $79.99 is Chroma
  Pearl; Focus Camera QC Earbuds $179 is Rosewood Mauve; Target/NFM
  SoundLink Flex 2nd Gen are Sandstone/Rosewood Mauve; Best Buy
  Switch Lite $324.10 is the Pokémon edition; MelroseMac XDR $2,899
  sits on a merged standard/XDR page; Clemson Mac mini $799 is a
  campus-store education price; BrandsMart Flip 7 $149.95 is Squad;
  Bloomingdale's Tour Pro 3 $229.95 is a Live Beam 3 page; HP Cloud
  III Black-Red $69.99 points at the Black PDP). Builder hardened:
  nine color words (hazel, sandstone, rosewood, mauve, pearl, chroma,
  camo, camouflage, squad), a 5G-variant check, and host blocks for
  clemsontigertechshop.com (campus store) and mikesrenttoown.com
  (lease pricing). Confirmed moves: Bose SoundLink Plus @ Best Buy
  and Lenovo $179 -> $269, JBL Xtreme 4 @ JBL $309.95 -> $379.95,
  ASUS ROG Azoth 96 HE $359.99 -> $299.99, Pixel Buds Pro 2 @ Best
  Buy $169 -> $229, JBL Charge 6 @ JBL $149.95 -> $199.95, Dell
  S3225QS @ Best Buy $369.99 -> $329.99, HyperX Cloud III S @ HP
  $179.99 -> $139.99 (page shows $139.38), HyperX Cloud III @ HP
  $99.99 -> $69.99, JBL Flip 7 @ Sweetwater $129.95 -> $149.95,
  Sony LinkBuds Open @ Beach Camera $239.99 -> $228, HyperX
  QuadCast 2 S @ HyperX $159.99 -> $149.99. Snapshot 549 offers /
  162 models with quotes; site 651 offers, 98 matched, 86 verified
  rankings (unchanged). Tests 54 pass.
- Daily refresh 2026-11-08: full 200-model Meta Catalog sweep (3,966
  raw listings, 200/200 calls OK) + Shopify identified sweep (84
  offers, 73 models; Datavision Tab S10 FE+ 404 skipped, same as
  2026-11-07). Seven feed rows proven wrong on merchant pages and
  excluded via KNOWN_BAD (MelroseMac XDR $1,599 is the 2026 standard
  display, not the XDR tilt-height; Bose QC Earbuds $129 is a
  /p/service/ replacement page; B&H MX Keys S $223.98 and Ergo K860
  $245.98 are combo kits, not the standalone models; Dell Switch Pro
  Controller $59.99 is a Zen PRO third-party controller; Best Buy
  Switch OLED $411.38 is a marketplace seller's White model; CDW Tab
  A11+ $329.99 is the AT&T 5G variant, catalog pins Wi-Fi). Builder
  also gains "chocolate" as a color word (Melted/Cherry Chocolate
  rows no longer pass as Black). Confirmed moves: Corsair K65 Plus
  $129.99, HyperX Alloy Rise 75 $169.99, MX Vertical @ B&H $119.99,
  HyperX Cloud III S $139.99, LinkBuds Fit @ Bloomingdale's $228.00,
  HyperX QuadCast 2 S $159.99, Keychron K2 HE @ Byok $139.99 (sold
  out). Stale B&H MX Vertical hand row refreshed $74.99 -> $119.99.
  Snapshot 567 offers / 163 models with quotes; site 668 offers,
  96 matched, 86 verified rankings (unchanged). Tests 54 pass.
- Corrected the G Pro X Superlight 2 Black eval identifier from the
  European reference (910-006630 / EAN 5099206104525) to the US reference
  (910-006628 / UPC 097855177797), agreed by Abt (US), DirectDial,
  Best Buy Canada, and the Logitech G US store URL. The two $159.99
  quotes already collected stand.
- Anker 737 (A2148111) re-check: no qualifying US new-unit offer found
  as of 2026-10-31 (Ayoub Lebanon/A2148311 and Newegg marketplace
  TECHVAULT rows both excluded on browser verification). Entry keeps
  0 quotes; replacement or removal awaits a user decision, no
  auto-swap.
- DualSense White UPC conflict now counts five codes (added
  711719541226); still unresolved, no code promoted.
- Watch SE 3 (GPS) 40mm Midnight, S/M: first new-unit quote, BJ's
  $239.99, browser-verified 2026-10-31. The page states Model
  MEH94LW/A and UPC 195950387070, independently confirming the
  entry's part-number mapping. Combined quote coverage is now 27 of
  28 models; only Anker 737 still has no quote.
- Anker 737 retired and replaced by the Anker Prime Charger 100W
  (A2688, UPC 194644040635), user-confirmed. The old key
  anker-737-120w is retired, never reused. First quotes, both
  $69.99 (Anker direct, browser-verified in stock; B&H). All 28
  models now hold quotes.
- AirPods 4 retired and replaced by AirPods 5 with the USB-C case
  (MKFW4LL/A, UPC 195951378978), user-confirmed after the
  apple.com sweep found AirPods 4 no longer available. The old
  key apple-airpods-4-usbc is retired, never reused. First
  quotes, all $129 (Staples, Abt, Best Buy).
- MX Master 3S retired and replaced by MX Master 4 Graphite
  (910-007558, UPC 097855207623), user-confirmed after the
  Logitech sweep found no plain consumer 3S in the catalog. The
  old key logitech-mx-master-3s-graphite is retired, never
  reused. First quote: Logitech direct $119.99, browser-verified
  in stock (retailer Graphite rows pending).
- K8 Pro retired and replaced by K8 Ultra 8K (Black, Apex Red,
  SKU K8U-J1), user-confirmed after the Keychron sweep found the
  K8 Pro listed but sold out. The old key keychron-k8-pro is
  retired, never reused, and its $49.99 quote is not carried
  over. First quote: Keychron direct $119.99, browser-verified
  stocked in the US warehouse. Per-variant barcodes later found
  in Keychron's public product JSON (Red 4894979057969).

## [0.1.0] - 2026-10-31

First public release: the Phase 1 comparison core, working end to end from
the command line. Every price below is a snapshot: quotes expire after 24
hours by design and are flagged stale, never presented as live prices.

### Added

- Buyer-side comparison core: same-product matching by UPC / EAN / MPN /
  SKU. Title-similar listings go to a separate "suspected" table and never
  enter the ranking; ranking is decoupled from any revenue input.
- 28-model evaluation set (US market, standardized consumer electronics),
  26 verified identifiers. Every entry pins one exact configuration
  (model + color + storage / band / switch variant).
- Snapshot quote system: four dated snapshot files holding 55 quotes
  across 26 of 28 models (main, Apple, non-Apple, and Buds4 Pro rounds).
  Each quote records merchant, price, source URL, and collection time;
  shipping stays unknown and tax stays excluded unless a merchant page
  states them.
- Shopify public-JSON adapter and live-store CLI, verified against
  Keychron's official store (31 variants; the K8 Pro K8P-G1 quote is
  identifier-matched, the only matched quote so far — snapshot files
  carry no identifiers by design, so their quotes land in the suspected
  table).
- Full project documentation: README, PLAN, ARCHITECTURE, DECISIONS
  (001–009), ROADMAP, and a public BUILD_LOG (014 entries, including
  mistakes and rejected claims, not just wins).

### Known gaps (documented, not hidden)

- Anker 737 GaNPrime 120W (A2148): no current US quote found; availability
  unconfirmed, not declared discontinued.
- Apple Watch SE 3 (MEH94LW/A): no new-unit quote yet; the part-number
  mapping itself was corroborated by a refurbished listing.
- Sony DualSense White: four conflicting UPC codes from US sources;
  the entry stays pending until a tiebreaker (physical box barcode or a
  Sony spec sheet) appears.
- Snapshot quotes go stale after 24 hours; the CLI flags them for
  re-check instead of presenting them as current prices.
