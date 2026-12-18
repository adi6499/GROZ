# GROZ extraction summary (computed from data)

All numbers in this file are computed from the JSON records and the source PDFs when it is generated. Nothing is typed by hand.

## Batches

| Batch | Scope | Records | Code version | Generated (UTC) |
| --- | --- | --- | --- | --- |
| batch_1 | Tool storage + lighting, all pages (includes the former pilot pages 6-10 and page 5, LED/695) | 150 | f2171dd | 2026-11-24T10:59:04+00:00 |
| batch_2 | Estwing hammers + Precision measuring tools, all pages | 791 | 1dd3e42 | 2026-10-15T06:50:58+00:00 |
| batch_3_fluid | Fluid Handling CC-07 (all 372 pages: lubrication, fuel & DEF, air handling) and FUEL CAT 400 (32 pages), read with the column reader of rules 3.0.x. Approved by the project owner on 21 Oct 2026 ("Extract all, preview"); the preview (output_preview_fluid/) was approved for the website the same day ("approve the preview and make it live"), so the batch is now part of the main dataset. | 2024 | f22393c1 | 2026-11-30T09:23:44+00:00 |
| batch_3_striking | Workshop Tools CB-05 (the Hand Tool catalogue), its striking-tools pages with hammers, axes, mauls and mallets: physical pages 8-47 (printed 9-45; the chapter divider and introduction pages print no ordering table). Read with the column reader of rules 3.2.0. Approved by the project owner on 24 Nov 2026 to replace the Estwing hammers on the website ("replace the 131 Estwing hammers with GROZ hammers from CI 37"; "Yes, that's CI 37"; "do all things first and then push the codes one go"). | 183 | 36f9d12 | 2026-11-27T09:48:10+00:00 |
| batch_3_workshop | Workshop Tools CB-05 (the Hand Tool catalogue), the rest of its product pages after the hammers: physical pages 48-253 (printed 46-251): punches, chisels and bars, hacksaws, vices and clamps, woodworking tools, automotive tools, sockets, impact and ratchet wrenches, torque tools, tool storage, spanners and wrenches, pliers and cutters, measuring and marking, taps and dies, specialty hand tools. The numerical index (pages 254-257) is a checklist, not product pages. Read with rules 3.3.0. Approved by the project owner on 27 Nov 2026 to add GROZ's missing hand and mechanic's tools to the website, as Mitul's groz.tools plan asked ("Shall I start on the Workshop Tools CB-05 pages next ... as a preview for your OK?" - "well do one and push it once"). | 1663 | 2074738d | 2026-11-27T12:22:12+00:00 |
| batch_4_pricelist | GROZ Industrial Price List 2026 (revised MRP, Aug 2026; the owner's file 'GROZ INDUSTRIAL AUG 26 REVISED MRP..pdf', kept as GROZ_Industrial_Price_List_2026.pdf, not in git): its product pages, physical pages 4-40, one record per priced row (rules 4.0.0, backend/extractor/price_list.py). The website shows only the rows no catalogue prints (about 75: cordless tools, dead blow hammers, magnetic tool holders, new lights, DEF kits ...); the MRP of every row is shown on the product with that CAT NR. Approved by the project owner on 14 Dec 2026 ("this is revised price lets update our website with this new price list"; prices: "Both" = on the site and in the quote emails; the 75 new items: "Yes, add them", shown on localhost first). The localhost preview (output_preview_pricelist/) was approved for the website the same day ("YES PUT IT LIVE"), with the India tag ("put India tag if it's there in India"). | 390 | efa354a5 | 2026-12-15T04:33:22+00:00 |
| batch_5_powertools | GROZ Power Tools catalogue (Cordless & Corded, printed December 2026; the owner's file 'Power Tools - Cordless & Corded.pdf', kept as GROZ_Power_Tools_2026.pdf): all 26 pages, one record per CAT NR. row of an ORDERING INFORMATION table (rules 4.1.0, backend/extractor/power_tools.py): cordless impact wrenches and drill driver, angle grinders, rotary hammers, marble cutters, cut-off saw, blower, heat gun, drills and demolition hammers. Approved by the project owner on 18 Dec 2026 ("Can you add these new products to Groz and sales booth app"). | 32 | eaf4d8bf | 2026-12-18T05:59:55+00:00 |

## Records

| Catalogue | Records |
| --- | --- |
| Estwing_Hammer_E-03_Interactive_1.pdf | 131 |
| FUEL.pdf | 83 |
| Fluid_Handling_Catalogue_spread.pdf | 1941 |
| GROZ_Industrial_Price_List_2026.pdf | 390 |
| GROZ_LIGHTING_GL-10_1.pdf | 68 |
| GROZ_Power_Tools_2026.pdf | 32 |
| Hand_Tool_Catalogue_low_res_with_cover.pdf | 1846 |
| Precision_Catalogue_CA_03.pdf | 660 |
| tools_storage.pdf | 82 |
| **Total** | **5233** |

- Verification status: 5221 unverified, 12 needs_review, **0 verified** (automatic verification is impossible by design).
- ORD NR: 4800 records carry one, 4663 unique; 433 records have none; 134 ORD values are printed more than once.
- Box quantity present on 4071 records; dimensions on 580; printed column-group label (variant_label) on 1246.
- Records without ORD NR: LED/616/US (GROZ_LIGHTING_GL-10_1.pd p12); LED/616/EU (GROZ_LIGHTING_GL-10_1.pd p12); EPAX-336F (Estwing_Hammer_E-03_Inte p15); HRE/AW/10M/3-8/B (Fluid_Handling_Catalogue p204); HRE/AW/10M/3-8/N (Fluid_Handling_Catalogue p204); HRE/AW/15M/3-8/B (Fluid_Handling_Catalogue p204); HRE/AW/15M/3-8/N (Fluid_Handling_Catalogue p204); HRE/AW/10M/1-2/B (Fluid_Handling_Catalogue p204); HRE/AW/10M/1-2/N (Fluid_Handling_Catalogue p204); HRE/AW/15M/1-2/B (Fluid_Handling_Catalogue p204); HRE/AW/15M/1-2/N (Fluid_Handling_Catalogue p204); BID/13/20-2/L1/EU (GROZ_Industrial_Price_Li p4); BID/13/20-2/L2/EU (GROZ_Industrial_Price_Li p4); RB/BID/20L/2.0 (GROZ_Industrial_Price_Li p4); BC/BID/BIW/2.4A/EU (GROZ_Industrial_Price_Li p4); BIW/1-2/400/20-4/L1/EU (GROZ_Industrial_Price_Li p4); BIW/1-2/400/20-4/L2/EU (GROZ_Industrial_Price_Li p4); BIW/1-2/600/20-4/L1/EU (GROZ_Industrial_Price_Li p4); BIW/1-2/600/20-4/L2/EU (GROZ_Industrial_Price_Li p4); BIW/1-2/1000/20-8/L1/EU (GROZ_Industrial_Price_Li p4); BIW/1-2/1000/20-8/L2/EU (GROZ_Industrial_Price_Li p4); RB/BIW/20L/4.0 (GROZ_Industrial_Price_Li p4); RB/BIW/20L/8.0 (GROZ_Industrial_Price_Li p4); BC/BIW/4.5A/EU (GROZ_Industrial_Price_Li p4); CHID/2.5/12 (GROZ_Industrial_Price_Li p5); CHID/4/12 (GROZ_Industrial_Price_Li p5); CHID/4/16 (GROZ_Industrial_Price_Li p5); CHID/SF/2.5/12 (GROZ_Industrial_Price_Li p5); CHID/SF/4/12 (GROZ_Industrial_Price_Li p5); SHID/6/24 (GROZ_Industrial_Price_Li p5); SHID/6/30 (GROZ_Industrial_Price_Li p5); SHID/8/24 (GROZ_Industrial_Price_Li p5); SHID/8/30 (GROZ_Industrial_Price_Li p5); SHID/8/36 (GROZ_Industrial_Price_Li p5); SHID/10/30 (GROZ_Industrial_Price_Li p5); SHID/12/30 (GROZ_Industrial_Price_Li p5); SHID/14/30 (GROZ_Industrial_Price_Li p5); SHID/20/36 (GROZ_Industrial_Price_Li p5); SHID/SF/6/30 (GROZ_Industrial_Price_Li p5); SHID/SF/8/30 (GROZ_Industrial_Price_Li p5); SHID/SF/10/30 (GROZ_Industrial_Price_Li p5); SHID/SF/12/30 (GROZ_Industrial_Price_Li p5); SHID/SF/14/36 (GROZ_Industrial_Price_Li p5); CHID/2.5/12/CU (GROZ_Industrial_Price_Li p6); CHID/4/12/CU (GROZ_Industrial_Price_Li p6); SHID/8/24/CU (GROZ_Industrial_Price_Li p6); SHID/14/30/CU (GROZ_Industrial_Price_Li p6); SHID/2.5/12/BR (GROZ_Industrial_Price_Li p6); SHID/4/12/BR (GROZ_Industrial_Price_Li p6); SHID/4/16/BR (GROZ_Industrial_Price_Li p6); SHID/6/30/BR (GROZ_Industrial_Price_Li p6); SHID/8/30/BR (GROZ_Industrial_Price_Li p6); BPID/16/14 (GROZ_Industrial_Price_Li p6); BPID/20/14 (GROZ_Industrial_Price_Li p6); BPID/24/14 (GROZ_Industrial_Price_Li p6); BPID/32/14 (GROZ_Industrial_Price_Li p6); BPID/48/14 (GROZ_Industrial_Price_Li p6); BPID/SF/24/14 (GROZ_Industrial_Price_Li p6); CPID/2/16 (GROZ_Industrial_Price_Li p6); CPID/3/16 (GROZ_Industrial_Price_Li p6); CLID/16/13 (GROZ_Industrial_Price_Li p6); BPLV/32/15 (GROZ_Industrial_Price_Li p6); DHLV/2.5/12 (GROZ_Industrial_Price_Li p7); MLTR/16B/HW (GROZ_Industrial_Price_Li p7); MLTR/16W/HW (GROZ_Industrial_Price_Li p7); MLTR/20B/HW (GROZ_Industrial_Price_Li p7); MLTR/20W/HW (GROZ_Industrial_Price_Li p7); MLTR/16B/BW (GROZ_Industrial_Price_Li p7); MLTR/16W/BW (GROZ_Industrial_Price_Li p7); MLTR/20B/BW (GROZ_Industrial_Price_Li p7); MLTR/20W/BW (GROZ_Industrial_Price_Li p7); HMR/SF/25 (GROZ_Industrial_Price_Li p7); KIT/HMR/SF/4ST (GROZ_Industrial_Price_Li p7); HD/PR/HMR/25 (GROZ_Industrial_Price_Li p7); HD/RB/HMR/25 (GROZ_Industrial_Price_Li p7); HD/BR/HMR/25 (GROZ_Industrial_Price_Li p7); HD/CU/HMR/25 (GROZ_Industrial_Price_Li p7); IPW/201 (GROZ_Industrial_Price_Li p7); IPW/301 (GROZ_Industrial_Price_Li p7); IPW/401 (GROZ_Industrial_Price_Li p8); IPW/501 (GROZ_Industrial_Price_Li p8); RTC/27-10/3/GRZ (GROZ_Industrial_Price_Li p8); RTC/27-20/1/GRZ (GROZ_Industrial_Price_Li p8); RTC/27-10D/1/148/AU (GROZ_Industrial_Price_Li p8); RTC/27-10D/1/90/AU (GROZ_Industrial_Price_Li p8); MTB/5/84/AU (GROZ_Industrial_Price_Li p9); MTB/5/64/AU (GROZ_Industrial_Price_Li p9); MPAD/F/8-11 (GROZ_Industrial_Price_Li p9); MPAD/F/5-18 (GROZ_Industrial_Price_Li p9); MPAD/F/11-19 (GROZ_Industrial_Price_Li p9); MTH/12S/ST2 (GROZ_Industrial_Price_Li p9); MTH/24S/ST2 (GROZ_Industrial_Price_Li p9); TQW/RT/3-8/25 (GROZ_Industrial_Price_Li p9); TQW/RT/3-8/50 (GROZ_Industrial_Price_Li p9); TQW/RT/1-2/100 (GROZ_Industrial_Price_Li p9); TQW/RT/1-2/200 (GROZ_Industrial_Price_Li p9); TQW/RT/1-2/340 (GROZ_Industrial_Price_Li p9); TQW/RT/3-4/750 (GROZ_Industrial_Price_Li p9); TQW/RT/0-1/1000 (GROZ_Industrial_Price_Li p9); TQ/10S/38-140N/G (GROZ_Industrial_Price_Li p10); TQ/10S/12-200N/G (GROZ_Industrial_Price_Li p10); TQ/10S/12-340N/G (GROZ_Industrial_Price_Li p10); TQW/CL/1-2/135 (GROZ_Industrial_Price_Li p10); TQW/CL/1-2/225 (GROZ_Industrial_Price_Li p10); TQW/AL/3-4/760 (GROZ_Industrial_Price_Li p10); TQW/AL/0-1/2000 (GROZ_Industrial_Price_Li p10); TQM/A/1-2/3-4/15 (GROZ_Industrial_Price_Li p10); TQM/A/3-4/0-1/30 (GROZ_Industrial_Price_Li p10); BPL/2J/3 (GROZ_Industrial_Price_Li p10); BPL/2J/4 (GROZ_Industrial_Price_Li p10); BPL/2J/6 (GROZ_Industrial_Price_Li p10); BPL/2J/8 (GROZ_Industrial_Price_Li p10); BPL/3J/3 (GROZ_Industrial_Price_Li p11); BPL/3J/4 (GROZ_Industrial_Price_Li p11); BPL/3J/6 (GROZ_Industrial_Price_Li p11); BPL/3J/8 (GROZ_Industrial_Price_Li p11); BPL/RT/2T (GROZ_Industrial_Price_Li p11); BPL/RT/5T (GROZ_Industrial_Price_Li p11); BPL/RT/7T (GROZ_Industrial_Price_Li p11); JACK/BT/20W (GROZ_Industrial_Price_Li p11); JACK/BT/32W (GROZ_Industrial_Price_Li p11); JACK/BT/50W (GROZ_Industrial_Price_Li p11); BV/MP/125 (GROZ_Industrial_Price_Li p11); BV/F/75 (GROZ_Industrial_Price_Li p12); BV/F/100 (GROZ_Industrial_Price_Li p12); BV/F/125 (GROZ_Industrial_Price_Li p12); BV/F/150 (GROZ_Industrial_Price_Li p12); BV/F/200 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/10 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/11 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/12 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/13 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/14 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/15 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/16 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/17 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/18 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/19 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/21 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/24 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/27 (GROZ_Industrial_Price_Li p12); ISKT/H/1-2/14D (GROZ_Industrial_Price_Li p13); ISKT/H/1-2/17D (GROZ_Industrial_Price_Li p13); ISKT/H/1-2/18D (GROZ_Industrial_Price_Li p13); ISKT/H/1-2/19D (GROZ_Industrial_Price_Li p13); ISKT/H/1-2/20D (GROZ_Industrial_Price_Li p13); ISKT/H/1-2/21D (GROZ_Industrial_Price_Li p13); ISKT/H/1-2/23D (GROZ_Industrial_Price_Li p13); ISKT/H/1-2/24D (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/17 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/19 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/21 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/22 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/24 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/27 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/28 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/29 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/30 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/33 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/35 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/36 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/38 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/41 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/46 (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/24D (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/27D (GROZ_Industrial_Price_Li p13); ISKT/H/3-4/28D (GROZ_Industrial_Price_Li p13); ISKT/H/0-1/19 (GROZ_Industrial_Price_Li p13); ISKT/H/0-1/22 (GROZ_Industrial_Price_Li p13); ISKT/H/0-1/24 (GROZ_Industrial_Price_Li p13); ISKT/H/0-1/26 (GROZ_Industrial_Price_Li p13); ISKT/H/0-1/27 (GROZ_Industrial_Price_Li p13); ISKT/H/0-1/29 (GROZ_Industrial_Price_Li p13); ISKT/H/0-1/30 (GROZ_Industrial_Price_Li p13); ISKT/H/0-1/32 (GROZ_Industrial_Price_Li p13); ISKT/H/0-1/33 (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/35 (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/36 (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/38 (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/41 (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/46 (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/50 (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/55 (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/60 (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/65 (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/27D (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/30D (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/32D (GROZ_Industrial_Price_Li p14); ISKT/H/0-1/33D (GROZ_Industrial_Price_Li p14); LED/550 (GROZ_Industrial_Price_Li p14); LED/560 (GROZ_Industrial_Price_Li p14); LED/670 (GROZ_Industrial_Price_Li p14); LED/670T (GROZ_Industrial_Price_Li p15); LED/685 (GROZ_Industrial_Price_Li p15); LED/685T (GROZ_Industrial_Price_Li p15); LED/602/EU (GROZ_Industrial_Price_Li p15); LED/612/EU (GROZ_Industrial_Price_Li p16); LED/616/EU (GROZ_Industrial_Price_Li p16); LED/621 (GROZ_Industrial_Price_Li p16); LED/390 (GROZ_Industrial_Price_Li p16); LED/385 (GROZ_Industrial_Price_Li p16); LED/395 (GROZ_Industrial_Price_Li p17); LED/398 (GROZ_Industrial_Price_Li p17); LED/376U (GROZ_Industrial_Price_Li p17); LED/185 (GROZ_Industrial_Price_Li p17); LED/187 (GROZ_Industrial_Price_Li p17); LED/186 (GROZ_Industrial_Price_Li p17); LED/345A (GROZ_Industrial_Price_Li p18); LED/356 (GROZ_Industrial_Price_Li p18); LED/353 (GROZ_Industrial_Price_Li p18); LED/402 (GROZ_Industrial_Price_Li p18); LED/175 (GROZ_Industrial_Price_Li p18); LED/160 (GROZ_Industrial_Price_Li p18); LED/145 (GROZ_Industrial_Price_Li p19); LED/191 (GROZ_Industrial_Price_Li p19); LED/337 (GROZ_Industrial_Price_Li p19); LED/176 (GROZ_Industrial_Price_Li p19); LED/220 (GROZ_Industrial_Price_Li p19); LED/225 (GROZ_Industrial_Price_Li p19); LED/250HP/UV (GROZ_Industrial_Price_Li p20); LED/505 (GROZ_Industrial_Price_Li p20); LED/501 (GROZ_Industrial_Price_Li p20); LED/502 (GROZ_Industrial_Price_Li p20); LED/501S (GROZ_Industrial_Price_Li p20); LED/530 (GROZ_Industrial_Price_Li p20); LED/512 (GROZ_Industrial_Price_Li p20); LED/545 (GROZ_Industrial_Price_Li p20); LED/541 (GROZ_Industrial_Price_Li p20); LED/701 (GROZ_Industrial_Price_Li p21); LED/711 (GROZ_Industrial_Price_Li p21); LED/721 (GROZ_Industrial_Price_Li p21); G1R/HD/B (GROZ_Industrial_Price_Li p21); G1R/HD/B-CL (GROZ_Industrial_Price_Li p21); G77RF-18/B (GROZ_Industrial_Price_Li p21); AGG/1R/B (GROZ_Industrial_Price_Li p21); BGG/20-4/L1/EU (GROZ_Industrial_Price_Li p22); RB/BGG/20-4L1 (GROZ_Industrial_Price_Li p22); BC/BGG/20-4L1/EU (GROZ_Industrial_Price_Li p22); HOS/BG/40/N (GROZ_Industrial_Price_Li p22); RGG/12L (GROZ_Industrial_Price_Li p22); GAK/7 (GROZ_Industrial_Price_Li p22); GAK/P1/8ST/B (GROZ_Industrial_Price_Li p22); GAK/E1/11ST/B (GROZ_Industrial_Price_Li p22); BEP/10 (GROZ_Industrial_Price_Li p22); GFT/KIT/M-44 (GROZ_Industrial_Price_Li p23); GFT/KIT/M-80 (GROZ_Industrial_Price_Li p23); GFD/PA/1/B (GROZ_Industrial_Price_Li p23); GFD/PA/2/B (GROZ_Industrial_Price_Li p23); GFD/PA/6/B (GROZ_Industrial_Price_Li p23); VGP/HD/6A (GROZ_Industrial_Price_Li p23); VGP/HD/10A (GROZ_Industrial_Price_Li p23); GS/5 (GROZ_Industrial_Price_Li p23); GP1/ST/501/BSP (GROZ_Industrial_Price_Li p24); GP2/ST/501/BSP (GROZ_Industrial_Price_Li p24); GP3/ST4/501/BSP (GROZ_Industrial_Price_Li p24); GP3/501/BSP (GROZ_Industrial_Price_Li p24); GP3/501/N (GROZ_Industrial_Price_Li p24); TMK/GP1/A/BSP (GROZ_Industrial_Price_Li p24); TMK/GP2/A/BSP (GROZ_Industrial_Price_Li p24); TMK/GP3H/A/BSP (GROZ_Industrial_Price_Li p25); TMK1/GP3H/B/BSP (GROZ_Industrial_Price_Li p25); GPH/1/ST/BSP (GROZ_Industrial_Price_Li p25); GPH/2/ST/BSP (GROZ_Industrial_Price_Li p25); GPH/3/ST/BSP (GROZ_Industrial_Price_Li p25); APG/HD/Z/1-4F/B (GROZ_Industrial_Price_Li p25); APG/Z/1-4F/B (GROZ_Industrial_Price_Li p25); APG/HD/Z/1-4F/GM/B (GROZ_Industrial_Price_Li p25); V25/3R/SPL/F (GROZ_Industrial_Price_Li p25); V12W (GROZ_Industrial_Price_Li p26); V16W (GROZ_Industrial_Price_Li p26); V30W (GROZ_Industrial_Price_Li p26); ATP/1 (GROZ_Industrial_Price_Li p26); ATP/1H (GROZ_Industrial_Price_Li p26); ATP/SS/1 (GROZ_Industrial_Price_Li p26); ATP/SS/1H (GROZ_Industrial_Price_Li p26); OPH/S-T3/61B/BSP (GROZ_Industrial_Price_Li p26); OP/S/11B/BSP (GROZ_Industrial_Price_Li p26); OP/T3/11B/BSP (GROZ_Industrial_Price_Li p26); OPK/T3/11B/BSP (GROZ_Industrial_Price_Li p26); OP/S/31B/BSP (GROZ_Industrial_Price_Li p26); OP/T3/31B/BSP (GROZ_Industrial_Price_Li p26); OPK/T3/31B/BSP (GROZ_Industrial_Price_Li p26); OP/S/51B/BSP (GROZ_Industrial_Price_Li p27); OP/T3/51B/BSP (GROZ_Industrial_Price_Li p27); OPK/T3/51B/BSP (GROZ_Industrial_Price_Li p27); OP/T3/SS/BSP (GROZ_Industrial_Price_Li p27); TMK/OP3/A/BSP (GROZ_Industrial_Price_Li p27); TMK/OP5H/A/BSP (GROZ_Industrial_Price_Li p27); TMK1/OP3H/B1/BSP (GROZ_Industrial_Price_Li p27); TMK1/OP3/B1/BSP (GROZ_Industrial_Price_Li p27); TMK1/OP5/B1/BSP (GROZ_Industrial_Price_Li p27); OPM/220 (GROZ_Industrial_Price_Li p28); OPM/220/HF (GROZ_Industrial_Price_Li p28); OPM/12 (GROZ_Industrial_Price_Li p28); AODD/1-4/FPT/N (GROZ_Industrial_Price_Li p28); AODD/1-2/BAH/N (GROZ_Industrial_Price_Li p28); AODD/1-2/FPT/N (GROZ_Industrial_Price_Li p28); AODD/1-2/FPS/N (GROZ_Industrial_Price_Li p28); AODD/3-4/BAH/N (GROZ_Industrial_Price_Li p28); AODD/3-4/BPS/N (GROZ_Industrial_Price_Li p29); AODD/0-1/BAH/N (GROZ_Industrial_Price_Li p29); OM/10/1-2/BSP (GROZ_Industrial_Price_Li p29); OM/10/OGN/RM/B (GROZ_Industrial_Price_Li p29); OM/300/PS/RA/BSP (GROZ_Industrial_Price_Li p29); OGN/SA/1-2R/B (GROZ_Industrial_Price_Li p29); OGN/SM/1-2R/B (GROZ_Industrial_Price_Li p29); SG/20 (GROZ_Industrial_Price_Li p29); HR/AW/10M/3-8/B (GROZ_Industrial_Price_Li p30); HR/AW/15M/3-8/B (GROZ_Industrial_Price_Li p30); HR/AW/10M/1-2/B (GROZ_Industrial_Price_Li p30); HR/AW/15M/1-2/B (GROZ_Industrial_Price_Li p30); HR/OL/10M/3-8/B (GROZ_Industrial_Price_Li p30); HR/OL/15M/3-8/B (GROZ_Industrial_Price_Li p30); HR/OL/10M/1-2/B (GROZ_Industrial_Price_Li p30); HR/OL/15M/1-2/B (GROZ_Industrial_Price_Li p30); HR/GR/10M/1-4/B (GROZ_Industrial_Price_Li p30); HR/GR/15M/1-4/B (GROZ_Industrial_Price_Li p30); HR/GR/10M/3-8/B (GROZ_Industrial_Price_Li p30); HR/GR/15M/3-8/B (GROZ_Industrial_Price_Li p30); EWOP/220/EU (GROZ_Industrial_Price_Li p30); EWOP/12 (GROZ_Industrial_Price_Li p30); AODD/25/BAH/N (GROZ_Industrial_Price_Li p31); AODD/15/BAH/N (GROZ_Industrial_Price_Li p31); AODD/15/BPS/N (GROZ_Industrial_Price_Li p31); WOD/68A (GROZ_Industrial_Price_Li p31); WOD/P/18G (GROZ_Industrial_Price_Li p31); TD/68G (GROZ_Industrial_Price_Li p32); TD/90G (GROZ_Industrial_Price_Li p32); TD/68P (GROZ_Industrial_Price_Li p32); TD/90P (GROZ_Industrial_Price_Li p32); TD/68E/12 (GROZ_Industrial_Price_Li p32); TD/90E/12 (GROZ_Industrial_Price_Li p32); TD/17G (GROZ_Industrial_Price_Li p32); TD/17P (GROZ_Industrial_Price_Li p32); TD/17E/220/EU (GROZ_Industrial_Price_Li p33); TD/17E/12 (GROZ_Industrial_Price_Li p33); FPM/12/D (GROZ_Industrial_Price_Li p33); FPM/24/D (GROZ_Industrial_Price_Li p33); FPM/12/MT/D (GROZ_Industrial_Price_Li p33); FPM/12/FMT/D (GROZ_Industrial_Price_Li p33); FPM/12/FMT/2000/D (GROZ_Industrial_Price_Li p33); ZSA/HOS/FPM/12 (GROZ_Industrial_Price_Li p33); FD/60/12/D (GROZ_Industrial_Price_Li p33); FD/IOT/60/220 (GROZ_Industrial_Price_Li p33); CBN/220EU/L/A/D (GROZ_Industrial_Price_Li p34); OBN/60/220EU/L/A (GROZ_Industrial_Price_Li p34); OBN/80/220EU/L/A (GROZ_Industrial_Price_Li p34); DP/12 (GROZ_Industrial_Price_Li p34); DP/12M/ST (GROZ_Industrial_Price_Li p34); DP/12MD/ST (GROZ_Industrial_Price_Li p34); EDP/HD/24M/ST (GROZ_Industrial_Price_Li p34); RBP/3V (GROZ_Industrial_Price_Li p34); RBP/3V/H (GROZ_Industrial_Price_Li p34); RB/3H (GROZ_Industrial_Price_Li p35); FM/10/0-1/BSP (GROZ_Industrial_Price_Li p35); FM/OV-10/BSP (GROZ_Industrial_Price_Li p35); MFM/M10/BSP (GROZ_Industrial_Price_Li p35); FCN/S/3-4/3-4/N (GROZ_Industrial_Price_Li p35); FCN/S/0-1/0-1/N (GROZ_Industrial_Price_Li p35); FCNA/3-4A/N (GROZ_Industrial_Price_Li p35); FCNA/0-1/N (GROZ_Industrial_Price_Li p35); ZSA/HOS/FPM/12 (GROZ_Industrial_Price_Li p35); ZSA/HOS/FPM/12/HF (GROZ_Industrial_Price_Li p35); FW/FFL-02 (GROZ_Industrial_Price_Li p36); FFL-01/B (GROZ_Industrial_Price_Li p36); FFL/01/3-4/N (GROZ_Industrial_Price_Li p36); FF/FFL/10-ST (GROZ_Industrial_Price_Li p36); FF/FFL/10-WB/ST (GROZ_Industrial_Price_Li p36); ZSA/CON/FFL/01 (GROZ_Industrial_Price_Li p36); FFS/10/BSP (GROZ_Industrial_Price_Li p36); FFS/10WB/BSP (GROZ_Industrial_Price_Li p36); FF/FFS/10 (GROZ_Industrial_Price_Li p36); FF/FFS/10-WB (GROZ_Industrial_Price_Li p36); DEFP/12 (GROZ_Industrial_Price_Li p36); DEFP/220 (GROZ_Industrial_Price_Li p36); AD/40/220/D (GROZ_Industrial_Price_Li p37); AD/IOT/40/220 (GROZ_Industrial_Price_Li p37); EOP/DEF/DC/12 (GROZ_Industrial_Price_Li p37); EOP/DEF/AC/230 (GROZ_Industrial_Price_Li p37); KIT/IBC/DEF/1/EU (GROZ_Industrial_Price_Li p37); KIT/IBC/DEF/2/EU/D (GROZ_Industrial_Price_Li p37); KIT/IBC/DEF/3/EU/D (GROZ_Industrial_Price_Li p37); KIT/IBC/DEF/4/EU/D (GROZ_Industrial_Price_Li p38); KIT/IBC/DEF/5/EU/D (GROZ_Industrial_Price_Li p38); KIT/DRM/DEF/1/EU (GROZ_Industrial_Price_Li p38); KIT/DRM/DEF/2/EU/D (GROZ_Industrial_Price_Li p38); KIT/DRM/DEF/3/EU/D (GROZ_Industrial_Price_Li p38); KIT/DRM/DEF/4/EU/D (GROZ_Industrial_Price_Li p38); EDR/55T/AC/EU (GROZ_Industrial_Price_Li p39); GNB/SS/25/3R/SPL (GROZ_Industrial_Price_Li p39); CMP/12 (GROZ_Industrial_Price_Li p39); PRP/01 (GROZ_Industrial_Price_Li p39); FCN/NY/HB/3-4 (GROZ_Industrial_Price_Li p39); FCNA/SS/HB/3-4 (GROZ_Industrial_Price_Li p39); TRL/180H (GROZ_Industrial_Price_Li p40); CART/400P (GROZ_Industrial_Price_Li p40); CART/400 (GROZ_Industrial_Price_Li p40); ABG/1/1-4F/BSP (GROZ_Industrial_Price_Li p40); ABG/3/1-4F/BSP (GROZ_Industrial_Price_Li p40); FRCLM136134-S/WG (GROZ_Industrial_Price_Li p40); FRCLM156334-S/WG (GROZ_Industrial_Price_Li p40); BIW/1-2/400X/20-4/L1/EU (GROZ_Power_Tools_2026.pd p5); BIW/1-2/400X/20-4/L2/EU (GROZ_Power_Tools_2026.pd p5); BIW/1-2/600/20-4/L1/EU (GROZ_Power_Tools_2026.pd p5); BIW/1-2/600/20-4/L2/EU (GROZ_Power_Tools_2026.pd p5); BIW/1-2/1000/20-8/L1/EU (GROZ_Power_Tools_2026.pd p5); BIW/1-2/1000/20-8/L2/EU (GROZ_Power_Tools_2026.pd p5); BIW/3-4/1000/20-8/L1/EU (GROZ_Power_Tools_2026.pd p5); BIW/3-4/1000/20-8/L2/EU (GROZ_Power_Tools_2026.pd p5); BID/13/20-2/L1/EU (GROZ_Power_Tools_2026.pd p7); BID/13/20-2/L2/EU (GROZ_Power_Tools_2026.pd p7); ANG/4/680/B/GRZ (GROZ_Power_Tools_2026.pd p9); ANG/4/750/B/GRZ (GROZ_Power_Tools_2026.pd p9); ANG/4/850/B/GRZ (GROZ_Power_Tools_2026.pd p9); ANG/4/950/B/GRZ (GROZ_Power_Tools_2026.pd p9); ANG/4/760/S/GRZ (GROZ_Power_Tools_2026.pd p9); ANG/5/950/S/GRZ (GROZ_Power_Tools_2026.pd p9); ANG/5/1200/L/GRZ (GROZ_Power_Tools_2026.pd p10); ANG/7/2400/L/GRZ (GROZ_Power_Tools_2026.pd p10); RRH/22/600/GRZ (GROZ_Power_Tools_2026.pd p11); RRH/26/800/GRZ (GROZ_Power_Tools_2026.pd p11); MBC/4/1100/GRZ (GROZ_Power_Tools_2026.pd p12); MBC/5/1300/GRZ (GROZ_Power_Tools_2026.pd p12); COS/14/2400/GRZ (GROZ_Power_Tools_2026.pd p13); BLO/600/GRZ (GROZ_Power_Tools_2026.pd p14); HGN/2000/GRZ (GROZ_Power_Tools_2026.pd p15); ELD/10/450/GRZ (GROZ_Power_Tools_2026.pd p16); IMD/13/650/GRZ (GROZ_Power_Tools_2026.pd p17); IMD/13/710/GRZ (GROZ_Power_Tools_2026.pd p17); DMH/7/GRZ (GROZ_Power_Tools_2026.pd p18); DMH/11/GRZ (GROZ_Power_Tools_2026.pd p20); DMH/16/GRZ (GROZ_Power_Tools_2026.pd p22); DMH/27/GRZ (GROZ_Power_Tools_2026.pd p24)
- ORD 01000 printed for: SS/A/2 (Precision_Catalogue_CA_0 p7); SS/A/2 (Hand_Tool_Catalogue_low_ p226)
- ORD 01001 printed for: SS/A/3 (Precision_Catalogue_CA_0 p7); SS/A/3 (Hand_Tool_Catalogue_low_ p226)
- ORD 01002 printed for: SS/A/4 (Precision_Catalogue_CA_0 p7); SS/A/4 (Hand_Tool_Catalogue_low_ p226)
- ORD 01003 printed for: SS/A/6 (Precision_Catalogue_CA_0 p7); SS/A/6 (Hand_Tool_Catalogue_low_ p226)
- ORD 01004 printed for: SS/A/8 (Precision_Catalogue_CA_0 p7); SS/A/8 (Hand_Tool_Catalogue_low_ p226)
- ORD 01005 printed for: SS/A/9 (Precision_Catalogue_CA_0 p7); SS/A/9 (Hand_Tool_Catalogue_low_ p226)
- ORD 01006 printed for: SS/A/10 (Precision_Catalogue_CA_0 p7); SS/A/10 (Hand_Tool_Catalogue_low_ p226)
- ORD 01007 printed for: SS/A/12 (Precision_Catalogue_CA_0 p7); SS/A/12 (Hand_Tool_Catalogue_low_ p226)
- ORD 01011 printed for: SS/A/2-3-4-6/ST (Precision_Catalogue_CA_0 p7); SS/A/2-3-4-6/ST (Hand_Tool_Catalogue_low_ p226)
- ORD 01012 printed for: SS/A/2-4-6/ST (Precision_Catalogue_CA_0 p7); SS/A/2-4-6/ST (Hand_Tool_Catalogue_low_ p226)
- ORD 01400 printed for: ID/3 (Precision_Catalogue_CA_0 p10); ID/3 (Hand_Tool_Catalogue_low_ p224)
- ORD 01401 printed for: ID/4 (Precision_Catalogue_CA_0 p10); ID/4 (Hand_Tool_Catalogue_low_ p224)
- ORD 01402 printed for: ID/6 (Precision_Catalogue_CA_0 p10); ID/6 (Hand_Tool_Catalogue_low_ p224)
- ORD 01403 printed for: ID/8 (Precision_Catalogue_CA_0 p10); ID/8 (Hand_Tool_Catalogue_low_ p224)
- ORD 01404 printed for: ID/10 (Precision_Catalogue_CA_0 p10); ID/10 (Hand_Tool_Catalogue_low_ p224)
- ORD 01405 printed for: ID/12 (Precision_Catalogue_CA_0 p10); ID/12 (Hand_Tool_Catalogue_low_ p224)
- ORD 01410 printed for: OD/3 (Precision_Catalogue_CA_0 p10); OD/3 (Hand_Tool_Catalogue_low_ p224)
- ORD 01411 printed for: OD/4 (Precision_Catalogue_CA_0 p10); OD/4 (Hand_Tool_Catalogue_low_ p224)
- ORD 01412 printed for: OD/6 (Precision_Catalogue_CA_0 p10); OD/6 (Hand_Tool_Catalogue_low_ p224)
- ORD 01413 printed for: OD/8 (Precision_Catalogue_CA_0 p10); OD/8 (Hand_Tool_Catalogue_low_ p224)
- ORD 01414 printed for: OD/10 (Precision_Catalogue_CA_0 p10); OD/10 (Hand_Tool_Catalogue_low_ p224)
- ORD 01415 printed for: OD/12 (Precision_Catalogue_CA_0 p10); OD/12 (Hand_Tool_Catalogue_low_ p224)
- ORD 01420 printed for: DD/3 (Precision_Catalogue_CA_0 p10); DD/3 (Hand_Tool_Catalogue_low_ p224)
- ORD 01421 printed for: DD/4 (Precision_Catalogue_CA_0 p10); DD/4 (Hand_Tool_Catalogue_low_ p224)
- ORD 01422 printed for: DD/6 (Precision_Catalogue_CA_0 p10); DD/6 (Hand_Tool_Catalogue_low_ p224)
- ORD 01423 printed for: DD/8 (Precision_Catalogue_CA_0 p10); DD/8 (Hand_Tool_Catalogue_low_ p224)
- ORD 01424 printed for: DD/10 (Precision_Catalogue_CA_0 p10); DD/10 (Hand_Tool_Catalogue_low_ p224)
- ORD 01425 printed for: DD/12 (Precision_Catalogue_CA_0 p10); DD/12 (Hand_Tool_Catalogue_low_ p224)
- ORD 03521 printed for: CS/1 (Precision_Catalogue_CA_0 p15); CS/1 (Hand_Tool_Catalogue_low_ p230)
- ORD 03522 printed for: CS/2 (Precision_Catalogue_CA_0 p15); CS/2 (Hand_Tool_Catalogue_low_ p230)
- ORD 09110 printed for: DS/13-16 (Precision_Catalogue_CA_0 p66); DS/13-16 (Hand_Tool_Catalogue_low_ p233)
- ORD 09111 printed for: DS/0-1 (Precision_Catalogue_CA_0 p66); DS/0-1 (Hand_Tool_Catalogue_low_ p233)
- ORD 09112 printed for: DS/1-5-16 (Precision_Catalogue_CA_0 p66); DS/1-5-16 (Hand_Tool_Catalogue_low_ p233)
- ORD 09113 printed for: DS/1-1-2 (Precision_Catalogue_CA_0 p66); DS/1-1-2 (Hand_Tool_Catalogue_low_ p233)
- ORD 09114 printed for: DS/0-2 (Precision_Catalogue_CA_0 p66); DS/0-2 (Hand_Tool_Catalogue_low_ p233)
- ORD 09116 printed for: DS/2-1-2 (Precision_Catalogue_CA_0 p66); DS/2-1-2 (Hand_Tool_Catalogue_low_ p233)
- ORD 09220 printed for: ARWR/SG/00 (Precision_Catalogue_CA_0 p65); ARWR/SG/00 (Hand_Tool_Catalogue_low_ p233)
- ORD 09221 printed for: ARWR/SG/0 (Precision_Catalogue_CA_0 p65); ARWR/SG/0 (Hand_Tool_Catalogue_low_ p233)
- ORD 09222 printed for: ARWR/SG/5 (Precision_Catalogue_CA_0 p65); ARWR/SG/5 (Hand_Tool_Catalogue_low_ p233)
- ORD 09223 printed for: ARWR/SG/6 (Precision_Catalogue_CA_0 p65); ARWR/SG/6 (Hand_Tool_Catalogue_low_ p233)
- ORD 09224 printed for: ARWR/SG/7 (Precision_Catalogue_CA_0 p65); ARWR/SG/7 (Hand_Tool_Catalogue_low_ p233)
- ORD 09225 printed for: ARWR/SG/8 (Precision_Catalogue_CA_0 p65); ARWR/SG/8 (Hand_Tool_Catalogue_low_ p233)
- ORD 34575 printed for: KIT/HMID/3S/ST (Hand_Tool_Catalogue_low_ p22); KIT/HMR/SF/4ST (Hand_Tool_Catalogue_low_ p47)
- ORD 35120 printed for: DPV/UG/75 (Precision_Catalogue_CA_0 p79); DPV/UG/75 (Hand_Tool_Catalogue_low_ p94)
- ORD 35121 printed for: DPV/UG/100 (Precision_Catalogue_CA_0 p79); DPV/UG/100 (Hand_Tool_Catalogue_low_ p94)
- ORD 35122 printed for: DPV/UG/125 (Precision_Catalogue_CA_0 p79); DPV/UG/125 (Hand_Tool_Catalogue_low_ p94)
- ORD 35125 printed for: DPV/UG/3/100 (Precision_Catalogue_CA_0 p79); DPV/UG/3/100 (Hand_Tool_Catalogue_low_ p94)
- ORD 39941 printed for: ISKT/H/1-2/22 (Hand_Tool_Catalogue_low_ p154); ISKT/H/1-2/24 (Hand_Tool_Catalogue_low_ p154)
- ORD 40002 printed for: MTB/5 (tools_storage.pdf p20); MTB/5 (Hand_Tool_Catalogue_low_ p193)
- ORD 40003 printed for: MTB/5T (tools_storage.pdf p20); MTB/5T (Hand_Tool_Catalogue_low_ p193)
- ORD 40390 printed for: SKT/H/1-2/UG/ST50 (Hand_Tool_Catalogue_low_ p141); KIT/SKT/H/1-2/27/UG (Hand_Tool_Catalogue_low_ p151)
- ORD 43509 printed for: HC/18/3/N (Fluid_Handling_Catalogue p53); HC/18/3/N (Fluid_Handling_Catalogue p59)
- ORD 44030 printed for: RB/1 (Fluid_Handling_Catalogue p137); RB/1 (FUEL.pdf p13)
- ORD 44031 printed for: RB/1H (Fluid_Handling_Catalogue p137); RB/1H (FUEL.pdf p13)
- ORD 44032 printed for: RB/1V (Fluid_Handling_Catalogue p137); RB/1V (FUEL.pdf p13)
- ORD 44040 printed for: FPM/12 (Fluid_Handling_Catalogue p223); FPM-12 (FUEL.pdf p5)
- ORD 44041 printed for: FPM/24 (Fluid_Handling_Catalogue p223); FPM-24 (FUEL.pdf p5)
- ORD 44042 printed for: FPM/115 (Fluid_Handling_Catalogue p223); FPM-115 (FUEL.pdf p5)
- ORD 44043 printed for: FPM/220 (Fluid_Handling_Catalogue p223); FPM-220 (FUEL.pdf p5)
- ORD 44045 printed for: FPM/12/HF (Fluid_Handling_Catalogue p224); FPM/12/HF (FUEL.pdf p6)
- ORD 44050 printed for: GNB/25T/SPL (Fluid_Handling_Catalogue p136); GNB-25T/SPL (FUEL.pdf p14)
- ORD 44052 printed for: GNB/25/3R/SPL (Fluid_Handling_Catalogue p136); GNB-25/3R/SPL (FUEL.pdf p14)
- ORD 44058 printed for: GNB/25/3R/PRO (Fluid_Handling_Catalogue p136); GNB-25/3R/PRO (FUEL.pdf p14)
- ORD 44059 printed for: GNB/25T/PRO (Fluid_Handling_Catalogue p136); GNB-25T/PRO (FUEL.pdf p14)
- ORD 44064 printed for: GNB/25V/3R/SPL (Fluid_Handling_Catalogue p136); GNB-25V/3R/SPL (FUEL.pdf p14)
- ORD 44077 printed for: ZSA/HOS/FPM/12 (Fluid_Handling_Catalogue p223); ZSA/HOS/FPM/12 (Fluid_Handling_Catalogue p298)
- ORD 44080 printed for: RBP/3V (Fluid_Handling_Catalogue p239); RBP/3V (FUEL.pdf p11)
- ORD 44083 printed for: DP/RBP/3V (Fluid_Handling_Catalogue p239); DP/RBP/3V (FUEL.pdf p11)
- ORD 44084 printed for: RBP/3V/F (Fluid_Handling_Catalogue p239); RBP/3V/F (FUEL.pdf p11)
- ORD 44086 printed for: KIT/RBP/3V (Fluid_Handling_Catalogue p239); KIT/RBP/3V (FUEL.pdf p11)
- ORD 44100 printed for: LBP/04 (Fluid_Handling_Catalogue p128); LBP/04 (FUEL.pdf p16)
- ORD 44109 printed for: LBP/85 (Fluid_Handling_Catalogue p236); LBP/85 (FUEL.pdf p17)
- ORD 44120 printed for: LBP/06 (Fluid_Handling_Catalogue p130); LBP/06 (FUEL.pdf p16)
- ORD 44125 printed for: LBP/96 (Fluid_Handling_Catalogue p130); LBP/96 (FUEL.pdf p16)
- ORD 44186 printed for: CMP/12S (Fluid_Handling_Catalogue p260); CMP/12S (FUEL.pdf p19)
- ORD 44187 printed for: QSP/01 (Fluid_Handling_Catalogue p138); QSP/01 (FUEL.pdf p21)
- ORD 44191 printed for: PRP/01 (Fluid_Handling_Catalogue p259); PRP/01 (FUEL.pdf p15)
- ORD 44193 printed for: CMP/12 (Fluid_Handling_Catalogue p260); CMP/12 (FUEL.pdf p19)
- ORD 44194 printed for: GKT/DPP/1 (Fluid_Handling_Catalogue p240); GKT/DPP/1 (FUEL.pdf p20)
- ORD 44195 printed for: DPP/1 (Fluid_Handling_Catalogue p240); DPP/1 (FUEL.pdf p20)
- ORD 44198 printed for: RB/3H (Fluid_Handling_Catalogue p237); RB/3H (FUEL.pdf p12)
- ORD 44309 printed for: A2/TP/1-20 (Fluid_Handling_Catalogue p134); A2/TP/1-20 (Fluid_Handling_Catalogue p145)
- ORD 44338 printed for: SA/HOS/RBP/3V (Fluid_Handling_Catalogue p239); ZSA/HOS/RBP/3V (Fluid_Handling_Catalogue p240); SA/HOS/RBP/3V (FUEL.pdf p11); SA/HOS/RBP/3V (FUEL.pdf p20)
- ORD 44339 printed for: SA/HOS/AA92/A2 (Fluid_Handling_Catalogue p134); SA/HOS/AA92/A2 (Fluid_Handling_Catalogue p137); ZSA/HOS/AA92/A2 (Fluid_Handling_Catalogue p237)
- ORD 44354 printed for: ZSA/CON/FFL/01 (Fluid_Handling_Catalogue p293); ZSA/CON/FFL/01 (Fluid_Handling_Catalogue p294)
- ORD 44390 printed for: FFL-02/B (Fluid_Handling_Catalogue p295); FFL/02/BSP (FUEL.pdf p30)
- ORD 44391 printed for: FFL-02/N (Fluid_Handling_Catalogue p295); FFL/02/N (FUEL.pdf p30)
- ORD 44392 printed for: FFL-02WB/B (Fluid_Handling_Catalogue p295); FFL/02WB/BSP (FUEL.pdf p30)
- ORD 44393 printed for: FFL-02WB/N (Fluid_Handling_Catalogue p295); FFL/02WB/N (FUEL.pdf p30)
- ORD 44394 printed for: FW/FFL-02 (Fluid_Handling_Catalogue p297); FW/FFL-02 (FUEL.pdf p31)
- ORD 44395 printed for: FF/FFL/10 (Fluid_Handling_Catalogue p295); FF/FFL/10 (FUEL.pdf p30)
- ORD 44397 printed for: FF/FFL/10-WB (Fluid_Handling_Catalogue p295); FF/FFL/10-WB (FUEL.pdf p30)
- ORD 45520 printed for: EOP/AC/230 (Fluid_Handling_Catalogue p235); EOP/AC/230 (FUEL.pdf p7)
- ORD 45522 printed for: EOP/AC/110 (Fluid_Handling_Catalogue p235); EOP/AC/110 (FUEL.pdf p7)
- ORD 45530 printed for: EDP/12 (Fluid_Handling_Catalogue p230); EDP/12 (FUEL.pdf p9)
- ORD 45531 printed for: EDP/12M/ST (Fluid_Handling_Catalogue p230); EDP/12M/ST (FUEL.pdf p9)
- ORD 45532 printed for: EDP/12A/ST (Fluid_Handling_Catalogue p230); EDP/12A/ST (FUEL.pdf p9)
- ORD 45533 printed for: EDP/12MD/ST (Fluid_Handling_Catalogue p230); EDP/12MD/ST (FUEL.pdf p9)
- ORD 45534 printed for: EDP/12AD/ST (Fluid_Handling_Catalogue p230); EDP/12AD/ST (FUEL.pdf p9)
- ORD 45535 printed for: EDP/24 (Fluid_Handling_Catalogue p230); EDP/24 (FUEL.pdf p9)
- ORD 45536 printed for: EDP/24M/ST (Fluid_Handling_Catalogue p230); EDP/24M/ST (FUEL.pdf p9)
- ORD 45537 printed for: EDP/24A/ST (Fluid_Handling_Catalogue p230); EDP/24A/ST (FUEL.pdf p9)
- ORD 45538 printed for: EDP/24MD/ST (Fluid_Handling_Catalogue p230); EDP/24MD/ST (FUEL.pdf p9)
- ORD 45539 printed for: EDP/24AD/ST (Fluid_Handling_Catalogue p230); EDP/24AD/ST (FUEL.pdf p9)
- ORD 45540 printed for: DMK/EDP (Fluid_Handling_Catalogue p230); DMK/EDP (FUEL.pdf p9)
- ORD 45570 printed for: FCNA/3-4/N (Fluid_Handling_Catalogue p287); FCNA/3-4/N (FUEL.pdf p27)
- ORD 45571 printed for: FCNA/0-1/N (Fluid_Handling_Catalogue p287); FCNA/0-1/N (FUEL.pdf p27)
- ORD 45572 printed for: FCNA/S/3-4/BSP (Fluid_Handling_Catalogue p287); FCNA/S/3-4/BSP (FUEL.pdf p27)
- ORD 45574 printed for: FCNA/S/0-1/BSP (Fluid_Handling_Catalogue p287); FCNA/S/0-1/BSP (FUEL.pdf p27)
- ORD 45580 printed for: FCN/S/3-4/3-4/BSP (Fluid_Handling_Catalogue p285); FCN/S/3-4/3-4/BSP (FUEL.pdf p26)
- ORD 45581 printed for: FCN/S/0-1/0-1/BSP (Fluid_Handling_Catalogue p285); FCN/S/0-1/0-1/BSP (FUEL.pdf p26)
- ORD 45590 printed for: FCN/S/3-4/3-4/N (Fluid_Handling_Catalogue p285); FCN/S/3-4/3-4/N (FUEL.pdf p26)
- ORD 45591 printed for: FCN/S/0-1/0-1/N (Fluid_Handling_Catalogue p285); FCN/S/0-1/0-1/N (FUEL.pdf p26)
- ORD 45640 printed for: FM/10/0-1/BSP (Fluid_Handling_Catalogue p277); FM-10/0-1/BSP (FUEL.pdf p24)
- ORD 45641 printed for: FM/10G/0-1/N (Fluid_Handling_Catalogue p277); FM-10G/0-1/N (FUEL.pdf p24)
- ORD 45642 printed for: FM/10/0-1/N (Fluid_Handling_Catalogue p277); FM-10/0-1/N (FUEL.pdf p24)
- ORD 45680 printed for: FM-100/3-4/BSP (Fluid_Handling_Catalogue p275); FM-100/3-4/BSP (FUEL.pdf p23)
- ORD 45681 printed for: FM-100/3-4/N (Fluid_Handling_Catalogue p275); FM-100/3-4/N (FUEL.pdf p23)
- ORD 45682 printed for: FM-100G/3-4/N (Fluid_Handling_Catalogue p275); FM-100G/3-4/N (FUEL.pdf p23)
- ORD 45683 printed for: FM-100/0-1/BSP (Fluid_Handling_Catalogue p275); FM-100/0-1/BSP (FUEL.pdf p23)
- ORD 45684 printed for: FM-100/0-1/N (Fluid_Handling_Catalogue p275); FM-100/0-1/N (FUEL.pdf p23)
- ORD 45685 printed for: FM-100G/0-1/N (Fluid_Handling_Catalogue p275); FM-100G/0-1/N (FUEL.pdf p23)
- ORD 45826 printed for: TMK/GP2/A/N (Fluid_Handling_Catalogue p105); TMK/GP3H/A/N (Fluid_Handling_Catalogue p106)
- ORD 45900 printed for: FFS/10/BSP (Fluid_Handling_Catalogue p296); FFS/10/BSP (FUEL.pdf p29)
- ORD 45901 printed for: FFS/10/N (Fluid_Handling_Catalogue p296); FFS/10/N (FUEL.pdf p29)
- ORD 45902 printed for: FFS/10WB/BSP (Fluid_Handling_Catalogue p296); FFS/10WB/BSP (FUEL.pdf p29)
- ORD 45903 printed for: FFS/10WB/N (Fluid_Handling_Catalogue p296); FFS/10WB/N (FUEL.pdf p29)
- ORD 45910 printed for: FF/FFS/10 (Fluid_Handling_Catalogue p296); FF/FFS/10 (FUEL.pdf p29)
- ORD 45911 printed for: FF/FFS/10-WB (Fluid_Handling_Catalogue p296); FF/FFS/10-WB (FUEL.pdf p29)
- ORD 46990 printed for: BRL/G1-CL (Fluid_Handling_Catalogue p25); BRL/G1-CL (Fluid_Handling_Catalogue p37)
- ORD 46991 printed for: BRL/G4-CL (Fluid_Handling_Catalogue p25); BRL/G4-CL (Fluid_Handling_Catalogue p37)
- ORD 61511 printed for: BLD/KNV/5/ST (Hand_Tool_Catalogue_low_ p218); BLD/KNV/5/ST (Hand_Tool_Catalogue_low_ p220)
- ORD 62263 printed for: ESH-630X/BR (Estwing_Hammer_E-03_Inte p5); SHID/6/30/BR (Hand_Tool_Catalogue_low_ p16)
- ORD 62900 printed for: EMLTT/CH-25W (Estwing_Hammer_E-03_Inte p11); EMLTT/CH-45W (Estwing_Hammer_E-03_Inte p11)

## Images

| Association | Count |
| --- | --- |
| Direct product image | 341 |
| Product-family image | 4699 |
| Unresolved candidate | 134 |
| Records with a direct or family image | 5040 |
| Records with no image candidate | 59 |

Unresolved candidates are linked by page position only and must not be shown as the product's image.

## Editorial review notes

| CAT / ORD | Source | Field | Published value | Status |
| --- | --- | --- | --- | --- |
| TCHL/14-10D/2/BL/GRZ / 75422 | tools_storage.pdf p23 | net_weight | 4 KG (21 LBS) | pending_review |
| TCHL/14-10D/2/OR/GRZ / 75421 | tools_storage.pdf p23 | net_weight | 4 KG (21 LBS) | pending_review |
| LED/670 / 55050 | GROZ_LIGHTING_GL-10_1.pdf p7 | dimensions_mm | 24 x 26 x 13 | pending_review |
| LED/670T / 55077 | GROZ_LIGHTING_GL-10_1.pdf p7 | dimensions_mm | 117 × (122 - 192) × 117 | pending_review |
| LED/685T / 55119 | GROZ_LIGHTING_GL-10_1.pdf p9 | dimensions_inch | 28-17/64 × 6-27/64 × 19-9/16 | pending_review |
| LED/800/EU / 55048 | GROZ_LIGHTING_GL-10_1.pdf p10 | dimensions | Dia. 12-1/64" (305 mm) | pending_review |
| LED/800/US / 55051 | GROZ_LIGHTING_GL-10_1.pdf p10 | dimensions | Dia. 12-1/64" (305 mm) | pending_review |
| LED/616/US / — | GROZ_LIGHTING_GL-10_1.pdf p12 | ord_nr | [Not in table] | pending_review |
| LED/616/EU / — | GROZ_LIGHTING_GL-10_1.pdf p12 | ord_nr | [Not in table] | pending_review |
| EMLTT/CH-25W / 62900 | Estwing_Hammer_E-03_Interact p11 | ord_nr | 62900 | pending_review |
| EMLTT/CH-45W / 62900 | Estwing_Hammer_E-03_Interact p11 | ord_nr | 62900 | pending_review |
| EPAX-336F / — | Estwing_Hammer_E-03_Interact p15 | ord_nr | [Not in table] | pending_review |
| MP21/R / 41410 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP21/F / 41420 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP21/RF / 41430 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP21/S / 41530 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22/R / 41411 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22/F / 41421 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22/RF / 41431 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22/S / 41531 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22/4/R / 41412 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22/4/F / 41422 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22/4/RF / 41432 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP23/R / 41413 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP23/F / 41423 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP23/RF / 41433 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP23/S / 41532 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP24/R / 41414 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP24/F / 41424 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP24/RF / 41434 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP24/S / 41533 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP25/R / 41415 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP25/F / 41425 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP25/RF / 41435 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP25/S / 41534 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP21B/R / 41610 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP21B/F / 41620 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP21B/RF / 41630 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22B/R / 41611 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22B/F / 41621 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22B/RF / 41631 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22/4B/R / 41612 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22/4B/F / 41622 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP22/4B/RF / 41632 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP23B/R / 41613 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP23B/F / 41623 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP23B/RF / 41633 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP24B/R / 41614 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP24B/F / 41624 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP24B/RF / 41634 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP25B/R / 41615 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP25B/F / 41625 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| MP25B/RF / 41635 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M10/R / 42220 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M10/F / 42225 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M10/RF / 42230 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15/R / 42221 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15/F / 42226 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15/RF / 42231 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15/BS/R / 42222 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15/BS/F / 42227 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15/BS/RF / 42232 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M40/R / 42223 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M40/F / 42228 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M40/RF / 42233 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M10B/R / 42240 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M10B/F / 42245 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M10B/RF / 42250 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15B/R / 42241 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15B/F / 42246 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15B/RF / 42251 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15B/BS/R / 42242 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15B/BS/F / 42247 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M15B/BS/RF / 42252 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M40B/R / 42243 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M40B/F / 42248 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| M40B/RF / 42253 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| OC/1/R30 / 41810 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| OC/1/F / 41815 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| OC/2/R30 / 41811 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| OC/2/F / 41816 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| OC/15/BS/R / 41820 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| OC/15/BS/F / 41825 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| OC/40/R / 41821 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| OC/40/F / 41826 | Fluid_Handling_Catalogue_spr p183 | specifications | [Not read] | pending_review |
| HRE/AW/10M/3-8/B / — | Fluid_Handling_Catalogue_spr p204 | ord_nr | [Not in table] | pending_review |
| HRE/AW/10M/3-8/N / — | Fluid_Handling_Catalogue_spr p204 | ord_nr | [Not in table] | pending_review |
| HRE/AW/15M/3-8/B / — | Fluid_Handling_Catalogue_spr p204 | ord_nr | [Not in table] | pending_review |
| HRE/AW/15M/3-8/N / — | Fluid_Handling_Catalogue_spr p204 | ord_nr | [Not in table] | pending_review |
| HRE/AW/10M/1-2/B / — | Fluid_Handling_Catalogue_spr p204 | ord_nr | [Not in table] | pending_review |
| HRE/AW/10M/1-2/N / — | Fluid_Handling_Catalogue_spr p204 | ord_nr | [Not in table] | pending_review |
| HRE/AW/15M/1-2/B / — | Fluid_Handling_Catalogue_spr p204 | ord_nr | [Not in table] | pending_review |
| HRE/AW/15M/1-2/N / — | Fluid_Handling_Catalogue_spr p204 | ord_nr | [Not in table] | pending_review |
| BID/13/20-2/L1/EU / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| BID/13/20-2/L2/EU / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| RB/BID/20L/2.0 / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| BC/BID/BIW/2.4A/EU / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/400/20-4/L1/EU / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/400/20-4/L2/EU / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/600/20-4/L1/EU / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/600/20-4/L2/EU / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/1000/20-8/L1/EU / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/1000/20-8/L2/EU / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| RB/BIW/20L/4.0 / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| RB/BIW/20L/8.0 / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| BC/BIW/4.5A/EU / — | GROZ_Industrial_Price_List_2 p4 | ord_nr | [Not printed] | pending_review |
| CHID/2.5/12 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| CHID/4/12 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| CHID/4/16 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| CHID/SF/2.5/12 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| CHID/SF/4/12 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/6/24 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/6/30 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/8/24 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/8/30 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/8/36 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/10/30 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/12/30 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/14/30 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/20/36 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/SF/6/30 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/SF/8/30 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/SF/10/30 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/SF/12/30 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| SHID/SF/14/36 / — | GROZ_Industrial_Price_List_2 p5 | ord_nr | [Not printed] | pending_review |
| CHID/2.5/12/CU / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| CHID/4/12/CU / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| SHID/8/24/CU / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| SHID/14/30/CU / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| SHID/2.5/12/BR / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| SHID/4/12/BR / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| SHID/4/16/BR / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| SHID/6/30/BR / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| SHID/8/30/BR / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| BPID/16/14 / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| BPID/20/14 / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| BPID/24/14 / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| BPID/32/14 / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| BPID/48/14 / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| BPID/SF/24/14 / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| CPID/2/16 / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| CPID/3/16 / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| CLID/16/13 / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| BPLV/32/15 / — | GROZ_Industrial_Price_List_2 p6 | ord_nr | [Not printed] | pending_review |
| DHLV/2.5/12 / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| MLTR/16B/HW / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| MLTR/16W/HW / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| MLTR/20B/HW / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| MLTR/20W/HW / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| MLTR/16B/BW / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| MLTR/16W/BW / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| MLTR/20B/BW / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| MLTR/20W/BW / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| HMR/SF/25 / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| KIT/HMR/SF/4ST / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| HD/PR/HMR/25 / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| HD/RB/HMR/25 / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| HD/BR/HMR/25 / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| HD/CU/HMR/25 / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| IPW/201 / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| IPW/301 / — | GROZ_Industrial_Price_List_2 p7 | ord_nr | [Not printed] | pending_review |
| IPW/401 / — | GROZ_Industrial_Price_List_2 p8 | ord_nr | [Not printed] | pending_review |
| IPW/501 / — | GROZ_Industrial_Price_List_2 p8 | ord_nr | [Not printed] | pending_review |
| RTC/27-10/3/GRZ / — | GROZ_Industrial_Price_List_2 p8 | ord_nr | [Not printed] | pending_review |
| RTC/27-20/1/GRZ / — | GROZ_Industrial_Price_List_2 p8 | ord_nr | [Not printed] | pending_review |
| RTC/27-10D/1/148/AU / — | GROZ_Industrial_Price_List_2 p8 | ord_nr | [Not printed] | pending_review |
| RTC/27-10D/1/90/AU / — | GROZ_Industrial_Price_List_2 p8 | ord_nr | [Not printed] | pending_review |
| MTB/5/84/AU / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| MTB/5/64/AU / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| MPAD/F/8-11 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| MPAD/F/5-18 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| MPAD/F/11-19 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| MTH/12S/ST2 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| MTH/24S/ST2 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| TQW/RT/3-8/25 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| TQW/RT/3-8/50 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| TQW/RT/1-2/100 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| TQW/RT/1-2/200 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| TQW/RT/1-2/340 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| TQW/RT/3-4/750 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| TQW/RT/0-1/1000 / — | GROZ_Industrial_Price_List_2 p9 | ord_nr | [Not printed] | pending_review |
| TQ/10S/38-140N/G / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| TQ/10S/12-200N/G / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| TQ/10S/12-340N/G / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| TQW/CL/1-2/135 / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| TQW/CL/1-2/225 / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| TQW/AL/3-4/760 / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| TQW/AL/0-1/2000 / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| TQM/A/1-2/3-4/15 / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| TQM/A/3-4/0-1/30 / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| BPL/2J/3 / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| BPL/2J/4 / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| BPL/2J/6 / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| BPL/2J/8 / — | GROZ_Industrial_Price_List_2 p10 | ord_nr | [Not printed] | pending_review |
| BPL/3J/3 / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| BPL/3J/4 / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| BPL/3J/6 / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| BPL/3J/8 / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| BPL/RT/2T / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| BPL/RT/5T / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| BPL/RT/7T / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| JACK/BT/20W / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| JACK/BT/32W / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| JACK/BT/50W / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| BV/MP/125 / — | GROZ_Industrial_Price_List_2 p11 | ord_nr | [Not printed] | pending_review |
| BV/F/75 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| BV/F/100 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| BV/F/125 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| BV/F/150 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| BV/F/200 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/10 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/11 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/12 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/13 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/14 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/15 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/16 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/17 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/18 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/19 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/21 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/24 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/27 / — | GROZ_Industrial_Price_List_2 p12 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/14D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/17D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/18D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/19D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/20D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/21D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/23D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/1-2/24D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/17 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/19 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/21 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/22 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/24 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/27 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/28 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/29 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/30 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/33 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/35 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/36 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/38 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/41 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/46 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/24D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/27D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/3-4/28D / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/19 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/22 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/24 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/26 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/27 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/29 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/30 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/32 / — | GROZ_Industrial_Price_List_2 p13 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/33 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/35 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/36 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/38 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/41 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/46 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/50 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/55 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/60 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/65 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/27D / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/30D / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/32D / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| ISKT/H/0-1/33D / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| LED/550 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| LED/560 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| LED/670 / — | GROZ_Industrial_Price_List_2 p14 | ord_nr | [Not printed] | pending_review |
| LED/670T / — | GROZ_Industrial_Price_List_2 p15 | ord_nr | [Not printed] | pending_review |
| LED/685 / — | GROZ_Industrial_Price_List_2 p15 | ord_nr | [Not printed] | pending_review |
| LED/685T / — | GROZ_Industrial_Price_List_2 p15 | ord_nr | [Not printed] | pending_review |
| LED/602/EU / — | GROZ_Industrial_Price_List_2 p15 | ord_nr | [Not printed] | pending_review |
| LED/612/EU / — | GROZ_Industrial_Price_List_2 p16 | ord_nr | [Not printed] | pending_review |
| LED/616/EU / — | GROZ_Industrial_Price_List_2 p16 | ord_nr | [Not printed] | pending_review |
| LED/621 / — | GROZ_Industrial_Price_List_2 p16 | ord_nr | [Not printed] | pending_review |
| LED/390 / — | GROZ_Industrial_Price_List_2 p16 | ord_nr | [Not printed] | pending_review |
| LED/385 / — | GROZ_Industrial_Price_List_2 p16 | ord_nr | [Not printed] | pending_review |
| LED/395 / — | GROZ_Industrial_Price_List_2 p17 | ord_nr | [Not printed] | pending_review |
| LED/398 / — | GROZ_Industrial_Price_List_2 p17 | ord_nr | [Not printed] | pending_review |
| LED/376U / — | GROZ_Industrial_Price_List_2 p17 | ord_nr | [Not printed] | pending_review |
| LED/185 / — | GROZ_Industrial_Price_List_2 p17 | ord_nr | [Not printed] | pending_review |
| LED/187 / — | GROZ_Industrial_Price_List_2 p17 | ord_nr | [Not printed] | pending_review |
| LED/186 / — | GROZ_Industrial_Price_List_2 p17 | ord_nr | [Not printed] | pending_review |
| LED/345A / — | GROZ_Industrial_Price_List_2 p18 | ord_nr | [Not printed] | pending_review |
| LED/356 / — | GROZ_Industrial_Price_List_2 p18 | ord_nr | [Not printed] | pending_review |
| LED/353 / — | GROZ_Industrial_Price_List_2 p18 | ord_nr | [Not printed] | pending_review |
| LED/402 / — | GROZ_Industrial_Price_List_2 p18 | ord_nr | [Not printed] | pending_review |
| LED/175 / — | GROZ_Industrial_Price_List_2 p18 | ord_nr | [Not printed] | pending_review |
| LED/160 / — | GROZ_Industrial_Price_List_2 p18 | ord_nr | [Not printed] | pending_review |
| LED/145 / — | GROZ_Industrial_Price_List_2 p19 | ord_nr | [Not printed] | pending_review |
| LED/191 / — | GROZ_Industrial_Price_List_2 p19 | ord_nr | [Not printed] | pending_review |
| LED/337 / — | GROZ_Industrial_Price_List_2 p19 | ord_nr | [Not printed] | pending_review |
| LED/176 / — | GROZ_Industrial_Price_List_2 p19 | ord_nr | [Not printed] | pending_review |
| LED/220 / — | GROZ_Industrial_Price_List_2 p19 | ord_nr | [Not printed] | pending_review |
| LED/225 / — | GROZ_Industrial_Price_List_2 p19 | ord_nr | [Not printed] | pending_review |
| LED/250HP/UV / — | GROZ_Industrial_Price_List_2 p20 | ord_nr | [Not printed] | pending_review |
| LED/505 / — | GROZ_Industrial_Price_List_2 p20 | ord_nr | [Not printed] | pending_review |
| LED/501 / — | GROZ_Industrial_Price_List_2 p20 | ord_nr | [Not printed] | pending_review |
| LED/502 / — | GROZ_Industrial_Price_List_2 p20 | ord_nr | [Not printed] | pending_review |
| LED/501S / — | GROZ_Industrial_Price_List_2 p20 | ord_nr | [Not printed] | pending_review |
| LED/530 / — | GROZ_Industrial_Price_List_2 p20 | ord_nr | [Not printed] | pending_review |
| LED/512 / — | GROZ_Industrial_Price_List_2 p20 | ord_nr | [Not printed] | pending_review |
| LED/545 / — | GROZ_Industrial_Price_List_2 p20 | ord_nr | [Not printed] | pending_review |
| LED/541 / — | GROZ_Industrial_Price_List_2 p20 | ord_nr | [Not printed] | pending_review |
| LED/701 / — | GROZ_Industrial_Price_List_2 p21 | ord_nr | [Not printed] | pending_review |
| LED/711 / — | GROZ_Industrial_Price_List_2 p21 | ord_nr | [Not printed] | pending_review |
| LED/721 / — | GROZ_Industrial_Price_List_2 p21 | ord_nr | [Not printed] | pending_review |
| G1R/HD/B / — | GROZ_Industrial_Price_List_2 p21 | ord_nr | [Not printed] | pending_review |
| G1R/HD/B-CL / — | GROZ_Industrial_Price_List_2 p21 | ord_nr | [Not printed] | pending_review |
| G77RF-18/B / — | GROZ_Industrial_Price_List_2 p21 | ord_nr | [Not printed] | pending_review |
| AGG/1R/B / — | GROZ_Industrial_Price_List_2 p21 | ord_nr | [Not printed] | pending_review |
| BGG/20-4/L1/EU / — | GROZ_Industrial_Price_List_2 p22 | ord_nr | [Not printed] | pending_review |
| RB/BGG/20-4L1 / — | GROZ_Industrial_Price_List_2 p22 | ord_nr | [Not printed] | pending_review |
| BC/BGG/20-4L1/EU / — | GROZ_Industrial_Price_List_2 p22 | ord_nr | [Not printed] | pending_review |
| HOS/BG/40/N / — | GROZ_Industrial_Price_List_2 p22 | ord_nr | [Not printed] | pending_review |
| RGG/12L / — | GROZ_Industrial_Price_List_2 p22 | ord_nr | [Not printed] | pending_review |
| GAK/7 / — | GROZ_Industrial_Price_List_2 p22 | ord_nr | [Not printed] | pending_review |
| GAK/P1/8ST/B / — | GROZ_Industrial_Price_List_2 p22 | ord_nr | [Not printed] | pending_review |
| GAK/E1/11ST/B / — | GROZ_Industrial_Price_List_2 p22 | ord_nr | [Not printed] | pending_review |
| BEP/10 / — | GROZ_Industrial_Price_List_2 p22 | ord_nr | [Not printed] | pending_review |
| GFT/KIT/M-44 / — | GROZ_Industrial_Price_List_2 p23 | ord_nr | [Not printed] | pending_review |
| GFT/KIT/M-80 / — | GROZ_Industrial_Price_List_2 p23 | ord_nr | [Not printed] | pending_review |
| GFD/PA/1/B / — | GROZ_Industrial_Price_List_2 p23 | ord_nr | [Not printed] | pending_review |
| GFD/PA/2/B / — | GROZ_Industrial_Price_List_2 p23 | ord_nr | [Not printed] | pending_review |
| GFD/PA/6/B / — | GROZ_Industrial_Price_List_2 p23 | ord_nr | [Not printed] | pending_review |
| VGP/HD/6A / — | GROZ_Industrial_Price_List_2 p23 | ord_nr | [Not printed] | pending_review |
| VGP/HD/10A / — | GROZ_Industrial_Price_List_2 p23 | ord_nr | [Not printed] | pending_review |
| GS/5 / — | GROZ_Industrial_Price_List_2 p23 | ord_nr | [Not printed] | pending_review |
| GP1/ST/501/BSP / — | GROZ_Industrial_Price_List_2 p24 | ord_nr | [Not printed] | pending_review |
| GP2/ST/501/BSP / — | GROZ_Industrial_Price_List_2 p24 | ord_nr | [Not printed] | pending_review |
| GP3/ST4/501/BSP / — | GROZ_Industrial_Price_List_2 p24 | ord_nr | [Not printed] | pending_review |
| GP3/501/BSP / — | GROZ_Industrial_Price_List_2 p24 | ord_nr | [Not printed] | pending_review |
| GP3/501/N / — | GROZ_Industrial_Price_List_2 p24 | ord_nr | [Not printed] | pending_review |
| TMK/GP1/A/BSP / — | GROZ_Industrial_Price_List_2 p24 | ord_nr | [Not printed] | pending_review |
| TMK/GP2/A/BSP / — | GROZ_Industrial_Price_List_2 p24 | ord_nr | [Not printed] | pending_review |
| TMK/GP3H/A/BSP / — | GROZ_Industrial_Price_List_2 p25 | ord_nr | [Not printed] | pending_review |
| TMK1/GP3H/B/BSP / — | GROZ_Industrial_Price_List_2 p25 | ord_nr | [Not printed] | pending_review |
| GPH/1/ST/BSP / — | GROZ_Industrial_Price_List_2 p25 | ord_nr | [Not printed] | pending_review |
| GPH/2/ST/BSP / — | GROZ_Industrial_Price_List_2 p25 | ord_nr | [Not printed] | pending_review |
| GPH/3/ST/BSP / — | GROZ_Industrial_Price_List_2 p25 | ord_nr | [Not printed] | pending_review |
| APG/HD/Z/1-4F/B / — | GROZ_Industrial_Price_List_2 p25 | ord_nr | [Not printed] | pending_review |
| APG/Z/1-4F/B / — | GROZ_Industrial_Price_List_2 p25 | ord_nr | [Not printed] | pending_review |
| APG/HD/Z/1-4F/GM/B / — | GROZ_Industrial_Price_List_2 p25 | ord_nr | [Not printed] | pending_review |
| V25/3R/SPL/F / — | GROZ_Industrial_Price_List_2 p25 | ord_nr | [Not printed] | pending_review |
| V12W / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| V16W / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| V30W / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| ATP/1 / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| ATP/1H / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| ATP/SS/1 / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| ATP/SS/1H / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| OPH/S-T3/61B/BSP / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| OP/S/11B/BSP / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| OP/T3/11B/BSP / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| OPK/T3/11B/BSP / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| OP/S/31B/BSP / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| OP/T3/31B/BSP / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| OPK/T3/31B/BSP / — | GROZ_Industrial_Price_List_2 p26 | ord_nr | [Not printed] | pending_review |
| OP/S/51B/BSP / — | GROZ_Industrial_Price_List_2 p27 | ord_nr | [Not printed] | pending_review |
| OP/T3/51B/BSP / — | GROZ_Industrial_Price_List_2 p27 | ord_nr | [Not printed] | pending_review |
| OPK/T3/51B/BSP / — | GROZ_Industrial_Price_List_2 p27 | ord_nr | [Not printed] | pending_review |
| OP/T3/SS/BSP / — | GROZ_Industrial_Price_List_2 p27 | ord_nr | [Not printed] | pending_review |
| TMK/OP3/A/BSP / — | GROZ_Industrial_Price_List_2 p27 | ord_nr | [Not printed] | pending_review |
| TMK/OP5H/A/BSP / — | GROZ_Industrial_Price_List_2 p27 | ord_nr | [Not printed] | pending_review |
| TMK1/OP3H/B1/BSP / — | GROZ_Industrial_Price_List_2 p27 | ord_nr | [Not printed] | pending_review |
| TMK1/OP3/B1/BSP / — | GROZ_Industrial_Price_List_2 p27 | ord_nr | [Not printed] | pending_review |
| TMK1/OP5/B1/BSP / — | GROZ_Industrial_Price_List_2 p27 | ord_nr | [Not printed] | pending_review |
| OPM/220 / — | GROZ_Industrial_Price_List_2 p28 | ord_nr | [Not printed] | pending_review |
| OPM/220/HF / — | GROZ_Industrial_Price_List_2 p28 | ord_nr | [Not printed] | pending_review |
| OPM/12 / — | GROZ_Industrial_Price_List_2 p28 | ord_nr | [Not printed] | pending_review |
| AODD/1-4/FPT/N / — | GROZ_Industrial_Price_List_2 p28 | ord_nr | [Not printed] | pending_review |
| AODD/1-2/BAH/N / — | GROZ_Industrial_Price_List_2 p28 | ord_nr | [Not printed] | pending_review |
| AODD/1-2/FPT/N / — | GROZ_Industrial_Price_List_2 p28 | ord_nr | [Not printed] | pending_review |
| AODD/1-2/FPS/N / — | GROZ_Industrial_Price_List_2 p28 | ord_nr | [Not printed] | pending_review |
| AODD/3-4/BAH/N / — | GROZ_Industrial_Price_List_2 p28 | ord_nr | [Not printed] | pending_review |
| AODD/3-4/BPS/N / — | GROZ_Industrial_Price_List_2 p29 | ord_nr | [Not printed] | pending_review |
| AODD/0-1/BAH/N / — | GROZ_Industrial_Price_List_2 p29 | ord_nr | [Not printed] | pending_review |
| OM/10/1-2/BSP / — | GROZ_Industrial_Price_List_2 p29 | ord_nr | [Not printed] | pending_review |
| OM/10/OGN/RM/B / — | GROZ_Industrial_Price_List_2 p29 | ord_nr | [Not printed] | pending_review |
| OM/300/PS/RA/BSP / — | GROZ_Industrial_Price_List_2 p29 | ord_nr | [Not printed] | pending_review |
| OGN/SA/1-2R/B / — | GROZ_Industrial_Price_List_2 p29 | ord_nr | [Not printed] | pending_review |
| OGN/SM/1-2R/B / — | GROZ_Industrial_Price_List_2 p29 | ord_nr | [Not printed] | pending_review |
| SG/20 / — | GROZ_Industrial_Price_List_2 p29 | ord_nr | [Not printed] | pending_review |
| HR/AW/10M/3-8/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/AW/15M/3-8/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/AW/10M/1-2/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/AW/15M/1-2/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/OL/10M/3-8/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/OL/15M/3-8/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/OL/10M/1-2/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/OL/15M/1-2/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/GR/10M/1-4/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/GR/15M/1-4/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/GR/10M/3-8/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| HR/GR/15M/3-8/B / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| EWOP/220/EU / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| EWOP/12 / — | GROZ_Industrial_Price_List_2 p30 | ord_nr | [Not printed] | pending_review |
| AODD/25/BAH/N / — | GROZ_Industrial_Price_List_2 p31 | ord_nr | [Not printed] | pending_review |
| AODD/15/BAH/N / — | GROZ_Industrial_Price_List_2 p31 | ord_nr | [Not printed] | pending_review |
| AODD/15/BPS/N / — | GROZ_Industrial_Price_List_2 p31 | ord_nr | [Not printed] | pending_review |
| WOD/68A / — | GROZ_Industrial_Price_List_2 p31 | ord_nr | [Not printed] | pending_review |
| WOD/P/18G / — | GROZ_Industrial_Price_List_2 p31 | ord_nr | [Not printed] | pending_review |
| TD/68G / — | GROZ_Industrial_Price_List_2 p32 | ord_nr | [Not printed] | pending_review |
| TD/90G / — | GROZ_Industrial_Price_List_2 p32 | ord_nr | [Not printed] | pending_review |
| TD/68P / — | GROZ_Industrial_Price_List_2 p32 | ord_nr | [Not printed] | pending_review |
| TD/90P / — | GROZ_Industrial_Price_List_2 p32 | ord_nr | [Not printed] | pending_review |
| TD/68E/12 / — | GROZ_Industrial_Price_List_2 p32 | ord_nr | [Not printed] | pending_review |
| TD/90E/12 / — | GROZ_Industrial_Price_List_2 p32 | ord_nr | [Not printed] | pending_review |
| TD/17G / — | GROZ_Industrial_Price_List_2 p32 | ord_nr | [Not printed] | pending_review |
| TD/17P / — | GROZ_Industrial_Price_List_2 p32 | ord_nr | [Not printed] | pending_review |
| TD/17E/220/EU / — | GROZ_Industrial_Price_List_2 p33 | ord_nr | [Not printed] | pending_review |
| TD/17E/12 / — | GROZ_Industrial_Price_List_2 p33 | ord_nr | [Not printed] | pending_review |
| FPM/12/D / — | GROZ_Industrial_Price_List_2 p33 | ord_nr | [Not printed] | pending_review |
| FPM/24/D / — | GROZ_Industrial_Price_List_2 p33 | ord_nr | [Not printed] | pending_review |
| FPM/12/MT/D / — | GROZ_Industrial_Price_List_2 p33 | ord_nr | [Not printed] | pending_review |
| FPM/12/FMT/D / — | GROZ_Industrial_Price_List_2 p33 | ord_nr | [Not printed] | pending_review |
| FPM/12/FMT/2000/D / — | GROZ_Industrial_Price_List_2 p33 | ord_nr | [Not printed] | pending_review |
| ZSA/HOS/FPM/12 / — | GROZ_Industrial_Price_List_2 p33 | ord_nr | [Not printed] | pending_review |
| FD/60/12/D / — | GROZ_Industrial_Price_List_2 p33 | ord_nr | [Not printed] | pending_review |
| FD/IOT/60/220 / — | GROZ_Industrial_Price_List_2 p33 | ord_nr | [Not printed] | pending_review |
| CBN/220EU/L/A/D / — | GROZ_Industrial_Price_List_2 p34 | ord_nr | [Not printed] | pending_review |
| OBN/60/220EU/L/A / — | GROZ_Industrial_Price_List_2 p34 | ord_nr | [Not printed] | pending_review |
| OBN/80/220EU/L/A / — | GROZ_Industrial_Price_List_2 p34 | ord_nr | [Not printed] | pending_review |
| DP/12 / — | GROZ_Industrial_Price_List_2 p34 | ord_nr | [Not printed] | pending_review |
| DP/12M/ST / — | GROZ_Industrial_Price_List_2 p34 | ord_nr | [Not printed] | pending_review |
| DP/12MD/ST / — | GROZ_Industrial_Price_List_2 p34 | ord_nr | [Not printed] | pending_review |
| EDP/HD/24M/ST / — | GROZ_Industrial_Price_List_2 p34 | ord_nr | [Not printed] | pending_review |
| RBP/3V / — | GROZ_Industrial_Price_List_2 p34 | ord_nr | [Not printed] | pending_review |
| RBP/3V/H / — | GROZ_Industrial_Price_List_2 p34 | ord_nr | [Not printed] | pending_review |
| RB/3H / — | GROZ_Industrial_Price_List_2 p35 | ord_nr | [Not printed] | pending_review |
| FM/10/0-1/BSP / — | GROZ_Industrial_Price_List_2 p35 | ord_nr | [Not printed] | pending_review |
| FM/OV-10/BSP / — | GROZ_Industrial_Price_List_2 p35 | ord_nr | [Not printed] | pending_review |
| MFM/M10/BSP / — | GROZ_Industrial_Price_List_2 p35 | ord_nr | [Not printed] | pending_review |
| FCN/S/3-4/3-4/N / — | GROZ_Industrial_Price_List_2 p35 | ord_nr | [Not printed] | pending_review |
| FCN/S/0-1/0-1/N / — | GROZ_Industrial_Price_List_2 p35 | ord_nr | [Not printed] | pending_review |
| FCNA/3-4A/N / — | GROZ_Industrial_Price_List_2 p35 | ord_nr | [Not printed] | pending_review |
| FCNA/0-1/N / — | GROZ_Industrial_Price_List_2 p35 | ord_nr | [Not printed] | pending_review |
| ZSA/HOS/FPM/12 / — | GROZ_Industrial_Price_List_2 p35 | ord_nr | [Not printed] | pending_review |
| ZSA/HOS/FPM/12/HF / — | GROZ_Industrial_Price_List_2 p35 | ord_nr | [Not printed] | pending_review |
| FW/FFL-02 / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| FFL-01/B / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| FFL/01/3-4/N / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| FF/FFL/10-ST / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| FF/FFL/10-WB/ST / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| ZSA/CON/FFL/01 / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| FFS/10/BSP / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| FFS/10WB/BSP / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| FF/FFS/10 / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| FF/FFS/10-WB / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| DEFP/12 / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| DEFP/220 / — | GROZ_Industrial_Price_List_2 p36 | ord_nr | [Not printed] | pending_review |
| AD/40/220/D / — | GROZ_Industrial_Price_List_2 p37 | ord_nr | [Not printed] | pending_review |
| AD/IOT/40/220 / — | GROZ_Industrial_Price_List_2 p37 | ord_nr | [Not printed] | pending_review |
| EOP/DEF/DC/12 / — | GROZ_Industrial_Price_List_2 p37 | ord_nr | [Not printed] | pending_review |
| EOP/DEF/AC/230 / — | GROZ_Industrial_Price_List_2 p37 | ord_nr | [Not printed] | pending_review |
| KIT/IBC/DEF/1/EU / — | GROZ_Industrial_Price_List_2 p37 | ord_nr | [Not printed] | pending_review |
| KIT/IBC/DEF/2/EU/D / — | GROZ_Industrial_Price_List_2 p37 | ord_nr | [Not printed] | pending_review |
| KIT/IBC/DEF/3/EU/D / — | GROZ_Industrial_Price_List_2 p37 | ord_nr | [Not printed] | pending_review |
| KIT/IBC/DEF/4/EU/D / — | GROZ_Industrial_Price_List_2 p38 | ord_nr | [Not printed] | pending_review |
| KIT/IBC/DEF/5/EU/D / — | GROZ_Industrial_Price_List_2 p38 | ord_nr | [Not printed] | pending_review |
| KIT/DRM/DEF/1/EU / — | GROZ_Industrial_Price_List_2 p38 | ord_nr | [Not printed] | pending_review |
| KIT/DRM/DEF/2/EU/D / — | GROZ_Industrial_Price_List_2 p38 | ord_nr | [Not printed] | pending_review |
| KIT/DRM/DEF/3/EU/D / — | GROZ_Industrial_Price_List_2 p38 | ord_nr | [Not printed] | pending_review |
| KIT/DRM/DEF/4/EU/D / — | GROZ_Industrial_Price_List_2 p38 | ord_nr | [Not printed] | pending_review |
| EDR/55T/AC/EU / — | GROZ_Industrial_Price_List_2 p39 | ord_nr | [Not printed] | pending_review |
| GNB/SS/25/3R/SPL / — | GROZ_Industrial_Price_List_2 p39 | ord_nr | [Not printed] | pending_review |
| CMP/12 / — | GROZ_Industrial_Price_List_2 p39 | ord_nr | [Not printed] | pending_review |
| PRP/01 / — | GROZ_Industrial_Price_List_2 p39 | ord_nr | [Not printed] | pending_review |
| FCN/NY/HB/3-4 / — | GROZ_Industrial_Price_List_2 p39 | ord_nr | [Not printed] | pending_review |
| FCNA/SS/HB/3-4 / — | GROZ_Industrial_Price_List_2 p39 | ord_nr | [Not printed] | pending_review |
| TRL/180H / — | GROZ_Industrial_Price_List_2 p40 | ord_nr | [Not printed] | pending_review |
| CART/400P / — | GROZ_Industrial_Price_List_2 p40 | ord_nr | [Not printed] | pending_review |
| CART/400 / — | GROZ_Industrial_Price_List_2 p40 | ord_nr | [Not printed] | pending_review |
| ABG/1/1-4F/BSP / — | GROZ_Industrial_Price_List_2 p40 | ord_nr | [Not printed] | pending_review |
| ABG/3/1-4F/BSP / — | GROZ_Industrial_Price_List_2 p40 | ord_nr | [Not printed] | pending_review |
| FRCLM136134-S/WG / — | GROZ_Industrial_Price_List_2 p40 | ord_nr | [Not printed] | pending_review |
| FRCLM156334-S/WG / — | GROZ_Industrial_Price_List_2 p40 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/400X/20-4/L1/EU / — | GROZ_Power_Tools_2026.pdf p5 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/400X/20-4/L2/EU / — | GROZ_Power_Tools_2026.pdf p5 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/600/20-4/L1/EU / — | GROZ_Power_Tools_2026.pdf p5 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/600/20-4/L2/EU / — | GROZ_Power_Tools_2026.pdf p5 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/1000/20-8/L1/EU / — | GROZ_Power_Tools_2026.pdf p5 | ord_nr | [Not printed] | pending_review |
| BIW/1-2/1000/20-8/L2/EU / — | GROZ_Power_Tools_2026.pdf p5 | ord_nr | [Not printed] | pending_review |
| BIW/3-4/1000/20-8/L1/EU / — | GROZ_Power_Tools_2026.pdf p5 | ord_nr | [Not printed] | pending_review |
| BIW/3-4/1000/20-8/L2/EU / — | GROZ_Power_Tools_2026.pdf p5 | ord_nr | [Not printed] | pending_review |
| BID/13/20-2/L1/EU / — | GROZ_Power_Tools_2026.pdf p7 | ord_nr | [Not printed] | pending_review |
| BID/13/20-2/L2/EU / — | GROZ_Power_Tools_2026.pdf p7 | ord_nr | [Not printed] | pending_review |
| ANG/4/680/B/GRZ / — | GROZ_Power_Tools_2026.pdf p9 | ord_nr | [Not printed] | pending_review |
| ANG/4/750/B/GRZ / — | GROZ_Power_Tools_2026.pdf p9 | ord_nr | [Not printed] | pending_review |
| ANG/4/850/B/GRZ / — | GROZ_Power_Tools_2026.pdf p9 | ord_nr | [Not printed] | pending_review |
| ANG/4/950/B/GRZ / — | GROZ_Power_Tools_2026.pdf p9 | ord_nr | [Not printed] | pending_review |
| ANG/4/760/S/GRZ / — | GROZ_Power_Tools_2026.pdf p9 | ord_nr | [Not printed] | pending_review |
| ANG/5/950/S/GRZ / — | GROZ_Power_Tools_2026.pdf p9 | ord_nr | [Not printed] | pending_review |
| ANG/5/1200/L/GRZ / — | GROZ_Power_Tools_2026.pdf p10 | ord_nr | [Not printed] | pending_review |
| ANG/7/2400/L/GRZ / — | GROZ_Power_Tools_2026.pdf p10 | ord_nr | [Not printed] | pending_review |
| RRH/22/600/GRZ / — | GROZ_Power_Tools_2026.pdf p11 | ord_nr | [Not printed] | pending_review |
| RRH/26/800/GRZ / — | GROZ_Power_Tools_2026.pdf p11 | ord_nr | [Not printed] | pending_review |
| MBC/4/1100/GRZ / — | GROZ_Power_Tools_2026.pdf p12 | ord_nr | [Not printed] | pending_review |
| MBC/5/1300/GRZ / — | GROZ_Power_Tools_2026.pdf p12 | ord_nr | [Not printed] | pending_review |
| COS/14/2400/GRZ / — | GROZ_Power_Tools_2026.pdf p13 | ord_nr | [Not printed] | pending_review |
| BLO/600/GRZ / — | GROZ_Power_Tools_2026.pdf p14 | ord_nr | [Not printed] | pending_review |
| HGN/2000/GRZ / — | GROZ_Power_Tools_2026.pdf p15 | ord_nr | [Not printed] | pending_review |
| ELD/10/450/GRZ / — | GROZ_Power_Tools_2026.pdf p16 | ord_nr | [Not printed] | pending_review |
| IMD/13/650/GRZ / — | GROZ_Power_Tools_2026.pdf p17 | ord_nr | [Not printed] | pending_review |
| IMD/13/710/GRZ / — | GROZ_Power_Tools_2026.pdf p17 | ord_nr | [Not printed] | pending_review |
| DMH/7/GRZ / — | GROZ_Power_Tools_2026.pdf p18 | ord_nr | [Not printed] | pending_review |
| DMH/11/GRZ / — | GROZ_Power_Tools_2026.pdf p20 | ord_nr | [Not printed] | pending_review |
| DMH/16/GRZ / — | GROZ_Power_Tools_2026.pdf p22 | ord_nr | [Not printed] | pending_review |
| DMH/27/GRZ / — | GROZ_Power_Tools_2026.pdf p24 | ord_nr | [Not printed] | pending_review |

## Coverage against the PDFs

| Catalogue | Pages | Printed ORDs | Extracted ORDs | Printed, not extracted | Extracted, not printed | CAT not a printed word | Index check |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tools_storage.pdf | 35 | 82 | 82 | 0 | 0 | 0 | — |
| GROZ_LIGHTING_GL-10_1.pdf | 48 | 66 | 66 | 0 | 0 | 0 | — |
| Estwing_Hammer_E-03_Interactive_1.pdf | 20 | 129 | 129 | 0 | 0 | 0 | — |
| Precision_Catalogue_CA_03.pdf | 88 | 660 | 660 | 0 | 0 | 0 | 634 indexed, 3 missing |
| Fluid_Handling_Catalogue_spread.pdf | 372 | 1962 | 1933 | 29 | 0 | 20 | 1942 indexed, 49 missing |
| FUEL.pdf | 32 | 93 | 83 | 10 | 0 | 0 | — |
| Hand_Tool_Catalogue_low_res_with_cover.pdf | 246 | 1852 | 1845 | 7 | 0 | 0 | 1781 indexed, 29 missing |
| GROZ_Industrial_Price_List_2026.pdf | 37 | 1 | 0 | 1 | 0 | 0 | — |
| GROZ_Power_Tools_2026.pdf | 26 | 4 | 0 | 4 | 0 | 0 | — |

**Gate findings: 123**

- Precision_Catalogue_CA_03.pdf: indexed ORD 01217 (index page ref 12) not in dataset (printed on physical pages none)
- Precision_Catalogue_CA_03.pdf: indexed ORD 35044 (index page ref 75) not in dataset (printed on physical pages none)
- Precision_Catalogue_CA_03.pdf: indexed ORD 35045 (index page ref 75) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf p78: printed ORD not extracted: 16949
- Fluid_Handling_Catalogue_spread.pdf p244: printed ORD not extracted: 22241
- Fluid_Handling_Catalogue_spread.pdf p279: printed ORD not extracted: 99999
- Fluid_Handling_Catalogue_spread.pdf p281: printed ORD not extracted: 99999
- Fluid_Handling_Catalogue_spread.pdf p282: printed ORD not extracted: 99999
- Fluid_Handling_Catalogue_spread.pdf p297: printed ORD not extracted: 15192, 15677
- Fluid_Handling_Catalogue_spread.pdf p313: printed ORD not extracted: 13604, 13614, 13904, 13914, 14614, 14624, 14914, 14924, 15634, 15934, 17644, 17654, 17944, 17954
- Fluid_Handling_Catalogue_spread.pdf p330: printed ORD not extracted: 13613, 13913, 15633, 15933
- Fluid_Handling_Catalogue_spread.pdf p370: printed ORD not extracted: 00501, 00504, 00515, 45395
- Fluid_Handling_Catalogue_spread.pdf p100: CAT NR not printed as a whole word: GP4/ST6-501/BSP
- Fluid_Handling_Catalogue_spread.pdf p183: CAT NR not printed as a whole word: M15/BS/R
- Fluid_Handling_Catalogue_spread.pdf p183: CAT NR not printed as a whole word: M15/BS/F
- Fluid_Handling_Catalogue_spread.pdf p183: CAT NR not printed as a whole word: M15/BS/RF
- Fluid_Handling_Catalogue_spread.pdf p183: CAT NR not printed as a whole word: M15B/BS/R
- Fluid_Handling_Catalogue_spread.pdf p183: CAT NR not printed as a whole word: M15B/BS/F
- Fluid_Handling_Catalogue_spread.pdf p183: CAT NR not printed as a whole word: M15B/BS/RF
- Fluid_Handling_Catalogue_spread.pdf p183: CAT NR not printed as a whole word: OC/15/BS/R
- Fluid_Handling_Catalogue_spread.pdf p183: CAT NR not printed as a whole word: OC/15/BS/F
- Fluid_Handling_Catalogue_spread.pdf p287: CAT NR not printed as a whole word: FCNA/3-4/N
- Fluid_Handling_Catalogue_spread.pdf p317: CAT NR not printed as a whole word: FS17642-S
- Fluid_Handling_Catalogue_spread.pdf p317: CAT NR not printed as a whole word: FS17652-S
- Fluid_Handling_Catalogue_spread.pdf p320: CAT NR not printed as a whole word: FRC176434-S
- Fluid_Handling_Catalogue_spread.pdf p320: CAT NR not printed as a whole word: FRC179434-S
- Fluid_Handling_Catalogue_spread.pdf p320: CAT NR not printed as a whole word: FRC176534-S
- Fluid_Handling_Catalogue_spread.pdf p320: CAT NR not printed as a whole word: FRC179534-S
- Fluid_Handling_Catalogue_spread.pdf p321: CAT NR not printed as a whole word: FRC176434-MS
- Fluid_Handling_Catalogue_spread.pdf p321: CAT NR not printed as a whole word: FRC179434-MS
- Fluid_Handling_Catalogue_spread.pdf p321: CAT NR not printed as a whole word: FRC176534-MS
- Fluid_Handling_Catalogue_spread.pdf p321: CAT NR not printed as a whole word: FRC179534-MS
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 43265 (index page ref 43) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 43266 (index page ref 43) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 43267 (index page ref 43) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 43900 (index page ref 76) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 43901 (index page ref 76) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 43902 (index page ref 76) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 43903 (index page ref 76) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 44441 (index page ref 214) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 44451 (index page ref 214) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 45355 (index page ref 146) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 45356 (index page ref 146) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 45819 (index page ref 212) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 47500 (index page ref 239) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 47501 (index page ref 239) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 47502 (index page ref 239) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 47510 (index page ref 239) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 47829 (index page ref 72) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61390 (index page ref 330) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61391 (index page ref 331) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61400 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61401 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61402 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61403 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61404 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61420 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61421 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61422 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61423 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61424 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61440 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61441 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61442 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61443 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61444 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61450 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61451 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61452 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61453 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61454 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61470 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61471 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61472 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61473 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61474 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61490 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61491 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61492 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61493 (index page ref 312) not in dataset (printed on physical pages none)
- Fluid_Handling_Catalogue_spread.pdf: indexed ORD 61494 (index page ref 312) not in dataset (printed on physical pages none)
- FUEL.pdf p11: printed ORD not extracted: 44081, 44082, 44085, 44087
- FUEL.pdf p12: printed ORD not extracted: 44339
- FUEL.pdf p13: printed ORD not extracted: 44339
- FUEL.pdf p14: printed ORD not extracted: 44092
- FUEL.pdf p28: printed ORD not extracted: 99999
- FUEL.pdf p31: printed ORD not extracted: 15192, 15677
- Hand_Tool_Catalogue_low_res_with_cover.pdf p86: printed ORD not extracted: 30473
- Hand_Tool_Catalogue_low_res_with_cover.pdf p127: printed ORD not extracted: 10886, 18144, 29030, 45359
- Hand_Tool_Catalogue_low_res_with_cover.pdf p132: printed ORD not extracted: 10000, 60900
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31754 (index page ref 204) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31755 (index page ref 204) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31818 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31819 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31820 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31821 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31822 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31823 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31824 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31868 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31869 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31870 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31871 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31872 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31873 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31874 (index page ref 200) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 31950 (index page ref 203) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 34553 (index page ref 9) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 34564 (index page ref 11) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 34566 (index page ref 11) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 34567 (index page ref 11) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 34568 (index page ref 11) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 34569 (index page ref 11) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 34570 (index page ref 11) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 34572 (index page ref 11) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 36618 (index page ref 36) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 36619 (index page ref 36) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 36636 (index page ref 38) not in dataset (printed on physical pages none)
- Hand_Tool_Catalogue_low_res_with_cover.pdf: indexed ORD 36637 (index page ref 38) not in dataset (printed on physical pages none)
- GROZ_Industrial_Price_List_2026.pdf p37: printed ORD not extracted: 22241
- GROZ_Power_Tools_2026.pdf p9: printed ORD not extracted: 11000
- GROZ_Power_Tools_2026.pdf p10: printed ORD not extracted: 11000
- GROZ_Power_Tools_2026.pdf p12: printed ORD not extracted: 11000, 13000
