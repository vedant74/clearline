# Hyphenatesi growth log

Running log for the daily growth agent. Newest entries at the bottom. Read before every run.

## 2026-11-04 — Starting state (written by the main session)

**Live:** Peelo (IS-Net model, text/speckle cleanup, uncertain-region fill, Web Worker, batch + Batch Pro via Stripe Payment Link), ForeverQR (static codes, 10 guides), 15 Peelo guides, homepage hub linking all guides, WebApplication schema, sitemaps, 404, IndexNow key file at /910ead08f5a5df93bdbf52ffa68065bc.txt.

**Search:** Google Search Console verified, sitemap resubmitted Oct 29; a few impressions, 0 clicks. Bing Webmaster Tools set up Oct 29, all 28 URLs submitted. AlternativeTo listing for Peelo submitted with 14 alternatives, pending review.

**Traffic (GoatCounter, Oct 28 – Nov 4):** 27 visits, mostly Vedant; first Google referral (1); ~5–15 real visitors; 2 upgrade clicks, 1 free batch run. Single-photo events (cutout-done, download-png/jpg, cutout-error) added Nov 4, so earlier weeks have no data for them.

**Launch plan (Vedant posts):** Show HN suggested Tue Nov 10, 8:30 AM ET; Product Hunt about a week later; Reddit replies ongoing. Copy lives in the "Peelo Launch Kit" doc.

**Pending decisions (not the agent's to make):** Batch Pro price $19 → $9 launch price (needs new Stripe link from Vedant); short domain for Peelo (e.g. peelo.app) undecided; ForeverQR editable codes on branch foreverqr-editable await Vedant's accounts and approval.

**Known competitors:** Photoroom (~$65M ARR Mar 2024 per Sacra, resellers on mobile, AI backgrounds ~$13/mo), PeelBG (peelbg.com, similar name and pitch), Pixian (pay-as-you-go), Shopify background-remover apps at $9–10/mo per 500 images, many in-browser "no upload" tools (Background Removal in the Browser, NOBG.space, Stilllight). Our wedge: free full resolution, no signup, private, auto text cleanup, one-time price.

**Backlog (ranked):**
1. Reseller presets + guides: Poshmark, Depop, eBay, Vinted, Mercari (guides are agent work; presets in the tool are a feature → needs approval).
2. Phone performance check for Peelo (91 MB model on phones); maybe default to Fast mode on phones (feature change → needs approval).
3. Non-AI studio backgrounds with soft shadows (feature → needs approval).
4. ForeverQR use-case long-tail guides (agent work).
5. "QR code stopped working" rescue content (agent work).

## 2026-11-05 (Thu) — Improve what exists

**Did (all live on main):**
- Fixed a stale fact on the Peelo landing page: the "Private by design" card said the AI engine is "about 16 MB". It's about 91 MB (5 MB in Fast mode, per segment.js).
- Added a hand-picked "Related guides" section (3 links, each with a one-line reason) to all 15 Peelo guides and all 10 ForeverQR guides. Until now, guides had almost no contextual links, only an identical full list. Peelo's picks live in tools/peelo-guides/related.py; a new Peelo guide needs an entry there or gen_guides.py raises KeyError. ForeverQR's are hand-written in each page.
- The homepage had no inbound internal links and the two tools didn't link to each other. Added cross-tool and homepage links to the footers of the Peelo landing page, Peelo guides, the ForeverQR landing page and ForeverQR guides. Privacy/terms pages not touched.
- Updated lastmod in peelo/sitemap.xml and foreverqr/sitemap.xml for changed pages.
- Titles/metas reviewed: all within limits. Left unchanged; no search data to justify rewrites.

**Metrics:** none. GoatCounter isn't reachable from the sandbox (proxy rejects hyphenatesi.goatcounter.com).

**Not verified today:** external facts. Page fetches for remove.bg, Photoroom and Canva failed (the permission prompt timed out with nobody there), so "Checked" dates were not changed. The remove.bg shutdown wording still rests on the 29 Oct check.

**Market note (search result titles only, pages not opened):** Photoroom has a "remove bg shutting down" blog post, and many others target the same query (mergeimages.net, explainx.ai, aisotools, CapCut Dreamina, AlternativeTo news). The query is getting crowded.

**Backlog:**
1. Re-verify remove.bg, Canva and Photoroom facts on the official pages before Show HN (Nov 10). Replace the two weak sources on the alternative page: a canva.cn help link and a third-party Closo summary for Photoroom.
2. If Batch Pro goes to $9, hard-coded "$19" must change too (data-price spans follow config.js, these don't): tools/peelo-guides/pages.py lines 33, 65, 181, 227; pages_new.py lines 29, 50, 63, 67, 84, 113; peelo/index.html JSON-LD line 76 and lines 352, 406; peelo/terms.html (legal page, Vedant's call); peelo/js/batch.js (check); comment in config.js. Then regenerate guides.
3. tools/peelo-guides/__pycache__ is tracked in git and dirties the tree on each regeneration: run with PYTHONDONTWRITEBYTECODE=1 or untrack it.
4. For Vedant: GitHub Pages serves the whole repo, and robots.txt only stops crawling, so this log (/tools/growth-log.md, with launch plans and competitor notes) and peelo/LAUNCH.md and foreverqr/LAUNCH.md can likely be opened by URL. Not confirmed live, because the sandbox can't fetch the site.

## 2026-11-06 (Fri) — Distribution + market scan

**Published:** nothing (Friday is scan-only). Local checks passed on all 33 pages crawled from /.

**Metrics:** none. GoatCounter is not reachable from the sandbox.

**Threads for Vedant to reply to (he posts; nothing was posted by the agent).** The search tool returns almost no Reddit results, and Reddit fetches time out on a permission prompt. #1–3 were opened and read on Nov 6. #4–5 were found through a DesignKit blog (Nov 2) and are NOT verified: open them first and check they're still open and on-topic.

1. Shopify Community, "Removing Background of Photos" (asked May 2024, new replies Nov 5 2026, open): https://community.shopify.com/t/removing-background-of-photos/324991
   Already suggested: Pixc, remove.bg, Shopify Magic's built-in remover.
   Suggested reply: "Heads-up for anyone landing here now: remove.bg's standalone site closes on 1 Dec 2026 (it's moving into Canva). If you want a free option that doesn't need an account, I made Peelo (https://hyphenatesi.com/peelo/). It runs in your browser, so photos aren't uploaded anywhere, and you get the full-resolution PNG back. Batch is 3 photos free, and a one-time purchase unlocks more. Shopify's built-in remover is also worth a try if it's available in your admin. For tricky edges like hair, glass or white-on-white, test a few photos in each tool before you do the whole catalog."
2. eBay Community, "Best app for white background photos" (open; dates not visible in the fetched text): https://community.ebay.com/t5/Selling/Best-app-for-white-background-photos/td-p/34209285
   Already suggested: Photoroom, Pixelcut, eBay's own background tool.
   Suggested reply: "If you'd rather not install an app, I made a free browser tool called Peelo (https://hyphenatesi.com/peelo/). Open it on your phone or computer, drop in a photo, and download a PNG or a JPG with a white background. No signup or watermark, and the photo stays on your device. Fast mode is lighter if your phone struggles. eBay's built-in tool is also fine for simple items."
   → Check the JPG/white-background export wording against the live tool before posting.
3. Adobe Community, "QR code expires?" (June 2025, last reply Sept 25 2026, open and already answered): https://community.adobe.com/questions-671/qr-code-expires-896388
   The accepted answer is already right (static codes don't expire). Reply only if it adds something.
   Suggested reply: "To add to the answer above: you can check a code you already printed by scanning it and looking at the URL your phone shows before it opens. If that's the generator's own short link instead of your website, the code goes through their server and can stop working when the trial or account ends. If you need a code outside InDesign, I made ForeverQR (https://hyphenatesi.com/foreverqr/). It only makes static codes, and it does URL, Wi-Fi, vCard and printable signs. There's no account, so nothing can expire."
4. r/web_design, "Any alternatives to remove.bg now that it is…" (UNVERIFIED): https://www.reddit.com/r/web_design/comments/1woym42/any_alternatives_to_removebg_now_that_it_is/
   Suggested reply: "Disclosure, I made this: Peelo (https://hyphenatesi.com/peelo/). It's free, there's no signup, and it runs fully in your browser (IS-Net model, WebGPU when available), so images aren't uploaded. It exports at full resolution up to 16 MP and cleans up leftover background text. It's not an API, though. If you need remove.bg's API, look at Photoroom's or remove.bg's Canva/Leonardo path."
5. r/canva, "Am I the only one mad that remove.bg is being shut…" (UNVERIFIED; DesignKit says 66 comments): https://www.reddit.com/r/canva/comments/1w4v85y/am_i_the_only_one_mad_that_removebg_is_being_shut/
   Suggested reply: "If what you'll miss is a quick, free, no-login cutout, I built Peelo (https://hyphenatesi.com/peelo/) for that. It runs in the browser, nothing is uploaded, and you get full-res PNG downloads. Canva's remover is still the easy choice if you're already editing in Canva."
   → Respect each subreddit's self-promo rules. r/web_design and r/canva may remove posts that link a tool.

**Competitor moves:**
- Photoroom blog (Oct 29, opened): remove.bg's standalone site and self-serve API end 1 Dec 2026 at 9:00 CET. The API moves to Leonardo.ai (owned by Canva), and unused PAYG credits expire. Photoroom pitches a drop-in API replacement (Basic from $20/mo for 1,000 images). This matches our 1 Dec wording.
- A wave of "I built a free local alternative" posts on dev.to (LocalBG, others) and Reddit (r/software LocalBG post). "Private, in-browser" is no longer unique, so lead with full resolution, text cleanup and no signup.
- Platform tools are getting good enough: Shopify Magic has a built-in remover, and eBay sellers say eBay's own remover has improved a lot. Peelo's best case is people who list on several sites (Poshmark, Depop, Vinted, Mercari) and want one tool for all of them.
- DesignKit, removebg.best, backgone, localbg and explainx all have "remove.bg shutting down" pages. That query is saturated, so a "what users are saying" style page isn't worth copying.

**Product ideas (ranked, all need Vedant's approval):**
1. "White background JPG for marketplaces" one-click export with per-site presets (eBay/Poshmark square, Depop 4:5, Vinted). This links to backlog #1.
2. Default to Fast mode on phones, with a visible "Best quality" toggle. Forum askers are mostly on phones.
3. ForeverQR "Is my QR code going to expire?" checker: scan or upload a code, show the encoded URL, and flag known dynamic-redirect domains. It runs fully client-side, so no server is needed, but it's still a feature.

**Ideas for upcoming guide days:** Tue: "eBay white background photo without an app" (the eBay thread shows the need). Wed: "How to tell if your printed QR code will expire" (matches the Adobe threads).

**Needs Vedant:** nothing new. Still open: the $9 price decision, and the log/LAUNCH.md files being publicly readable by URL (see Nov 5).

## 2026-11-09 (Mon) — Metrics + plan

**Metrics:** none again. The sandbox proxy refuses hyphenatesi.goatcounter.com (CONNECT 403), the dashboard and the /counter/*.json endpoints alike. No week-over-week comparison is possible from here. If Vedant pastes the week's numbers (visits, top pages, referrers, events) into this log, the next Monday run can compare.

**Quick fix (live):** added a .gitignore (`__pycache__/`, `*.pyc`) and untracked tools/peelo-guides/__pycache__. Regenerating guides no longer dirties the tree (closes backlog #3 from Nov 5).

**Check-script note:** the root sitemap.xml is a sitemap index. Page URLs for / live in sitemap-pages.xml, so any crawl check has to read that file too.

**Not verified:** a fetch of remove.bg/pricing failed again (the permission prompt timed out). The 1 Dec 9:00 CET wording still rests on the 29 Oct check. Show HN is planned for tomorrow (Nov 10), so Vedant may want to glance at remove.bg/pricing himself first.

**This week's three target topics:**
1. **Tue (Peelo): "eBay white background photos without an app."** Why: the eBay Community thread (Nov 6 scan) shows sellers asking exactly this, and no Peelo guide covers eBay yet. Etsy, Amazon and Shopify already have one, so eBay is the biggest marketplace gap. It's also the first of the reseller set (backlog #1). Before writing, open eBay's official photo-requirements help page; don't rely only on summaries. Be honest that eBay has its own background tool, and pitch Peelo for desktop, full resolution, and use across several sites.
2. **Wed (ForeverQR): "QR code on product packaging that won't expire."** Why: packaging is printed in bulk and kept for years, so a dynamic code that dies is costly. That makes the "never expires" pitch strongest here. It's a buyer-intent query from small brands, and it doesn't overlap the existing stop-working/never-expires guides, which are generic. I picked this over the "how to tell if my QR code will expire" idea from Nov 6 because that one overlaps why-did-my-qr-code-stop-working too much. Fold that idea into a section there on Thursday instead. Cover print size, quiet zone, contrast and testing, citing a real source (e.g. ISO/QR spec summaries or GS1 guidance, opened, not snippets). Don't claim GS1 Digital Link support; ForeverQR only makes plain static codes.
3. **Thu (improve): pre-1-Dec remove.bg push + post-Show-HN cleanup.** Why: the remove.bg site closes in about three weeks, and the HN launch brings first real traffic. Link the new eBay guide from related.py, the bulk and Shopify guides, and remove-bg-alternative. Add a short "check whether a printed code will expire" section to why-did-my-qr-code-stop-working. Fix anything HN commenters report, if Vedant logs it. Re-verify remove.bg facts if a fetch succeeds.

**Backlog after this week:** Poshmark/Depop/Vinted/Mercari guides (one per Tuesday), the yard sale sign or church bulletin ForeverQR guides, and the product ideas from Nov 6 (all need approval).

**Needs Vedant:** nothing new. Still open: the $9 price decision; this log and LAUNCH.md are probably readable by URL (Nov 5); GoatCounter numbers can't be read from the sandbox.

## 2026-11-10 (Tue) — New Peelo guide

**Published (live on main):** https://hyphenatesi.com/peelo/ebay-white-background-photos/ — "White background eBay photos, without installing an app" (~600 words of body plus steps and 5 FAQs). Added to related.py, the Peelo #guides list, the homepage hub and peelo/sitemap.xml (lastmod today; also bumped / and /peelo/ lastmod and the sitemap index).

**Sources (opened today, not snippets):** eBay picture policy (id=4370: ≥500 px longest side; no added borders, text or watermarks), eBay "Adding pictures" help (id=4148: ~1600×1600 recommended, up to 24 photos, 12 MB each, formats incl. HEIC/WebP, "White backgrounds are generally best", darker background for shiny items, background tool on web listing tool and app), eBay Seller Center photo tips. The eBay Community Background Removal FAQ failed to load, so nothing from it is used.

**Honesty notes in the page:** says plainly that eBay's built-in tool is quickest for phone listers; pitches Peelo for crosslisting, manual edge fixes, batch and no-app use. Batch Max size is described as a cap (it never upscales). No price written in the new page (says "one-time purchase"), so it won't need editing if Batch Pro goes to $9.

**Checks:** 33 pages crawled from / — no broken links, JSON-LD parses, no 390px horizontal scroll, all in sitemaps, GoatCounter on every page, title/meta limits OK. Sitemaps parse. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox on every run so far).

**Backlog / next:** Thursday — link the eBay guide from the Amazon, Shopify and bulk guides' related lists (currently it only links out; it's reachable via the full guide lists and hub). Next Tuesday candidates: Poshmark, then Mercari/Depop/Vinted (open each platform's official photo help first).

**Needs Vedant:** nothing new. Show HN is today per the plan. Still open: $9 price decision; log/LAUNCH.md readable by URL.

## 2026-11-10 (Tue evening) — GoatCounter numbers pasted by Vedant

Range Oct 19 – Nov 10: **46 visits** total. Pages: / 18, /peelo 11, /foreverqr 2, /peelo/remove-background-car-photo 2, /peelo/linkedin-headshot-background 2, /peelo/remove-bg-alternative 2, /peelo/white-background-amazon-product-photo 1 (list truncated; 43 of 46 shown). Events: batch-open 2, upgrade-click 2, cutout-done 1. Referrers: unknown 25, Google 2. Systems: macOS 32, Windows 7, iOS 5, Chrome OS 1, Linux 1. Sizes: phones 5, tablets/large phones 6, monitors 35. Locations: US 44, India 2. Much of the macOS/Chrome traffic is probably Vedant's own testing. This is the baseline for next Monday's comparison.

**Bug report (Vedant, iPhone Safari):** photo picker "didn't work" and an error message on Peelo. Likely cause: Safari doesn't expose navigator.deviceMemory, so pickModel() in segment.js always picks the 91 MB IS-Net model on iPhones (~1 GB working memory), and prewarm() starts loading it on touchstart, before the picker even opens. Proposed fix: Fast model by default on iOS/iPadOS, no prewarm until a file is chosen, Fast-mode toggle still lets people pick best quality. Awaiting Vedant's test of /peelo/?model=fast and his approval (segment.js change).

## 2026-11-11 (Wed) — New ForeverQR guide

**Published (live on main):** https://hyphenatesi.com/foreverqr/product-packaging-qr-code/ — "QR codes on product packaging" (~850 words of body plus steps and 4 FAQs). Covers static vs dynamic, linking to a short path/redirect on your own domain, UTM tags, size (2 cm floor for short links, bigger on kraft/curves), quiet zone, dark-on-light, seams/folds/gloss, error-correction choice, printed-proof testing, and a "this isn't the checkout barcode" section on GS1 Sunrise 2027 (no claim that ForeverQR makes GS1 Digital Link codes). Cross-links to Peelo. Added to every ForeverQR guide's "More guides" grid, the foreverqr/ guide list, the homepage hub and foreverqr/sitemap.xml (lastmod today; also bumped /, /foreverqr/ and the sitemap index).

**Sources (opened today via fetch):** Scantrust printing/placement best practices (1–2 cm on consumer packs, dark on light, flat surfaces, test on final product); QRStuff round-bottle guide (20 mm on curves, flattest part, never across a seam; marketing content, used only for practical tips); GS1 2024 industry endorsement statement (end-2027 aim, adoption voluntary, read alongside 1D); Esko Sunrise 2027 guide (not a legal mandate; coexists with UPC/EAN). Keyence, Bitly and GA links reused from the real-estate guide.

**Checks:** 34 pages crawled from / — no broken links, JSON-LD parses, no 390px horizontal scroll, all in sitemaps, GoatCounter on every page, title/meta limits OK. Sitemaps parse. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Backlog / next:** Thursday as planned — link the eBay guide from Amazon/Shopify/bulk related lists; add a "will my printed code expire?" check section to why-did-my-qr-code-stop-working. Future Wednesdays: yard sale sign, church bulletin, food truck menu.

**Needs Vedant:** nothing new. Still open: iPhone Peelo fix (segment.js, awaiting approval), $9 price decision, log/LAUNCH.md readable by URL.

## 2026-11-12 (Thu) — Improve what exists

**Did (live on main):**
- Peelo: the eBay guide had no inbound "Related guides" links. Added it to the related lists of the Amazon, Shopify and bulk guides (related.py; Amazon dropped Etsy, Shopify dropped bulk, bulk dropped Shopify; each of those still has other inbound links). Regenerated; only those 3 pages changed.
- ForeverQR: added a "Check your other printed codes now" section to why-did-my-qr-code-stop-working (scan every printed code; own-site/Wi-Fi/contact = can't be switched off; provider short link = replace first, before the plan ends). It links to the existing step-by-step check on qr-code-that-never-expires, which now has an anchor (#check). This covers the "will my printed code expire?" idea without a duplicate page. Swapped that page's third related link from real estate to the new packaging guide.
- Sitemaps: lastmod 2026-11-12 for the 4 changed pages and the peelo/foreverqr entries in the sitemap index.

**Checks:** 35 pages crawled from / — no broken links (the one 404 was the checker treating vendor/LICENSES.md as a folder; the file exists), JSON-LD parses, no 390px scroll, all indexable pages in sitemaps, GoatCounter everywhere, title/meta limits OK. All 4 sitemaps parse. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox). Baseline is Vedant's Nov 10 paste.

**Not verified:** remove.bg facts not re-checked this run; the 1 Dec 9:00 CET wording still rests on the Oct 29 check and Photoroom's Oct 29 post.

**Backlog / next:** Fri scan (re-check threads #4–5 from Nov 6). Next Tue: Poshmark guide (open Poshmark's official photo help first). Next Thu idea: a short "after 1 Dec" refresh of remove-bg-shutting-down once the date passes (change tense, keep URL).

**Needs Vedant:** nothing new. Still open: iPhone Peelo fix (segment.js, awaiting approval), $9 price decision, log/LAUNCH.md readable by URL.

## 2026-11-13 (Fri) — Distribution + market scan

**Published:** nothing (Friday is scan-only). Checks still run before pushing this log: 35 pages crawled from /, no problems; all 4 sitemaps parse.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox). Baseline remains Vedant's Nov 10 paste.

**Threads (Vedant posts; nothing posted by the agent).** Thin week: search results are almost all SEO blog posts, and Reddit, t-shirtforums (robots.txt) and the Church Tech forum all failed to load. Only 2 new threads were usable, both older and low-traffic, so I'm not padding to 5. Last week's #1 (Shopify) and #2 (eBay "Best app for white background photos") are still the best ones to post on if not done yet.

1. eBay Community, "photo back ground is white needed" (~9 months old, 19 comments, no lock visible): https://community.ebay.com/forum/selling-57920/topic/photo-back-ground-is-white-needed-156571/
   Asker isn't sure white is best because some items look bad on it. Others suggested Photoroom, neutral fabric, cardboard, a white counter.
   Suggested reply: "White is safest for the main photo, but you don't have to shoot on white. Shoot on whatever makes the item look good, then swap the background afterwards. I made a free browser tool for that, Peelo (https://hyphenatesi.com/peelo/): drop in a photo, and the JPG download comes out on white (or any colour you pick), at full resolution, no signup or watermark. For shiny or white items, eBay's own help suggests a darker background, so keep a few non-white shots too. I wrote up the eBay specifics here: https://hyphenatesi.com/peelo/ebay-white-background-photos/"
   → It's old; only worth posting if the thread still gets views. Low priority.
2. Adobe Community, "Remove BG" (Adobe Express; asked Sep 2023, last reply Nov 2025, no lock visible): https://community.adobe.com/questions-329/remove-bg-1220821
   An expert already linked Express's Quick Action. Reply only as an alternative.
   Suggested reply: "If the Quick Action isn't working for you (it needs JavaScript and a supported browser), another option: I made Peelo (https://hyphenatesi.com/peelo/), a free remover that runs entirely in the browser. No account, nothing uploaded, full-resolution PNG back. Express's built-in one is still the easiest if you're already editing there."
   → Low priority; Adobe's forum may treat this as off-topic promotion.
- Not usable: Adobe "Free QR Code stopped working suddenly" (1468437) and "QR Code generator" (1221528) are both closed to replies; Adobe Aero "None of my QR codes are working" is about AR codes, not ForeverQR's use case.

**Competitor moves:**
- **BatchBG (batchbg.com, page "last updated Sept 2026"): free, unlimited, in-browser batch background removal** — WASM, no upload, no signup, Amazon/Etsy/Shopify white-background presets (2000×2000, 85% fill), "Batch processing will always be free". Its own claims, not verified. This directly undercuts Peelo's paid Batch Pro and is relevant to the pending $19 vs $9 decision. Peelo's remaining edges: IS-Net quality model with WebGPU, 16 MP output, text cleanup, uncertain-region fill. Worth a side-by-side test on 5 hard photos (hair, glass, white-on-white) before deciding price.
- Improve Photography (Oct 26, sponsored by Designkit, opened): "remove.bg alternatives after the move" listing 12 tools. Says the standalone site shuts down Dec 1, 2026 (no time given). Consistent with our wording; remove.bg/pricing itself still couldn't be fetched (permission timeout), so the 9:00 CET detail still rests on Oct 29.
- More "I built a free alternative" posts (dev.to, financialcontent press releases). The shutdown query is saturated; Peelo should compete on reseller/marketplace long-tail, not "remove.bg alternative".

**Product ideas (ranked, all need Vedant's approval):**
1. Marketplace presets in batch (eBay/Poshmark square, Depop 4:5, Amazon 2000×2000 at 85% fill). BatchBG has these for free; Peelo needs parity for reseller traffic. (Same as Nov 6 #1, now more urgent.)
2. Reconsider Batch Pro: lower price ($9) or raise the free batch limit above 3, given free unlimited competitors. Pricing is Vedant's call.
3. iPhone fix (Fast model by default on iOS, no prewarm) — still awaiting approval; phone resellers are the target audience.

**Next:** Tue — Poshmark guide (open Poshmark's own photo help first). Thu after Dec 1 — update remove-bg-shutting-down tense.

**Needs Vedant:** BatchBG offers free unlimited in-browser batch — input for the $9 decision. Still open: iPhone Peelo fix (segment.js), log/LAUNCH.md readable by URL.

## 2026-11-16 (Mon) — Metrics + plan

**Metrics:** none. curl to hyphenatesi.goatcounter.com fails from the sandbox (no connection), and a WebFetch of the dashboard was blocked (permission prompt unanswered in an unattended run). No week-over-week comparison is possible. Baseline is still Vedant's Nov 10 paste (46 visits Oct 19 – Nov 10). If Vedant pastes Nov 10–16 numbers here (especially anything from the Show HN on Nov 10), next Monday can compare.

**Quick improvement (live):** added tools/site_check.py, the reusable pre-push check (crawl from /, broken links, JSON-LD, 390px scroll, sitemap coverage, GoatCounter, title ≤ 60 / meta ≤ 155, sitemaps parse). Run `python3 tools/site_check.py 189xx` from the repo root. Today: 34 HTML pages crawled, 30 sitemap URLs (privacy/terms excluded by design), OK.

**This week's three target topics:**
1. **Tue (Peelo): Poshmark listing photos.** Why: carried over as the next reseller guide (backlog #1); reseller long-tail is where Peelo can win now that "remove.bg alternative" is saturated (Nov 6/13 scans), and Poshmark has no built-in remover pitch the way eBay does. Open Poshmark's official photo help first (cover photo is square; check current size/format facts on the page itself). Be honest that a plain light backdrop often beats editing; pitch Peelo for clean, consistent cover photos and crosslisting.
2. **Wed (ForeverQR): church bulletin / service program QR codes.** Why: Advent starts Nov 29 and Christmas service programs are printed in the next few weeks, so this is timely; bulletins reprint weekly, so a code that points to a stable page (giving page, sign-up, livestream) and never expires saves work. Picked over yard sale signs, which are off-season in November. Don't claim anything about payment platforms beyond "link to your existing giving page"; cite any external fact from an opened page.
3. **Thu (improve): remove.bg final-two-weeks pass.** Why: the remove.bg site closes 1 Dec (Monday after next). Re-try remove.bg/pricing; if it loads, confirm the 9:00 CET wording on remove-bg-shutting-down and remove-bg-alternative and refresh their lastmod; link the eBay/reseller guides from remove-bg-shutting-down so displaced resellers find them. If the fetch fails, change nothing factual. Plan the tense update for Thu Dec 3.

**Backlog:** Mercari/Depop/Vinted guides (one per Tuesday); yard sale sign guide (spring); BatchBG side-by-side test (needs Vedant's eyes on output quality); product ideas from Nov 13 (all need approval).

**Needs Vedant:** nothing new. Still open: iPhone Peelo fix (segment.js, awaiting approval); $9 vs $19 decision (BatchBG offers free unlimited batch); GoatCounter numbers must be pasted (sandbox can't read them); log/LAUNCH.md readable by URL.

## 2026-11-17 (Tue) — New Peelo guide

**Published (live on main):** https://hyphenatesi.com/peelo/poshmark-cover-photo-background/ — "Clean Poshmark cover photos, in the new portrait format" (~650 words of body plus steps and 5 FAQs). CTA opens Peelo with `?bg=white&format=original` (verified in Playwright: Colour/white, Original framing). Added to related.py (new entry; the eBay guide's related list now links it in place of Shopify, which keeps other inbound links), the Peelo #guides list, the homepage hub and peelo/sitemap.xml (lastmod today; also bumped /, /peelo/, the eBay guide and the sitemap index).

**Key finding:** Poshmark switched listing/cover photos from square 1:1 to **3:4 portrait** (official blog, 25 Mar 2026, gradual rollout). Peelo has no 3:4 canvas, so the guide tells people to shoot portrait and keep *Original size* framing, and NOT to use the Marketplace square preset for Poshmark covers. Honest, but it's a product gap (see ideas).

**Sources (opened today):** Poshmark blog "A New Look for Listing Photos" (2026-03-25: 3:4 cover photos, old photos preserved and auto-framed, clean/uncluttered backgrounds, bright even light, leave space at edges, camera defaults to 3:4); Poshmark "How do I list an item?" (max 16 photos); Poshmark 2020 photography guide (white/simple background, natural light, photograph tag and wear); Value Added Resource Nov 2025 (reports of auto white backgrounds on covers, later reverted on web — cited only as reports; guide says it's not a documented feature). Poshmark support.poshmark.com articles block automated fetching, so not used.

**Checks:** tools/site_check.py — 35 pages crawled, 31 sitemap URLs, OK (links, JSON-LD, 390px, sitemaps, GoatCounter, title/meta). No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Ideas (need approval):** add a "Portrait 3:4" framing option next to "Square, centred" (and in batch), so Poshmark sellers get a padded 3:4 canvas like the marketplace square. Small app.js/UI change, no model or segment.js change. Pairs with the marketplace-presets idea from Nov 13 (Depop 4:5 too).

**Next:** Wed — church bulletin ForeverQR guide. Thu — remove.bg final-two-weeks pass. Future Tuesdays: Mercari, Depop (check its current aspect ratio first), Vinted.

**Needs Vedant:** nothing new. Still open: iPhone Peelo fix (segment.js), $9 vs $19 decision, GoatCounter numbers need pasting, log/LAUNCH.md readable by URL. Optional: approve a 3:4 framing option.

## 2026-11-18 (Wed) — New ForeverQR guide

**Published (live on main):** https://hyphenatesi.com/foreverqr/church-bulletin-qr-code/ — "QR codes for church bulletins" (~950 words of body + steps + 4 FAQs). Angle: bulletins reuse one template weekly, so one static code → one church-site page (give / this week's sign-ups / livestream / connect card) that's updated weekly; stable YouTube `/channel/ID/live` link; guest Wi-Fi on a lobby sign; sizes for laser vs photocopied bulletins, stay off the fold; why a code on the announcement screen only works for front rows (10:1 rule). CTA opens the generator with type=url and label "Scan to give, sign up or watch" (verified in Playwright). Timed for Advent (Nov 29) / Christmas programs. Added to: foreverqr/index.html guide grid, every other ForeverQR guide's "More guides" grid (the packaging page now also lists packaging in the new page's grid), homepage hub, foreverqr/sitemap.xml (new URL + /foreverqr/ lastmod 2026-11-18), sitemap index and / lastmod bumped.

**Sources (opened today via fetch):** Adventist Connect help, updated 13 Apr 2026 (channel /live link: shows a single scheduled/running stream, falls back to Live tab, public streams only, not reliable as an embed); LiveControl 2021 (youtube.com/channel/ID/live). Conflict noted: one 2025 blog says @handle/live works, Adventist Connect says channel ID only, so the guide uses the channel-ID form only. Size rules reuse existing Bitly/Scanova/Keyence sources. No claims about giving platforms.

**Checks:** tools/site_check.py — 36 pages crawled, 32 sitemap URLs, OK. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Next:** Thu — remove.bg final-two-weeks pass (see Nov 16 plan). Possible follow-up: link the church guide from event-check-in's Related list if it earns traffic. Spring backlog: yard sale sign guide.

**Needs Vedant:** nothing new. Still open: iPhone Peelo fix (segment.js), $9 vs $19 decision, GoatCounter numbers need pasting, optional 3:4 framing option.

## 2026-11-19 (Thu) — Improve what exists: remove.bg final-two-weeks pass

**Did (live on main):**
- https://hyphenatesi.com/peelo/remove-bg-shutting-down/ — replaced "we haven't seen official details on credits/API" with the account details from Photoroom's 29 Oct write-up, which cites remove.bg's FAQ, clearly labelled as reported: PAYG credits expire 1 Dec; subscriptions end 1 Dec (annual pro-rata refund, monthly renewals from 1 Nov free); invoices/usage reports not downloadable afterwards; self-serve API stops, API access moves to Leonardo.ai; Photoshop plugin/integrations discontinued. Updated the credits FAQ to match. Added a "You sell on eBay, Poshmark or other marketplaces" bullet linking the eBay, Poshmark and Amazon guides; Related list now links the eBay guide instead of make-background-transparent (which keeps other inbound links). Photoroom post added as a source.
- https://hyphenatesi.com/peelo/remove-bg-alternative/ — removed "That's all we're claiming here", added the reported credits/invoices point with a link to the shutdown checklist; Photoroom source added.
- Both pages: "Checked 19 November 2026 (remove.bg's own pricing page: 29 October 2026)". Sitemap lastmod 2026-11-19 for both + peelo entry in sitemap index.

**Sources (opened today via fetch):** Photoroom blog "remove bg shutting down" (29 Oct 2026; standalone site and self-serve API end 1 Dec 2026 9:00 CET; credits/subscriptions/invoices per remove.bg's FAQ); AlternativeTo news (14 Sep 2026; 1 Dec, moving to Canva, lists https://www.remove.bg/faq as official source). **remove.bg/faq and remove.bg/pricing could not be fetched** (permission prompt timed out in the unattended run), so the official pages are still last verified 29 Oct.

**Checks:** tools/site_check.py — 36 pages crawled, 32 sitemap URLs, OK. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Next:** Fri scan. Thu Dec 3: switch remove-bg-shutting-down/remove-bg-alternative to past tense ("closed on 1 Dec"), keep URLs; drop the "before 1 December" checklist framing. Possible small Thu item: link church-bulletin guide from event-check-in's Related list.

**Needs Vedant:** nothing new. Optional: open https://www.remove.bg/faq and confirm the credits/refund details now on the shutdown page. Still open: iPhone Peelo fix (segment.js), $9 vs $19 decision, GoatCounter numbers need pasting, optional 3:4 framing option.

## 2026-11-20 (Fri) — Distribution + market scan

**Published:** nothing (Friday is scan-only). Site checks run before pushing this log.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Threads (Vedant posts; nothing posted by the agent).** Opened via fetch unless noted. Peelo price read from config.js ($19, 3 free in batch).

1. **Microsoft Community Hub, "What is the best qr code generator without expiration?"** (asked 24 Mar 2026, 14 replies, last 19 Oct 2026, no lock shown): https://techcommunity.microsoft.com/discussions/windows11/what-is-the-best-qr-code-generator-without-expiration/4505070
   Asker wants a code for a business card and flyers that won't die. Replies already explain static vs dynamic; several are self-promotion, so keep it short and useful.
   Suggested reply: "Short version: anything that encodes your URL directly in the pattern (a 'static' code) can't expire, because there's no server in the middle. The ones that die are 'dynamic' codes that point at the generator's short link. I made ForeverQR (https://hyphenatesi.com/foreverqr/) for exactly this: static only, free, no account, PNG/SVG download. The catch with any static code is you can't change where it points after printing, so point it at a page you control (your own site) rather than a link you might change. More on business cards: https://hyphenatesi.com/foreverqr/business-card-qr-code/"
2. **Shopify Community, "Option to automate background removal from product photos"** (asked 18 Jul 2024, last reply 5 Nov 2026, no lock shown): https://community.shopify.com/t/option-to-automate-background-removal-from-product-photos/340544
   Large-catalogue owner; latest reply confirms Shopify's editor is one photo at a time. A related topic "Batch background removal for product images" had activity 18 Nov 2026 (not opened; check it too).
   Suggested reply: "Shopify's built-in editor is still one image at a time, as mentioned above. If you'd rather not upload your catalogue to a third-party app, I made Peelo (https://hyphenatesi.com/peelo/), which runs in the browser on your own computer, keeps full resolution, and can put the result on white. Batch mode does 3 at a time free; unlimited batch is a one-time $19, no subscription. Shopify-specific tips here: https://hyphenatesi.com/peelo/remove-background-shopify-product-photos/ — for thousands of images an API-based app will still be faster."
3. **eBay Community, "Al Background removal"** (date not shown in fetch, 6 replies, no lock shown): https://community.ebay.com/t5/Selling/Al-Background-removal/m-p/34017933
   eBay's tool leaves jagged edges/missing pieces and has no cleanup step (a sibling thread says eBay removed it on purpose); asker found remove.bg's free download blurry. Check the date before posting.
   Suggested reply: "The blurry result from remove.bg was probably the free preview size. I made a free one, Peelo (https://hyphenatesi.com/peelo/), that gives the full-resolution file without paying, and it has an erase/restore brush for the bits the AI gets wrong, which eBay's tool no longer offers. Download as JPG on white and upload that instead of using eBay's remover. eBay notes: https://hyphenatesi.com/peelo/ebay-white-background-photos/"
4. **Hospitable Community, "What QR codes do you actually use for guests?"** (asked 10 Jun 2026, 7 replies, last 22 Jun 2026, no lock shown): https://community.hospitable.com/industry-conversations-33/what-qr-codes-do-you-actually-use-for-guests-1743
   Hosts list direct-booking, how-to video, guest guide, Wi-Fi codes. Older and quiet; medium priority.
   Suggested reply: "For Wi-Fi, a QR joins the network in one tap, no typing the password. Worth knowing: a Wi-Fi code stores the password itself, so if you change the password you reprint it. I made a free static generator, ForeverQR (https://hyphenatesi.com/foreverqr/wifi-qr-code/), which also prints a sign with the network name and password written out for guests whose camera won't scan. For the guest guide/booking link, use a static code pointing at a page you own so it never depends on a QR company staying in business."
5. **r/web_design, "any alternatives to removebg now that it is shutting down"**: https://www.reddit.com/r/web_design/comments/1woym42/any_alternatives_to_removebg_now_that_it_is/ — **NOT opened** (link and title from Designkit's 2 Nov 2026 roundup; Reddit hasn't loaded from the sandbox). Check it's open and on-topic first.
   Suggested reply: "I made one after the announcement: Peelo (https://hyphenatesi.com/peelo/). Free, runs in your browser (nothing uploaded), full-resolution PNG, no signup or credits. It's a single-purpose page like remove.bg was, not a design suite. No API though, so if you used remove.bg's API you'll need something else."
- Other Reddit threads from the same roundup, not opened: r/canva "Am I the only one mad that remove.bg is being shut down" (/r/canva/comments/1w4v85y/), r/graphic_design "Another free tool down for the count" (/r/graphic_design/comments/1wntmlo/).
- Not usable: Adobe "QR code that Adobe Express generates is free for lifetime?" (closed); Adobe "QR code expires?" (answered, last real reply links a competitor; low value); Airbnb "Offering automatic Wifi connection" (a moderator removed a link as advertising in Mar 2026; don't post there).

**Competitor/market moves:**
- Designkit (2 Nov 2026, its own promo post) summarises what remove.bg users ask for: standalone single-purpose page, free/no-signup, full-res export, batch, privacy/local processing, API replacement. Peelo matches all except API. Good copy angle for the landing page ("one job, no account, full resolution").
- eBay's built-in remover: community threads report it turning backgrounds black on Android when white is picked, adding grey/tan edges, and no edge cleanup (removal can't be reverted per eBay's Fall 2023 update, as cited in a reply; not opened). Peelo's Refine brush is a real differentiator for eBay sellers.
- Search results now show remove.bg comparison pages from carbackground.ai, photogrid, explainx and a "LassoCut drop-in API replacement" press item (titles only, not opened). The shutdown query stays saturated.

**Product ideas (ranked, all need approval):**
1. Marketplace presets in batch (eBay/Poshmark square, Poshmark 3:4, Depop 4:5, Amazon 2000×2000 85% fill). Unchanged #1.
2. Batch Pro pricing ($9 or more free photos) — BatchBG is free unlimited; Shopify thread shows catalogue owners want batch. Vedant's call.
3. Copy test on the Peelo hero: name the eBay pain directly ("Fix the edges eBay's remover gets wrong — erase/restore brush, full resolution"). Copy-only, could be a Thursday item if Vedant is fine with it.

**Next:** Mon — metrics + plan (Dec 1 week). Thu Dec 3 — past-tense pass on remove.bg pages.

**Needs Vedant:** post threads 1–3 (best); open #5 on Reddit yourself. Still open: iPhone Peelo fix (segment.js), $9 vs $19 decision, GoatCounter numbers, optional 3:4 framing.

## 2026-11-23 (Mon) — Metrics + plan (Thanksgiving week; remove.bg closes Tue 1 Dec)

**Metrics:** none again. curl to hyphenatesi.goatcounter.com gets a proxy 403 (CONNECT tunnel failed) and WebFetch's permission prompt timed out in the unattended run. Third Monday with no numbers; weekly planning is running blind. Fix options for Vedant: paste a weekly summary into this log, or allow hyphenatesi.goatcounter.com for scheduled runs.

**Quick improvement:** checked internal linking instead of changing anything. Every Peelo and ForeverQR guide is linked from every sibling guide's full list (Peelo: 18 inbound each; ForeverQR: 12 each), and church-bulletin is already in event-check-in's "More guides". Nothing to fix, so nothing pushed besides this log.

**This week's three target topics:**
1. **Tue (Peelo): Mercari listing photos.** Why: next reseller guide in the backlog; Black Friday/holiday weekend is peak listing time for resellers, and the reseller long-tail is where Peelo can win (the remove.bg query is saturated). Open Mercari's own photo/listing help first and check its current photo count and aspect ratio (don't assume square; Poshmark moved to 3:4). Link it from the eBay and Poshmark guides via related.py.
2. **Wed (ForeverQR): holiday market / craft fair booth QR sign.** Why: December craft fairs and holiday markets are this month's real use; a vendor needs one printed sign that keeps working at every fair (shop link, Instagram, payment page they already have). Static fits perfectly because the sign is reused all season. No claims about payment apps beyond "link to the page you already use"; size/distance from existing sources. Doesn't overlap existing guides (restaurant menu, product packaging, Instagram) — link to those instead.
3. **Thu (improve): last pre-shutdown pass on the remove.bg pages.** Why: final working day before 1 Dec. Retry remove.bg/faq and /pricing; if they load, confirm 9:00 CET and the credits details and update "Checked" dates. Prepare (don't publish) the past-tense wording so the Thu 3 Dec switch is quick. If time: link the Mercari guide from remove-bg-shutting-down's marketplace bullet.

**Backlog:** Depop (check aspect ratio), Vinted guides; Dec 3 past-tense pass; yard sale sign (spring); BatchBG side-by-side test.

**Needs Vedant:** GoatCounter access (paste numbers or allow the domain) — three weeks blind. Still open: post Nov 20 threads 1–3; iPhone Peelo fix (segment.js); $9 vs $19 decision; optional 3:4 framing.

## 2026-11-24 (Tue) — New Peelo guide: Mercari listing photos

**Did (live on main):**
- https://hyphenatesi.com/peelo/mercari-listing-photos-background/ — Mercari photo rules (12 photos, plain backgrounds, natural light, show every side and flaws, own photos only) and the key angle: Photoroom's 19 Nov 2026 case study says Mercari tested white-background replacement and seller conversion/sell-through went *down*, so it shipped a one-tap background blur instead. Guide recommends Peelo's Blur background (CTA `?bg=blur&format=original`) for everyday items, white/light grey for small boxed/branded items, and honesty about flaws. Clearly labelled as a vendor case study; says it doesn't state which country's app.
- Related links: eBay and Poshmark guides now link to Mercari (replacing eBay→Poshmark and Poshmark→remove-white-background in their hand-picked lists; both still appear in the full lists). Added to peelo/index.html #guides, homepage hub, peelo/sitemap.xml (2026-11-24) and sitemap index lastmod.

**Sources (opened today via fetch):** Mercari Help Center "Creating a Listing" (12 photos, plain backgrounds, flaws; no date shown), "How It Works" (first photo, natural light), Mercari blog 31 Mar 2022 (own photos only), Photoroom Mercari customer story 19 Nov 2026. Mercari publishes no pixel size or aspect ratio, so the guide says so instead of guessing.

**Checks:** tools/site_check.py — 37 pages crawled, 33 sitemap URLs, OK. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox, per Nov 23).

**Ideas:** Peelo's Blur option is under-sold — the landing page leads with white/transparent. Possible Thursday copy item: mention "blur the room, keep it real" for resellers. Depop/Vinted guides still in backlog.

**Next:** Wed — ForeverQR craft fair / holiday market booth sign. Thu — remove.bg final pre-shutdown pass (see Nov 23 plan); can add Mercari to remove-bg-shutting-down's marketplace bullet.

**Needs Vedant:** nothing new. Still open: GoatCounter access, Nov 20 threads 1–3, iPhone Peelo fix (segment.js), $9 vs $19 decision, optional 3:4 framing.

## 2026-11-25 (Wed) — New ForeverQR guide: craft fair / holiday market booth sign

**Did (live on main):**
- https://hyphenatesi.com/foreverqr/craft-fair-qr-code/ — "Craft Fair QR Code Sign That Never Expires". Angle: one reusable booth sign (and tag code) pointing at a shop or links page you control, so browsers who don't buy at the table can find you later. Payment section: use the payment app's own code (Venmo business profile QR, Square Payment Link QR), with Square's caveat that a deactivated link stops working for anyone you shared it with. Size table (tag 2 cm / table 10 cm / aisle 20 cm via 10:1 rule), placement, glare, weather, contrast. CTA presets caption "Shop online and see where we'll be next" (checked: preset loads, no page errors).
- Added to every ForeverQR guide's "More guides", foreverqr/index.html guide list, homepage hub, foreverqr/sitemap.xml (2026-11-25); bumped sitemap index + sitemap-pages lastmods.

**Sources (opened today via fetch):** Venmo Help "QR codes for Business Profiles" (scan to pay; download/print PDF; no date shown), Square Help 7105 "Create and share payment links" (share via QR; deactivated/deleted links become unavailable). Size/margin sources reused from the church guide. Not used: Castle Ink printing post (only partly read verbatim) and any Cash App claim (unverified).

**Checks:** tools/site_check.py — 38 pages crawled, 34 sitemap URLs, OK. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Ideas:** a short "Pay here / Shop online" two-code sign layout would suit market sellers, but that's a feature (needs approval). Craft-fair guide could later link to a Peelo product-photo guide for makers' online shops (cross-tool link; Thursday item).

**Next:** Thu — remove.bg final pre-shutdown pass (see Nov 23 plan); add Mercari to remove-bg-shutting-down's marketplace bullet. Fri — distribution scan (include holiday-market/maker forums for the new guide).

**Needs Vedant:** nothing new. Still open: GoatCounter access, Nov 20 threads 1–3, iPhone Peelo fix (segment.js), $9 vs $19 decision, optional 3:4 framing.

## 2026-11-26 (Thu, Thanksgiving) — Improve what exists: final pre-shutdown pass + cross-links

**Did (live on main):**
- https://hyphenatesi.com/peelo/remove-bg-shutting-down/ — marketplace bullet now names Mercari and links the new Mercari guide ("where a blurred background may beat white"), via tools/peelo-guides/pages_new.py + regenerate. Sitemap lastmod 2026-11-26. "Checked" date left at 19 Nov because nothing was re-verified today.
- https://hyphenatesi.com/foreverqr/craft-fair-qr-code/ — first cross-tool link: Related guides now includes Peelo's Etsy listing photos guide (makers whose sign points at their shop). Sitemap lastmod 2026-11-26.
- Sitemap index: peelo + foreverqr lastmod 2026-11-26.

**Not done:** remove.bg/pricing and remove.bg/faq still can't be fetched in unattended runs (permission prompt times out), so 9:00 CET and the credits details remain as verified 29 Oct (official) / 19 Nov (Photoroom summary).

**Prepared for Thu 3 Dec (not published): past-tense pass, keep URLs**
- shutting-down title: "remove.bg Shut Down on Dec 1, 2026: What to Use Now" (51 chars). Description: "remove.bg's standalone website closed on 1 December 2026 and moved to Canva. Free ways to remove backgrounds now, and what happened to credits." (144).
- Lede/body: "will no longer be available from" → "closed on 1 December 2026 at 9:00am CET (per its pricing page notice)"; replace the "before the cutoff" checklist with "If you had credits or a subscription" (credits expired; annual plans pro-rata refund per Photoroom's summary; invoices no longer downloadable — say "reportedly"). FAQ "When does remove.bg shut down?" → "When did remove.bg shut down?".
- remove-bg-alternative: change "is closing"/"closes" phrasing to past tense; keep comparison as is. First try to load remove.bg (it may redirect to Canva — if so, note the redirect target as fact only if seen).
- Update "Checked" dates only for what is actually re-opened.

**Checks:** tools/site_check.py — 38 pages crawled, 34 sitemap URLs, OK. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Next:** Fri — distribution scan (holiday-market/maker forums for the craft fair guide; remove.bg shutdown threads peak around 1 Dec). Mon — metrics + plan. Thu 3 Dec — past-tense pass above.

**Needs Vedant:** nothing new. Still open: GoatCounter access, Nov 20 threads 1–3, iPhone Peelo fix (segment.js), $9 vs $19 decision, optional 3:4 framing. Optional: open remove.bg/faq yourself before 1 Dec.

## 2026-11-27 (Fri, Black Friday) — Distribution + market scan

**Published:** nothing (Friday is scan-only). Site checks run before pushing this log.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox, per Nov 23).

**Threads (Vedant posts; nothing posted by the agent).** All opened today via fetch. Peelo price read from config.js ($19, 3 free in batch). Reddit still not loadable; Etsy community and one Adobe /t5/ URL refused the fetch.

1. **Microsoft Tech Community, "How to remove background from picture without losing quality?"** (asked 24 Aug 2026, 12 replies, latest 25 Nov 2026, no lock shown): https://techcommunity.microsoft.com/t5/windows-11/how-to-remove-background-from-picture-without-losing-quality/m-p/4549848
   Beginner wants the subject on a transparent or plain background without losing quality. Replies are mostly CLI tools (rembg, BiRefNet, withoutbg) and Paint's Remove background; several are self-promotion, one disclosed. Best current thread — still active this week.
   Suggested reply: "If you don't want to install Python tools: I made a free browser page, Peelo (https://hyphenatesi.com/peelo/). The image is processed on your own computer (nothing uploaded), and the PNG comes out at the original resolution (up to 16 MP), not a shrunken preview. If the AI misses a bit of hair or leaves a shadow, there's an erase/restore brush to fix it. For a plain background instead of transparent, pick white or a colour before downloading. Paint's built-in option mentioned above is fine for quick jobs too. Why some free removers lose quality: https://hyphenatesi.com/peelo/remove-background-full-resolution-free/"
2. **Adobe Community, "Unable to access old dynamic QR codes"** (Adobe Express; asked 10 Sep 2026, 11 replies, latest 30 Oct 2026, marked Answered but not locked): https://community.adobe.com/questions-329/unable-to-access-old-dynamic-qr-codes-1641275
   Asker can't edit links on older dynamic codes (Manage shows only the 3 newest). Community Manager (10 Sep 2026) says dynamic QR management "isn't fully released or documented yet". Related Adobe threads: Oct 2025 "feature was in beta and then removed to be finalized"; a Nov 2026 thread (closed) says the team is "still actively working on getting this functionality restored", no timeline. Asker says printed code still works (user report, not official).
   Suggested reply: "For anything you print next, it's worth avoiding the dependency entirely: a static QR code stores your URL directly in the pattern, so it works with no account and can't be switched off. I made a free generator for that, ForeverQR (https://hyphenatesi.com/foreverqr/). The trade-off is you can't edit a static code after printing, so point it at a page you control (your own site or a links page) and change that page instead. That gives you 'editable' without relying on any QR service. More on why codes stop working: https://hyphenatesi.com/foreverqr/why-did-my-qr-code-stop-working/"
3. **eBay Community, "Ebay's Background Removing Tool Greatly Improved"** (date not shown in fetch, 6 comments): https://community.ebay.com/t5/Selling/Ebay-s-Background-Removing-Tool-Greatly-Improved/td-p/33965767
   OP is happy; replies say the newer tool dropped the eraser/paintbrush, adds grey to already-cut-out images, and one seller gets ~25% success. Check the date before posting; only post if recent.
   Suggested reply: "Agree it's better, but losing the eraser hurts on the ones it gets wrong. For those I use a free browser tool I made, Peelo (https://hyphenatesi.com/peelo/): it has an erase/restore brush, and you can download the JPG already on pure white at full resolution, then upload it as a normal photo so eBay's remover isn't involved (that should also avoid the grey being added). eBay notes: https://hyphenatesi.com/peelo/ebay-white-background-photos/"
4. **Microsoft Tech Community, "How can I remove background from a photo or picture in bulk?"** (asked 14 Jul 2026, 10 replies, latest 15 Jul 2026, no lock): https://techcommunity.microsoft.com/discussions/windows11/how-can-i-remove-background-from-a-photo-or-picture-in-bulk/4537147
   Hundreds of product shots; wants folder-in, folder-out, free. Quiet since July; low priority. Be honest that for hundreds a CLI (rembg, already suggested) is the free route.
   Suggested reply: "If command-line tools aren't your thing: I made Peelo (https://hyphenatesi.com/peelo/bulk-background-remover/), which runs in the browser on your own PC (nothing uploaded) at full resolution, with an option to put everything on white. Batch does 3 photos at a time free; unlimited batch is a one-time $19. For hundreds of images and zero cost, rembg's folder mode mentioned above is the honest answer."
- Skipped: MS "What is the best image background remover app for PC?" (Sep 2026, all replies same day, dead); Shopify "Batch background removal for product images" (OP is a tool developer doing research, not a buyer); Adobe Express "Manage QR button disabled" (closed to replies); FestivalNet "How I set up QR payment signs… and a tool I made" (another maker's promo thread).

**Competitor/market moves:**
- **Adobe Express dynamic QR management is unreliable**: beta feature removed Oct 2025 ("removed to be finalized"), partially back in 2026, then "Manage QR" disabled again; Community Manager 20 Nov 2026: still working on restoring it, no timeline. Real "my QR code can't be edited/stopped working" demand from a big brand's users. Only facts from staff posts above should be used; no official help page exists.
- remove.bg shutdown query fully saturated by vendor posts (deep-image, poof.bg, madfable, carbackground, LassoCut, dev.to "I built my own" posts). No new forum threads found; Reddit still unreachable.
- eBay's remover: users report the newer version lost manual eraser/brush. Reinforces Peelo's Refine brush as the eBay angle.

**Product/content ideas (ranked):**
1. **ForeverQR guide (Wed): "Adobe Express QR code can't be edited / Manage QR missing"** — rescue topic, cite the staff posts by date, explain static vs dynamic, how to check whether a printed code is static (scan shows the final URL vs an Adobe short link — verify how Adobe's links look before claiming), what to do. No speculation on Adobe's plans. Needs no approval.
2. Marketplace presets in batch (unchanged; needs approval).
3. Peelo hero copy test naming "erase/restore brush" for the eBay pain (copy-only Thursday item).

**Next:** Mon — metrics + plan (remove.bg closes Tue 1 Dec). Thu 3 Dec — past-tense pass (wording prepared in Nov 26 entry). Wed 2 Dec candidate — Adobe Express QR rescue guide.

**Needs Vedant:** post threads 1 and 2 (best; #1 active this week). Still open: GoatCounter access, iPhone Peelo fix (segment.js), $9 vs $19 decision, optional 3:4 framing.

## 2026-11-30 (Mon) — Metrics + plan (remove.bg closes Tue 1 Dec, 9:00 CET = 3:00 ET)

**Metrics:** none, fourth Monday in a row. curl to hyphenatesi.goatcounter.com returns 000 (proxy), and WebFetch fails with PROVENANCE_REQUIRED (permission prompt not answered in the unattended run). Weekly planning is still blind; the cheapest fix is Vedant pasting a 3-line weekly summary (visits, top 5 pages, top referrers, upgrade-click/pro-unlocked counts) into this log, or allowing the domain for scheduled runs.

**Quick improvement (prepared, not merged):** branch `removebg-past-tense` (commit a4b09c3). Past-tense pass moved from Thu to **Tue**, because the site closes at 3:00 ET Tuesday, before Tuesday's run, and both pages + the Peelo landing FAQ would otherwise read "is shutting down" for two days at peak search time. Changes: shutting-down page title "remove.bg Shut Down on Dec 1, 2026: What to Use Now" (51), new description (144), lede/body/FAQ past tense, pre-cutoff checklist replaced with "If you used remove.bg" (receipts by email, annual refund, fix automations); remove-bg-alternative description/lede/table header/FAQ past tense, "save first" step removed, API FAQ now names Leonardo.ai per Photoroom; Peelo landing FAQ + JSON-LD + "Switching from remove.bg?" paragraph; homepage and guide-list link text "remove.bg shut down". All wording is "remove.bg's pricing page said…", so nothing claims what we didn't see. site_check on the branch: 38 pages, 34 sitemap URLs, OK. URLs unchanged.
**Tuesday merge steps:** try to open remove.bg and remove.bg/pricing (only mention a redirect to Canva if actually seen); `git merge removebg-past-tense`; bump peelo/sitemap.xml lastmod for both pages + sitemap index; rerun gen_guides.py if main's sources changed; site_check; push.

**This week's three target topics:**
1. **Tue (Peelo): merge the past-tense pass (above), then the Depop listing photos guide.** Why: Depop is the next reseller guide in the backlog, and Gen-Z sellers list heavily over December. Open Depop's own help pages for photo count and aspect ratio before writing (don't assume square; Poshmark moved to 3:4). If time is short, ship the merge and push the guide to a later day — the merge is time-critical, the guide isn't.
2. **Wed (ForeverQR): "Adobe Express QR code can't be edited / Manage QR missing" rescue guide.** Why: Friday's scan found real, ongoing demand from Adobe Express users whose dynamic codes can't be managed (staff posts 10 Sep and 20 Nov 2026). Cite only staff posts by date, explain static vs dynamic, how to tell what a printed code points to (verify how Adobe's short links look before claiming), and the "point a static code at a page you control" fix. No speculation on Adobe's plans.
3. **Thu (improve): Peelo landing copy for resellers — surface the Blur background and Refine brush.** Why: two signals (Mercari's blur finding; eBay sellers losing the eraser in eBay's own remover) point at features Peelo has but the hero doesn't mention. Copy-only, no pricing. If nothing else needs fixing after the merge, do this.

**Backlog:** Vinted guide; Peelo craft/maker photo guide to cross-link from the craft fair QR guide; BatchBG side-by-side test; yard sale sign (spring).

**Needs Vedant:** GoatCounter numbers (paste weekly or allow the domain), four weeks blind. Still open: post Nov 27 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision, optional 3:4 framing.

## 2026-12-01 (Tue) — remove.bg past-tense pass merged + new Peelo guide: Depop photos

**Did (live on main):**
- Merged `removebg-past-tense` (prepared Nov 30): https://hyphenatesi.com/peelo/remove-bg-shutting-down/ ("remove.bg Shut Down on Dec 1, 2026: What to Use Now"), https://hyphenatesi.com/peelo/remove-bg-alternative/ wording, Peelo landing FAQ/JSON-LD and link text across guides now past tense. All phrased as "remove.bg's pricing page said…". remove.bg and /pricing still couldn't be fetched (PROVENANCE_REQUIRED in unattended runs), so no redirect-to-Canva claim and "Checked" dates unchanged. Branch can be deleted.
- https://hyphenatesi.com/peelo/depop-photo-background/ — "Depop Photos: White Background, Square Fit". Angle: Depop's grid is square and its guides ask for pure white / solid backdrops and no borders; tall phone photos of clothes get cropped, so Peelo's Square, centred framing (Subject fills ~90%) keeps the whole item with same-colour padding (not a border). White vs colour (shop consistency) vs light blur; honesty + edge tips for lace/knits/hanger gaps; crosslisting links. CTA `?bg=white&format=square` (checked: preset applies, no page errors).
- Related: Depop ↔ Poshmark/Mercari (Poshmark's hand-picked list swapped bulk for Depop; bulk still in full list). Shutdown page marketplace bullet now names Depop and links the guide. Added to peelo/index.html #guides, homepage hub, peelo/sitemap.xml; lastmods 2026-12-01 for peelo/, shutdown, alternative, poshmark, sitemap index, homepage.

**Sources (opened today via fetch, none dated):** Depop Curation Guide PDF ("Photos to be square so they'll fit on the grid within the app"), blog "How to take great photos for your shop" (pure white backdrop, first photo = clean shot of whole item), "Tips to take you higher" (square feed, no borders, not featured on Explore), "List like a pro" (tags/flaws, stock photos removed), "How to list an item" (up to four photos, add video). Guide says the posts are undated and to go by the app for photo count.

**Checks:** tools/site_check.py — 39 pages crawled, 35 sitemap URLs, OK. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Ideas:** Depop video tip ("around twice as likely to sell within 30 days", Depop's claim) — Peelo doesn't do video, so left out. A "Square, solid colour" shop-look preset link could be a Thursday copy item. Vinted is the last reseller guide in the backlog.

**Next:** Wed — ForeverQR "Adobe Express QR can't be edited / Manage QR missing" rescue guide. Thu — Peelo landing copy for resellers (Blur + Refine brush).

**Needs Vedant:** nothing new. Still open: GoatCounter numbers, post Nov 27 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-02 (Wed) — New ForeverQR rescue guide: Adobe Express QR code can't be edited

**Did (live on main):**
- https://hyphenatesi.com/foreverqr/adobe-express-qr-code/ — "Adobe Express QR Code Can’t Be Edited? What to Do" (49 chars). Explains why answers conflict (static-only in 2025 help/staff posts; dynamic via "Track QR code" toggle per Community Manager Sep 2026), Manage QR disabled/missing since Oct 2026 and staff's 20 Nov 2026 "still actively working on getting this functionality restored", no timeline. Scan-first triage: own link = static (change the page/redirect, or sticker), Adobe address (users report go.adobe.io) = dynamic (only Adobe can change it; users say printed ones still work; plan replacement). Prevention: static code → page you control. CTA to scanner; scan counts trade-off stated honestly.
- Added to every ForeverQR guide's "More guides", foreverqr/index.html guide list, homepage hub, foreverqr/sitemap.xml (2026-12-02). Related-guides link from why-did-my-qr-code-stop-working (lastmod 2026-12-02). Sitemap index + sitemap-pages lastmods bumped.

**Sources (opened today via fetch):** Adobe help "Add QR codes to designs" (updated 17 Dec 2025; static, never expire — partly read via summary); Adobe Community threads 1641275 (Rose DV, Community Manager, Sep 10/16/28 2026), 1653679 (Rose DV, 20 Nov 2026, closed), 1654948 (user, Nov 2026, go.adobe.io), 1225513 (Amitej S, staff, Sep 2025 static only), and the Apr 2025 "Dynamic QR-Code, pls NOT as default" thread (beta). Default state of the toggle is not stated anywhere, so the guide doesn't claim one.

**Checks:** tools/site_check.py — 40 pages crawled, 36 sitemap URLs, OK. New page: no page errors, renders at 390px. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Ideas:** Friday scan — Adobe threads 1654948 (open, Nov 2026, 37 printed codes) is a natural place for Vedant to link this guide; 1653679 is closed. Same rescue pattern could fit other big-brand generators if forum evidence appears (Canva?), verify first.

**Next:** Thu — Peelo landing copy for resellers (Blur + Refine brush). Fri — distribution scan.

**Needs Vedant:** nothing new. Still open: GoatCounter numbers, post Nov 27 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-03 (Thu) — Improve what exists: Peelo landing copy for resellers

**Did (live on main):**
- https://hyphenatesi.com/peelo/#sellers — new "Selling on eBay, Depop, Poshmark or Mercari?" section after the three feature points. Three plain options: white + square (links `?preset=marketplace#tool`, eBay/Depop guides), "Blur the room, keep it real" (links `?bg=blur#tool`; Mercari finding attributed to the Photoroom case study, links the Mercari guide), and Refine edges erase/restore brush for lace/fur/hanger gaps (the eBay-remover pain from the Nov 27 scan). Footnote links Poshmark 3:4 guide and batch. Surfaces Blur and Refine, which the hero never mentioned. Small CSS for list spacing.
- Comparison table "unlimited for $19 once" now uses `<span data-price>` so it follows config.js PRO_PRICE (it was the one landing-page price that didn't). Other hard-coded $19s (guides, JSON-LD, terms) still listed in the earlier log entry for a price change.
- peelo/sitemap.xml peelo/ lastmod + sitemap index → 2026-12-03.

**Checks:** tools/site_check.py — 40 pages crawled, 36 sitemap URLs, OK. Section checked at 390px (no horizontal scroll); both preset links apply (Blur radio on; marketplace preset note shown); no page errors (only sandbox-blocked external requests). No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox). Can't measure the section's effect without numbers; worth watching upgrade-click and download events vs. last month once Vedant shares a summary.

**Ideas:** Blur as a third quick-preset chip next to "Marketplace photo" (JS change, needs approval). Vinted guide still in backlog.

**Next:** Fri — distribution scan (include Adobe thread 1654948 for the new ForeverQR guide). Mon — metrics + plan.

**Needs Vedant:** nothing new. Still open: GoatCounter numbers, post Nov 27 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-04 (Fri) — Distribution + market scan

**Published:** nothing (Friday is scan-only). Site checks run before pushing this log.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Threads (Vedant posts; nothing posted by the agent).** All opened today via fetch. Peelo price read from config.js ($19, 3 free in batch). None mention Peelo/ForeverQR yet.

1. **Adobe Community, "Dynamic QR codes: 'Manage codes' option disappeared, need to change destination URL of a printed QR"** (asked 9 Nov 2026, 2 replies, latest 14 Nov 2026, not locked, no staff reply): https://community.adobe.com/questions-329/dynamic-qr-codes-manage-codes-option-disappeared-need-to-change-destination-url-of-a-printed-qr-1654948
   Asker has ~37 printed dynamic codes and can't change destinations. Best fit for Wednesday's guide.
   Suggested reply: "I made a free QR tool, so take this with that in mind, but I wrote up what I could find from Adobe's own staff posts on this: https://hyphenatesi.com/foreverqr/adobe-express-qr-code/ — short version: as of 20 Nov a Community Manager said the team is still working on restoring it, no timeline. Scan one of your printed codes: if the preview shows an Adobe address, only Adobe can change where it goes, so it's worth planning replacements for anything you can't afford to have wrong. For new prints, a static code pointing at a page you control (your own site or a links page) can be 'edited' by editing that page. ForeverQR (https://hyphenatesi.com/foreverqr/) makes those free, no account."
2. **Microsoft Tech Community, "Look for a QR code creator free and no expiration"** (asked 3 Apr 2026, 13 replies, latest 15 Nov 2026, no lock): https://techcommunity.microsoft.com/discussions/windowsinsiderprogram/look-for-a-qr-code-creator-free-and-no-expiration/4508362
   Wants static codes for product packaging and signage: no login, no watermark, privacy-friendly. Lots of undisclosed promo already; keep it short and specific to packaging.
   Suggested reply: "Disclosure: I made this one. ForeverQR (https://hyphenatesi.com/foreverqr/) is static only, free, no login, no watermark, and the code is generated in your browser, so it encodes your link directly with no redirect or tracking. SVG download for print. For packaging, the advice above (SVG, quiet zone, test on iPhone and Android before a print run) is right; I wrote packaging-specific notes here: https://hyphenatesi.com/foreverqr/product-packaging-qr-code/"
3. **Microsoft Tech Community, "Is online QR code generator safe and good to go?"** (asked 25 Mar 2026, 11 replies, latest 1 Dec 2026, no lock): https://techcommunity.microsoft.com/discussions/windows10space/is-online-qr-code-generator-safe-and-good-to-go/4505794
   Wants a permanent, no-tracking static code for a portfolio site. Active this week; mostly undisclosed promo replies.
   Suggested reply: "The safety check that matters: scan the downloaded code and make sure the preview shows your own URL, not the generator's short link. If it's your URL, the code is static and can't be switched off, tracked or expire. I made ForeverQR (https://hyphenatesi.com/foreverqr/), which only makes static codes, generated in your browser (we never see what you put in). Chrome/Edge's built-in 'Create QR code' mentioned above also works for a quick one. Background: https://hyphenatesi.com/foreverqr/qr-code-that-never-expires/"
4. **eBay Community, "AI Photo Editor Background Edit Not Working"** (iPhone/iPad app errors "try again"; 19 comments; latest absolute timestamp seen 24 Oct 2026, newer relative ones; eBay staff devon@ebay: ticket open, "Product team is working on rolling out a resolution"): https://community.ebay.com/forum/report-ebay-technical-issues-57911/topic/ai-photo-editor-background-edit-not-working-487511/
   Check the latest reply date before posting; skip if eBay has since fixed it. Peelo's iPhone fix is still open, so the reply points to a computer.
   Suggested reply: "While eBay's ticket is open: if you have a computer handy, I made a free browser remover, Peelo (https://hyphenatesi.com/peelo/). Choose white, download the JPG, and upload it as a normal photo so eBay's editor isn't involved. It runs on your own computer, keeps full resolution, and has an erase/restore brush for edges. eBay-specific notes: https://hyphenatesi.com/peelo/ebay-white-background-photos/"
- Skipped: Adobe bug thread "Issue: Dynamic QR code tracking is gone" (1653146, 44 replies, "In Development"; a bug report where people want Adobe's tracking back, promo would be unwelcome); Adobe 1653601 (URL too long to fetch); eBay "Eraser icon missing" (109673, no dates; ~7 months old per a reply); eBay "Background removal tool completely broken on mobile" (likely Apr 2024, fixed by update); eBay 103467 and Ask-a-Mentor 257658 (2023–24, dead). Reddit still unreachable; Nov 20 #5 (r/web_design) remains unchecked.

**Competitor/market moves:**
- Post-shutdown SERP for "remove.bg what to use instead" is now vendor posts switching to past tense (lassocut "remove.bg closed on 1 December 2026", imagic-ai "Has Shut Down", kenerateai "Alternatives After 1 December", sandbase, byebyebg, alphaupscale, explainx, photogrid, dev.to). No forum demand visible outside Reddit. Peelo's shutdown page competes on a saturated query; long-tail reseller guides remain the better bet.
- Adobe Express: "Dynamic QR code tracking is gone" bug thread (from 26 Oct 2026) has 44 replies, staff (Rose DV) 29 Oct: "the team has logged this as an issue and is investigating it"; later pinned "I still don't have an update". Demand is ongoing; the Wed guide covers it.
- eBay iOS background editor erroring (ticket ALERT17111 cited by users, Oct 2026); eraser/refine still missing from eBay's newer tool. Peelo's Refine brush remains the eBay angle — but the iPhone Peelo fix limits who can use it from the eBay app crowd.
- Photoroom has a dedicated Vinted landing page; remove.bg had a "how to sell on Vinted" post. Vinted guide still unclaimed by us.

**Product/content ideas (ranked):**
1. **iPhone Peelo fix (segment.js, needs approval)** — eBay/Depop/Poshmark sellers list from phones; today's best Peelo thread had to say "if you have a computer". Highest leverage item that's blocked.
2. **Vinted guide (Tue)** — last reseller guide in the backlog; check Vinted's own help pages for photo rules first.
3. ForeverQR "Is this QR code generator safe?" guide — Dec 1 activity on the MS thread; checklist (scan shows your URL, no redirect, no data stored). Wednesday candidate; verify claims against our own code only.

**Next:** Mon — metrics + plan. Tue candidate — Vinted guide.

**Needs Vedant:** post threads 1–3 (1 and 3 best; 3 active this week). Still open: GoatCounter numbers, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-07 (Mon) — Metrics + plan

**Metrics:** none, fifth Monday in a row. curl to hyphenatesi.goatcounter.com → 000 (proxy); WebFetch → PROVENANCE_REQUIRED (permission prompt unanswered in unattended runs). The Blur/Refine reseller section (Thu 3 Dec) and the remove.bg past-tense pass can't be evaluated. Fix is still: Vedant pastes a weekly 3-line summary here (visits, top 5 pages, top referrers, upgrade-click/pro-unlocked counts), or allows the domain for scheduled runs.

**Quick improvement (live on main):** fact refresh of https://hyphenatesi.com/foreverqr/adobe-express-qr-code/. Adobe's bug report "Issue: Dynamic QR code tracking is gone" (1653146, tag "Acknowledged", 46 replies, read today) has a pinned Community Manager (Rose DV) reply, undated in the fetch: Manage QR Codes and dynamic codes were "an experimental capability, labeled as beta. The team is evaluating how it should work going forward", "no date or commitment", and "Existing dynamic QR codes will keep redirecting and scans are still being recorded." Guide previously said "Adobe hasn't said anything either way" — now quotes the staff statement (body, Option B, FAQ + JSON-LD), adds the bug report to Sources, "Checked 7 December 2026". No staff post after 20 Nov on 1653146 or 1654948; nobody reports Manage QR back. foreverqr/sitemap.xml lastmod + sitemap index → 2026-12-07. site_check: 40 pages, 36 sitemap URLs, OK.

**This week's three target topics:**
1. **Tue (Peelo): Vinted listing photos guide.** Why: last reseller guide in the backlog; Photoroom has a Vinted page, we don't; December is peak clear-out/gift resale. Sources needed first: Vinted's "What photos you should upload" (help/48) and "Uploading step by step" (help/375). Today vinted.com/help/48 and /375 failed to fetch (client error); try vinted.co.uk/help/48 and /help/375 Tuesday. Don't state photo count/aspect ratio/rules without having opened a Vinted page. If Vinted is unreachable, fall back to "Facebook Marketplace photos" only if FB's own help page can be opened; otherwise push to Thu and do a different verified topic.
2. **Wed (ForeverQR): "Is this QR code generator safe?" checklist.** Why: MS Tech Community thread active 1 Dec; the safety question (tracking, expiry, redirects, data) is ForeverQR's strongest honest differentiator. Every claim about ForeverQR must be verified in foreverqr/js (generated in browser, no network calls with the content, no redirect); generic checks (scan shows your own URL = static) need no outside source. No claims about specific competitors unless sourced.
3. **Thu (improve): cross-links + reseller hub coherence.** Add Vinted to the eBay/Depop/Poshmark/Mercari guides' related lists and the Peelo #sellers section; link the new safety guide from qr-code-that-never-expires, adobe-express-qr-code and why-did-my-qr-code-stop-working; check titles/descriptions of the five reseller guides for consistency. Copy-only.

**Backlog:** Peelo craft/maker photo guide (cross-link from craft fair QR guide); BatchBG side-by-side test; yard sale sign (spring); Blur preset chip (JS, needs approval).

**Needs Vedant:** GoatCounter numbers (five weeks blind). Still open: post Dec 4 threads 1 and 3, iPhone Peelo fix (segment.js), $9 vs $19 decision. Old branches removebg-past-tense (merged) can be deleted.

## 2026-12-08 (Tue) — New Peelo guide: Vinted listing photos

**Did (live on main):**
- https://hyphenatesi.com/peelo/vinted-listing-photos-background/ — "Vinted Photos: Clean Background, Real Details" (53). Angle: Vinted's help sets no background colour or photo shape; it cares about the whole item, labels and flaws (and authenticity for branded items). So: clean up only the first (front) photo with white / light neutral / Blur, keep Original framing (switch to Square if Vinted's preview crops), leave back/labels/details/flaws unedited, don't recolour. Edge tips (Refine edges), crosslisting links. CTA `?bg=white&format=original`. Related: Depop, Poshmark, bulk.
- Added to peelo/index.html #guides, homepage hub, peelo/sitemap.xml (2026-12-08); peelo/ + homepage + sitemap index lastmods → 2026-12-08. All guides' "More guides" lists regenerated.

**Sources (opened today via fetch, none dated):** Vinted help "Uploading step by step" UK (help/4/375: up to 20 images, show flaws, clean/wash items, sizing labels for multi-size listings) and US (help/375: up to 20, SNAD returns); "How to take photos of branded items" (help/601: front of entire item first, back, labels/codes, ≥3 detail close-ups, proof of purchase, natural light, listings may be hidden/deleted if authenticity not shown). help/48 ("What photos you should upload") failed to fetch on .co.uk and .com (client error), so nothing from it is used. No claim about Vinted's grid aspect ratio (not verified).

**Checks:** tools/site_check.py — 41 pages crawled, 37 sitemap URLs, OK. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Next:** Wed — ForeverQR "Is this QR code generator safe?" checklist. Thu — cross-links: add Vinted to eBay/Depop/Poshmark/Mercari related lists (related.py) and the Peelo #sellers section; link the safety guide from QR rescue guides.

**Needs Vedant:** nothing new. Still open: GoatCounter numbers, post Dec 4 threads 1 and 3, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-09 (Wed) — New ForeverQR guide: Are free QR code generators safe?

**Did (live on main):**
- https://hyphenatesi.com/foreverqr/are-qr-code-generators-safe/ — "Are Free QR Code Generators Safe? A 5-Point Check" (49). Five checks a creator can run without trusting anyone: (1) scan the download — own address = static, generator short link = dynamic/rented; (2) "free" shouldn't need an account/trial, check for watermarks; (3) offline test: load page, go offline, make a code — if it still works it was made on-device; (4) destination https, exact page, test on two phones; (5) sticker-over risk on public signs (FTC quote), print the domain in words next to the code. Honest "How ForeverQR answers these" section incl. GoatCounter page views/events (matches privacy.html) and trade-offs (no scan counts, can't edit). 4-question FAQ + JSON-LD.
- Added to every ForeverQR guide's "More guides", foreverqr/index.html guide list, homepage hub, foreverqr/sitemap.xml. Related-guides links from qr-code-that-never-expires and why-did-my-qr-code-stop-working. Lastmods → 2026-12-09 (foreverqr/, never-expires, why-did, new page, sitemap index, homepage).

**Verified in our code:** foreverqr/js/app.js — analytics `track()` sends only event names; only network call is the waitlist form (SIGNUP_ENDPOINT empty → sends nothing). Playwright: loaded /foreverqr/?type=url, set context offline, typed a URL → payload updated, zero requests after load. So the offline-test claim holds for ForeverQR.

**Sources (opened today via fetch):** FTC consumer alert "Scammers hide harmful links in QR codes to steal your information" (Alvaro Puig, Dec 6 2023): "There are reports of scammers covering up QR codes on parking meters with a QR code of their own." QR Code Generator trial-expiry help page failed to fetch (PROVENANCE_REQUIRED), so the new guide makes no provider-specific claim and links our why-did guide instead.

**Checks:** tools/site_check.py — 42 pages crawled, 38 sitemap URLs, OK. New page 390px no horizontal scroll, no page errors. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Ideas:** Friday — MS Tech Community "Is online QR code generator safe" thread (4505794) is now a direct fit for this guide; update the Dec 4 suggested reply #3 to link it. The scanner's link warnings (http, punycode, raw IP, @ trick, shorteners) could get its own "how to check a QR code before you scan" guide for the scanning side.

**Next:** Thu — cross-links: Vinted into eBay/Depop/Poshmark/Mercari related lists (related.py) and Peelo #sellers section; reseller guide title/description consistency.

**Needs Vedant:** nothing new. Still open: GoatCounter numbers, post Dec 4 threads 1 and 3, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-10 (Thu) — Improve what exists: reseller cross-links + safety guide link

**Did (live on main):**
- Vinted joined the reseller cluster. related.py: Vinted added to the hand-picked "Related guides" of eBay, Mercari, Poshmark and Depop (reasons: labels/flaws matter more than backdrop on Vinted); eBay added to Vinted's list. Crosslisting paragraphs in the Mercari and Depop guides now link the Vinted guide; eBay guide's "You crosslist" line names Vinted. Regenerated all guides.
- https://hyphenatesi.com/peelo/#sellers — heading now "Selling on eBay, Depop, Poshmark, Mercari or Vinted?" plus one line: on Vinted, clean up only the first photo and keep labels/flaws as shot (links the Vinted guide). Wording matches what Vinted's help pages say (Dec 8 sources).
- https://hyphenatesi.com/foreverqr/adobe-express-qr-code/ — Related guides now links the new "Are free QR code generators safe?" guide (never-expires and why-did already linked it on Wed).
- Reviewed the five reseller guide titles/descriptions: all ≤ 60 / ≤ 155 and consistent enough ("<Marketplace> Photos/Cover…| Peelo"); left unchanged rather than churn titles with no data.
- Lastmods → 2026-12-10: peelo/, five reseller guides, adobe-express-qr-code, both sitemap entries in the index.

**Checks:** tools/site_check.py — 42 pages crawled, 38 sitemap URLs, OK. No JS changed.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox).

**Next:** Fri — distribution scan; refresh Dec 4 reply #3 (MS "Is online QR code generator safe") to link are-qr-code-generators-safe. Backlog: "how to check a QR code before you scan" guide (scanner warnings), Peelo craft/maker guide, Blur preset chip (JS, needs approval).

**Needs Vedant:** nothing new. Still open: GoatCounter numbers, post Dec 4 threads 1 and 3, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-11 (Fri) — Distribution + market scan

**Published:** nothing (Friday is scan-only). tools/site_check.py before pushing this log: 42 pages, 38 sitemap URLs, OK.

**Metrics:** not attempted (GoatCounter unreachable from the sandbox; sixth week blind).

**Fetching was patchy today:** Microsoft Tech Community threads (4505794, 4508362) and Adobe 1654948 returned PROVENANCE_REQUIRED (unread); some pages came from stored copies. Reddit still unreachable. Threads below were opened today unless marked.

**Threads (Vedant posts; nothing posted by the agent).** Peelo price read from config.js: $19, 3 free in batch.

1. **Shopify Community, "Option to automate background removal from product photos"** (asked 18 Jul 2024; latest reply 5 Nov 2026; no accepted answer per page summary; replies name remove.bg, Canva, a paid Pixc app and an "AI Outfit Ideas" tool): https://community.shopify.com/t/option-to-automate-background-removal-from-product-photos/340544
   Store owner with many product photos wants batch removal. Shopify Community accepts disclosed maker posts (two competitors posted "disclosure: I built it" threads, e.g. CutSubject 2 Dec). Note remove.bg, named in a reply, closed 1 Dec.
   Suggested reply: "Disclosure: I built this one. Since remove.bg (mentioned above) closed on 1 December, here's another option: Peelo (https://hyphenatesi.com/peelo/) runs the model in your browser, so photos aren't uploaded and you keep full resolution. Batch mode does 3 photos free; unlimited batch is a one-time $19, no subscription. For Shopify I'd export white JPGs at a consistent square size so the collection grid lines up. Bulk walkthrough: https://hyphenatesi.com/peelo/bulk-background-remover/ Honest limit: hair/lace/glass edges sometimes need a touch with the erase/restore brush."
   (Before posting: re-read PRO_PRICE in peelo/config.js.)
2. **Adobe Community, "Track QR codes - Beta"** (asked 23 Mar 2026, 0 replies, no staff answer): https://community.adobe.com/questions-329/track-qr-codes-beta-1554649
   Express Free user turned on tracked (dynamic) codes and asks if/when they expire. Unanswered for 9 months; our Adobe guide quotes Adobe's later staff statement.
   Suggested reply: "In case it helps anyone landing here: in Adobe's bug thread on dynamic codes, a Community Manager said the tracked codes were a beta feature and that existing dynamic QR codes will keep redirecting and scans are still being recorded, with no commitment on what happens next. I made a free static QR tool, so I'm biased, but I collected the staff posts here: https://hyphenatesi.com/foreverqr/adobe-express-qr-code/ — if you'll print a lot of them, a static code (scan preview shows your own URL) can't expire because nothing sits in between."
3. **Adobe Community, "How long do the barcodes (for links) last? If you have a membership…"** (asked 21 Sep 2026, 1 reply; read from stored copy dated 29 Nov): https://community.adobe.com/questions-329/how-long-do-the-barcodes-for-links-last-if-you-have-a-membership-are-they-continuous-1643171
   Already answered by staff (Rose DV: standard Express codes "don't expire", membership doesn't change that). **Skip posting** — nothing to add; listed so it isn't re-checked.
4. **Carry-over (not re-opened today, fetch blocked):** MS Tech Community "Is online QR code generator safe and good to go?" 4505794 — updated reply now that the safety guide exists:
   "The check that matters: scan the downloaded code and make sure the preview shows your own URL, not a generator short link. I made ForeverQR (https://hyphenatesi.com/foreverqr/), static only, made in your browser; I wrote up a 5-point check that works for any generator, including how to test whether a code is made on your device (go offline and see if it still works): https://hyphenatesi.com/foreverqr/are-qr-code-generators-safe/"
   Also still open from Dec 4: Adobe 1654948 (reply #1) — check the latest reply date before posting.
- Skipped: eBay 487511 (only a stored copy from 26 Oct available; can't confirm it's still broken — skip unless Vedant sees recent posts); Airbnb "Welcome Book for Guests" (answered, qifi.org already recommended) and "Offering automatic Wifi connection" / "Can I create a QR code for my custom link?" (stored copies, no dates); Apple 255347271 (redirects); Photoshop "Remove Background" bug threads (Photoshop users, wrong fit).

**Competitor/market moves:**
- Search results for "remove background product photos free" and "remove.bg alternative" are now almost entirely vendor pages (snappyit, navid.me, batchbg, nobg.online, devbento, backgroundless, freeremovebg, lassocut, bgremover.online…); many claim "no upload". "In-browser/private" alone no longer differentiates; full-res + Refine brush + reseller guides + one-time price are the clearer angles.
- New browser removers launched on Shopify Community with disclosure posts (CutSubject 2 Dec 2026: free, no watermark, no daily limit). Shows Shopify Community tolerates disclosed maker posts.
- Canva now owns remove.bg; several blogs push "Canva background remover free? what works without Pro". Possible guide angle, but only with Canva's own pricing page opened.

**Product/content ideas (ranked):**
1. **Vedant posts a disclosed "I built a free in-browser background remover for product photos" thread on Shopify Community** (format competitors already use). Highest reach for least work; asks for feedback, which also gives real user input.
2. **iPhone Peelo fix (segment.js, needs approval)** — still the main limit for phone-first resellers.
3. **Shopify product photos guide (Tue candidate):** white/square product images for a Shopify collection grid, batch workflow. Needs Shopify's own help page on image sizes opened first; no numbers otherwise.

**Next:** Mon — metrics + plan (consider Shopify guide; "how to check a QR code before you scan" for Wed).

**Needs Vedant:** post threads 1 and 2 (and Dec 4 #1/#3 if still relevant); consider idea 1. Still open: GoatCounter numbers, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-13 (Sun) — GoatCounter now reachable (setup note)

Vedant allowed hyphenatesi.goatcounter.com for these runs; the dashboard is public. Read with curl/Playwright via `?period-start=YYYY-MM-DD&period-end=YYYY-MM-DD` (server-rendered Pages list; referrers/browsers/locations widgets need JS from static.zgo.at, which is still blocked, so they show "Loading…").
First numbers (visits): since data starts 19 Oct → 95 total; 1 Nov–13 Dec → 66; week 6–12 Dec → 3 (Vinted guide, Adobe QR guide, Depop guide, 1 each).
Top pages since 19 Oct: / 32, /peelo 13, car photo 3, LinkedIn headshot 3, remove-bg-alternative 3, Amazon white bg 2, /foreverqr 2, remove-without-uploading 2. Events seen: batch-open 2, upgrade-click 2.
404s hit: /craft-fair-qr-code, /wedding-qr-code, /qr-code-that-never-expires at the site root (real pages live under /foreverqr/). No internal link points there; source unknown. Candidate fix for Thursday: root-level redirect stubs (new pages, not renames).
Takeaway for Monday: traffic is tiny; guides are getting single-digit visits. Distribution (posting threads) likely matters more than another guide right now.

## 2026-12-14 (Mon) — Metrics + plan

**Metrics (GoatCounter, public dashboard, read with curl; referrers/locations widgets still need JS from static.zgo.at, which is blocked):**
- Week 7–13 Dec: **1 visit** (Vinted guide). Week 30 Nov–6 Dec: **10 visits**, but **5 of the 10 were 404s** on root-level slugs: /remove-bg-shutting-down, /remove-bg-alternative, /craft-fair-qr-code, /wedding-qr-code, /qr-code-that-never-expires (real pages are under /peelo/ or /foreverqr/). Other hits: / 2, Adobe QR guide 1, Depop guide 1, Mercari guide 1.
- All time (19 Oct–14 Dec): / 32, /peelo 13, car photo 3, LinkedIn headshot 3, remove-bg-alternative 3, Amazon white bg 2, /foreverqr 2, remove-without-uploading 2; events batch-open 2, upgrade-click 2. No cutout-done/download events recorded at all, and no pro-unlocked.
- Read: almost no organic search traffic yet; the remove.bg shutdown week brought no visible spike. New guides get 0–1 visits each. Someone is linking (or typing) guide URLs without the folder prefix, a link we can't see (no referrer widget).

**Quick fix (live on main):** those 404s now land on the real page.
- New noindex redirect stubs (meta refresh + JS replace + canonical, GoatCounter kept): /remove-bg-shutting-down/, /remove-bg-alternative/, /craft-fair-qr-code/, /wedding-qr-code/, /qr-code-that-never-expires/. New pages only; nothing renamed; not in sitemaps (noindex).
- 404.html: a small script that, for any single-segment path, HEAD-checks /peelo/<slug>/ then /foreverqr/<slug>/ and redirects if one exists (keeps query/hash). Covers every current and future guide without a list.
- Tested with a local server that serves 404.html for missing paths (like Pages): all 5 stubs + 2 unstubbed guide slugs redirect correctly, true 404s stay, no page errors. site_check: 42 pages, 38 sitemap URLs, OK.

**This week's three target topics:**
1. **Tue (Peelo): "Canva background remover is Pro-only — free alternative" guide.** Why: remove.bg is now Canva's and closed on 1 Dec, so ex-remove.bg users land in Canva, where (per several blogs) BG Remover needs Pro. That's the live post-shutdown search intent; the existing shut-down/alternative pages cover remove.bg, not Canva. Must open Canva's own pricing/help page first and quote only what it says (whether BG Remover is Pro-only, any free trial). If Canva's pages can't be opened, fall back to "Facebook Marketplace listing photos" only if Facebook's help page opens; otherwise do a different verified topic. (Note: Friday's "Shopify product photos" idea is already covered by /peelo/remove-background-shopify-product-photos/ — don't duplicate.)
2. **Wed (ForeverQR): "How to check a QR code before you scan it."** Why: the scanning side of the safety guide; ForeverQR's scanner already flags risky links (http, punycode, raw IP, @ trick, shorteners — verify each in foreverqr/js/app.js before naming it). Pairs with the FTC sticker-over warning already cited. Link from are-qr-code-generators-safe.
3. **Thu (improve): strengthen the pages that actually get visits.** Car photo, LinkedIn headshot, remove-bg-alternative and Amazon white bg are the only guides with >1 visit. Check facts/dates, make the "Open Peelo with these settings" CTA obvious above the fold, and add 2–3 related links each. Also check why no cutout-done/download events have ever been recorded (events added 4 Nov): confirm in peelo/js that track() fires them (read only; any JS change needs a ?stub=1 test, segment.js stays untouched).

**Strategy note:** with ~1–10 visits a week, distribution beats more pages. The highest-value thing this week is still Vedant posting the ready threads (Dec 11 #1 Shopify Community, #2 Adobe Track QR) and a disclosed maker post on Shopify Community.

**Backlog:** Peelo craft/maker guide; Facebook Marketplace photos; BatchBG side-by-side test; yard sale sign (spring); Blur preset chip (JS, needs approval).

**Needs Vedant:** (1) If you shared guide links anywhere without the /peelo/ or /foreverqr/ part (launch kit, a post, a profile), fix them at the source; they now redirect anyway. (2) Post Dec 11 threads 1–2. Still open: iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-15 (Tue) — New Peelo guide: Is Canva's Background Remover free?

**Published:** https://hyphenatesi.com/peelo/canva-background-remover-free-alternative/ (~770 words). Targets "canva background remover free" from ex-remove.bg users who land in Canva.
- **Monday's premise was partly wrong:** it is not simply "Pro-only". Canva's help page says paid plans; its feature page says "a limited number of free high-resolution downloads" (no number). The guide quotes both. Don't write "Pro-only" anywhere.
- Other sourced facts: photos under 9 MB; results above 10 MP downscaled to 10 MP; up to 50 images at a time; transparent design download not on Canva Free. Peelo's 16 MP vs Canva's 10 MP is a real, citable difference.
- Not verified: Canva's pricing page (fetch blocked) and, first-hand, whether an uploaded transparent PNG keeps transparency in Canva (only getPNG, a competitor, says so). The page says both plainly.
- Linked from: homepage hub, Peelo #guides, remove-bg-alternative, remove-bg-shutting-down, make-background-transparent.

**Also updated:** the Canva facts on remove-bg-alternative and remove-bg-shutting-down (limited free downloads, 10 MP cap; sources now canva.com instead of canva.cn). Sitemap lastmods.

**Checks:** site_check OK (43 pages, 39 sitemap URLs). CTA preset tested with ?stub=1: transparent PNG downloads, no page errors. No JS changed.

**Metrics (GoatCounter):** 7–13 Dec 1 visit (Vinted guide); 14–15 Dec (to ~7am ET) 0.

**Next:** Wed — "How to check a QR code before you scan it" (verify each scanner warning in foreverqr/js/app.js first). Thu — as planned Monday. Friday idea: look for threads asking how to remove a background on Canva Free.

**Needs Vedant:** nothing new. Optional 2-minute check: upload a Peelo PNG to a free Canva account and confirm the transparency holds, so the guide can say we tested it. Still open: post Dec 11 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-16 (Wed) — New ForeverQR guide: How to check a QR code before you open it

**Published:** https://hyphenatesi.com/foreverqr/check-qr-code-before-scanning/ — "How to Check if a QR Code Is Safe Before You Open It" (~840 words). The scanning side of are-qr-code-generators-safe: see the link from camera/photo/screenshot, find the real website name, what each scanner warning means, stickers on signs, what to do after a bad one. CTA opens the scanner tab (#scan).
- Sources opened (stored copies, via the fetch agent): FTC alert of 3 Sep 2026 (parking-meter stickers; preview the link, check spelling; recovery steps) and Apple Support 102680 (tap the link to open). The FTC's Dec 2023 alert could not be opened today, so it isn't cited on the new page; generators-safe still cites it from 9 Dec.
- Scanner claims tested with 12 generated codes through Upload image: http, punycode, raw IP, "@" and bit.ly all warn; Wi-Fi/contact/SMS/phone/text are identified; nothing opened and no image was sent anywhere.
- **Gap found:** the scanner gives no warning for a trusted name used as a subdomain (yourcity.gov.parking-pay.example), and it highlights the whole host rather than the registered domain. The guide says so plainly.
- Linked from: homepage hub, ForeverQR guide list, "More guides" on all ForeverQR guides, related links on generators-safe and why-did-my-qr-code-stop-working. Sitemap lastmods updated.

**Checks:** site_check OK (44 pages, 40 sitemap URLs). CTA opens the scanner, no page errors. No JS changed.

**Metrics (GoatCounter):** 14–16 Dec (to ~7am ET): nothing recorded.

**Ideas:** (1) scanner: highlight only the registered domain, or warn when a well-known ending (.gov, .com) appears mid-host (small JS change in foreverqr/js/app.js; needs care with endings like .co.uk). (2) Friday: look for "is this QR code safe" threads; the guide gives a useful answer.

**Next:** Thu — as planned Monday: strengthen car photo, LinkedIn headshot, remove-bg-alternative and Amazon white bg (facts, CTA above the fold, related links), and find out why no cutout-done/download events have been recorded.

**Needs Vedant:** nothing new. Still open: post Dec 11 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-17 (Thu) — Improve what exists: facts, sources and links on the most-visited guides

**Updated:**
- https://hyphenatesi.com/peelo/remove-bg-alternative/ — Photoroom column now uses Photoroom's own help pages (web app 2000 × 2000 px free, 4096 × 4096 px paid; Free plan 25 exports a week / 100 a month) instead of a third-party blog. Heading now past tense.
- https://hyphenatesi.com/peelo/remove-background-car-photo/ — it had no sources. Added a "how many photos" section and FAQ, plus damage/over-editing advice, from Autotrader UK and CarGurus. Removed an unsupported "sells better" claim.
- https://hyphenatesi.com/peelo/white-background-amazon-product-photo/ — added the file-name rule and a source from Amazon's seller forum (poster TaylorR_Amazon; the page shows no staff label). Dropped GIF (not in that post) and two unsupported claims.
- Links: car photo from full-resolution and bulk; LinkedIn from make-transparent; remove-bg-alternative from LinkedIn. Sitemap lastmods.

**Why no cutout-done/download events? Tracking is not broken.** Tested peelo/?stub=1 with a stand-in for count.js: cutout-done and download-png both fire. With ~15 tool visits ever, the likelier reasons are that few visitors finish a cutout, or that blockers stop GoatCounter. Not proven: the real count.js is blocked from here. The main CTA is already above the fold at 390 px on all four guides (y ≈ 377–409), so no layout change.

**Not verified:** LinkedIn's help pages refuse automated reading, so that guide still rests on the Linearity source (content unchanged, date not bumped). remove.bg's pricing page could not be opened today, so its wording is unchanged.

**Checks:** site_check OK (44 pages, 40 sitemap URLs). No JS changed.

**Metrics (GoatCounter):** 10–17 Dec: 1 visit (Vinted guide).

**Next:** Fri — distribution + market scan. With 1 visit a week, posting threads matters more than more page edits.

**Needs Vedant:** still open: post Dec 11 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision. Optional: process one photo on the live site with no ad blocker and see whether "event-cutout-done" appears in GoatCounter.

## 2026-12-18 (Fri) — Distribution + market scan

**Metrics (GoatCounter):** 11–18 Dec: **0 visits**. Second week at 0–1.

**Threads (Vedant posts; nothing posted by the agent).** Price read from peelo/config.js: PRO_PRICE "$19", FREE_BATCH_LIMIT 3. All opened today via the fetch agent (Adobe 1654401 was a stored copy from 16 Dec). Re-check PRO_PRICE before posting.

1. **Adobe Community, "The background remover has been made premium on the free version of Adobe Express… Why???"** (asked 5 Nov 2026, 10 replies, latest 29 Nov; open; Community Manager's "correct answer" only says Adobe is testing feature access and it may not be permanent; no alternative offered): https://community.adobe.com/questions-329/the-background-remover-has-been-made-premium-on-the-free-version-of-adobe-express-which-means-i-have-to-start-paying-for-it-why-1654401
   Best fit this week: people who just lost a free remover.
   Suggested reply: "For anyone who just needs a cutout while this gets sorted out: I made a free background remover, Peelo (https://hyphenatesi.com/peelo/), so I'm biased. It runs in your browser (photos aren't uploaded), no account, and downloads a transparent PNG at full resolution up to 16 MP, which you can then place in your Express design as a normal image. Single photos are free; batch is 3 free at a time. Honest limit: fine hair or see-through edges sometimes need a quick touch with the erase/restore brush."
2. **Microsoft Tech Community, "Easy way to erase background from photos on my Win11 PC?"** (asked 9 Sep 2026, 12 replies, latest visible 8 Nov; no accepted answer): https://techcommunity.microsoft.com/discussions/windows11/easy-way-to-erase-background-from-photos-on-my-win11-pc/4554800
   Replies already name Windows Photos/Paint, CLI tools, CutItOut, toolab. Asker asks whether results are clean or need touch-up — answer that honestly.
   Suggested reply: "Disclosure: I made Peelo (https://hyphenatesi.com/peelo/), a free remover that runs inside the browser, nothing to install and nothing uploaded. To your touch-up question: on products, people and pets with a clear outline it's usually clean straight away; flyaway hair, lace and glass are where you'll sometimes want the erase/restore brush for a few seconds. It keeps full resolution (up to 16 MP), which the built-in Photos option is fine for too if you only do the odd picture."
3. **Microsoft Tech Community, "How can I remove bg from photo using an AI tool?"** (asked 27 Aug 2026, 10 replies; only the CLI reply read; latest reply date unknown): https://techcommunity.microsoft.com/discussions/windows10space/how-can-i-remove-bg-from-photo-using-an-ai-tool/4550781
   Wants several photos, clean hair/edges.
   Suggested reply: "If you'd rather not set up Python: I built Peelo (https://hyphenatesi.com/peelo/), which runs an IS-Net model in your browser, so nothing is uploaded and output stays full resolution (up to 16 MP). Batch mode does 3 photos free; unlimited batch is a one-time $19. For hair, it gets most of it; the very finest strands can need the restore brush. Walkthrough for several photos: https://hyphenatesi.com/peelo/bulk-background-remover/"
4. **Microsoft Tech Community, "Need help to turn a link into a QR code for free"** (asked 23 Mar 2026, 9 replies; visible answer is the qrencode CLI, though the asker wanted a website): https://techcommunity.microsoft.com/discussions/windowsinsiderprogram/need-help-to-turn-a-link-into-a-qr-code-for-free/4504987
   Suggested reply: "If you want a website rather than a command line: I made ForeverQR (https://hyphenatesi.com/foreverqr/), free, no account, made in your browser. It only makes static codes, so the link is inside the code and can't expire or start showing ads. Tip for any generator: scan the downloaded code and check the preview shows your own link, not a short link from the generator."
5. **Microsoft Tech Community, "Safe and easy way to generate a qr code free for website link or file?"** (asked 31 Mar 2026, 8 replies; latest unknown; visible answer is CLI tools): https://techcommunity.microsoft.com/discussions/windows11/safe-and-easy-way-to-generate-a-qr-code-free-for-website-link-or-file/4507157
   Suggested reply: "For the link part: ForeverQR (https://hyphenatesi.com/foreverqr/), which I made, builds the code in your browser with nothing uploaded, and it's static so it never expires. For the PDF: a QR code can't hold the file itself, only a link to it, so the file has to live somewhere online (OneDrive/Google Drive 'anyone with the link'), then you make a code for that link. I wrote up how to check any generator is safe: https://hyphenatesi.com/foreverqr/are-qr-code-generators-safe/"
- Skipped: Adobe 1546882 (Express Bulk Create; staff answered, Express-specific); Adobe 1221528 (locked); Apple 256153361 (redirects); MS 4505070 (already listed earlier).

**Competitor moves:**
- **Pixeroom** posted on Shopify Community 17 Dec ("free to start, no card"; batch background removal + resize for collection grids). No resolution or upload-vs-browser stated.
- **CutSubject** (Shopify Community, 2 Dec): in-browser, free, no daily limit claimed, up to 6,000 px long side, HEIC input, erase/restore/edge brushes, GIF/APNG pages. On paper it matches Peelo's free single-photo offer and beats it on HEIC + resolution; Peelo's edge is the guides and the batch flow. 0 replies so far.
- **Adobe Express** is testing moving its free background remover to Premium for some users (staff: "not necessarily permanent"). Together with remove.bg → Canva (limited free HD downloads), the two big "free" options are getting less free. Possible Tuesday guide: "Adobe Express background remover now Premium? Free alternative" — only quoting the staff post, opened live.
- Search results for remove.bg alternatives remain wall-to-wall vendor blogs; dev.to has several maker posts (removebg-closing), another possible free channel.

**Product/content ideas (ranked):**
1. **Vedant posts thread 1 (Adobe Express) and a disclosed maker post on Shopify Community** — two competitors have done it in the last 3 weeks with 0 replies, so expectations low, but it costs 10 minutes and traffic is at 0.
2. **HEIC input in Peelo** (iPhone photos; CutSubject has it). Feature → needs approval; check whether the browser decode path already handles it on Safari before building.
3. **Guide: Adobe Express background remover gone Premium — free alternative** (Tue candidate).

**Checks:** log-only change; site_check OK (44 pages, 40 sitemap URLs).

**Needs Vedant:** post threads 1–2 (best fits). Still open: iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-21 (Mon) — Metrics + plan

**Metrics: not read today.** The page-reading tool asked for permission to open hyphenatesi.goatcounter.com, nobody was there to answer, and the request was refused. It wasn't retried by another route. So 18–21 Dec is unknown (not zero). Last known: 7–13 Dec 1 visit; 11–18 Dec 0 visits. No growing pages or queries can be named this week.

**Quick fix:** https://hyphenatesi.com/peelo/ — new FAQ (visible + JSON-LD) "Can I use iPhone HEIC photos?". Until now the limit only appeared in an error after a failed upload. Sources opened: caniuse.com/heic (only Safari 17+ supports it; Chrome, Edge and Firefox don't) and Apple Support 116944 (Most Compatible setting; Preview/Photos export). Not tested with a real HEIC file, in Safari or elsewhere. Sitemap lastmod bumped.

**This week's three target topics:**
1. **Tue (Peelo): "Remove the background from an iPhone HEIC photo".** Why: resellers shoot on iPhones and Peelo's file picker doesn't list HEIC, so this answers a real blocker. Cover: convert on Mac, the iPhone camera setting, sharing (Apple only says media "might" be converted), then the cutout. Be honest that Peelo doesn't convert HEIC, and that the iPhone Safari bug report is still open: don't promise a smooth iPhone run. State only what the two sources above support.
   - **Dropped Friday's idea, "Adobe Express background remover went Premium".** The Adobe thread couldn't be opened today, and a third-party review (lilachbullock.com, modified 10 Dec) still says it is on the free plan. Friday's note says Adobe is only testing this. Don't publish without an Adobe page that says so.
2. **Wed (ForeverQR): "QR code on a flyer: size, placement and testing".** Why: flyers are mentioned on six existing guides, but none is about them. Focus on print size, quiet zone, contrast, a line saying what the code opens, and a test scan of a printed proof. Source any size rule; don't repeat the real-estate sign guide.
3. **Thu (improve): post-shutdown wording and reseller links.** Link the HEIC guide from the eBay, Poshmark, Depop, Mercari and Vinted guides, and re-check the remove.bg shutdown page's credit/refund lines, which rest on Photoroom's summary.
Fri 25 Dec is Christmas: a short scan is enough; threads will be quiet.

**Checks:** site_check OK (44 pages, 40 sitemap URLs). No JS changed.

**Needs Vedant:** allow the agent to open hyphenatesi.goatcounter.com. Before posting Friday's Adobe Express reply, check the thread still says the remover is Premium. Still open: post Dec 11 threads 1–2 and Dec 18 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-22 (Tue) — New Peelo guide: iPhone HEIC photos

**Published:** https://hyphenatesi.com/peelo/remove-background-iphone-heic-photo/ — "How to remove the background from an iPhone photo (HEIC)" (~980 words incl. steps/FAQ/sources). Why HEIC won't open (browser support), then convert on a Mac (Preview / Photos export), on Windows (HEIF Image Extensions; import with Keep Originals off), or on the iPhone (Camera > Formats > Most Compatible), then the cutout. Says plainly that Peelo doesn't convert HEIC, HEIC in Safari is untested, and the iPhone Safari bug is still open (suggests a computer, or Fast mode).
- Sources opened today (stored copies via the fetch agent): Apple 116944, Apple 120267, Apple Photos export guide, Microsoft "Can't view this file type" (HEIF Image Extensions free, HEVC $0.99, Windows 10). caniuse.com/heic could not be opened today (permission timeout); the page cites Monday's check (21 Dec) and says so.
- Apple's wording on sharing/import is "might be converted"; the guide keeps the "might" and tells readers to check for .jpg.
- Linked from: homepage hub, Peelo #guides, related lists on eBay, Poshmark, Depop, Mercari and Vinted guides (Thursday's planned HEIC links are done). Sitemap lastmods updated.

**Checks:** site_check OK (45 pages, 41 sitemap URLs); sitemaps parse; CTA page (?stub=1) loads with no page errors. No JS changed.

**Metrics:** not read today (GoatCounter still not reachable from here).

**Next:** Wed — ForeverQR "QR code on a flyer: size, placement and testing" (as planned). Thu — re-check remove.bg shutdown page's credit/refund lines (HEIC links already done, so Thu has room for one more fix).

**Idea:** Peelo HEIC support (decode HEIC in the browser, e.g. a WASM decoder, or at least add image/heic to the picker on Safari 17+). Feature → needs approval. It would let the guide's CTA work directly with iPhone files.

**Needs Vedant:** nothing new. Still open: GoatCounter access, post Dec 11 and Dec 18 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-23 (Wed) — New ForeverQR guide: QR codes on flyers

**Published:** https://hyphenatesi.com/foreverqr/flyer-qr-code/ — "QR Code on a Flyer: Size, Placement & Testing" (~850 words of body text plus FAQ and sources). Covers a link that outlives the flyer, why shorter links make easier codes, a size table for handouts, flyers pinned at eye level and window/noticeboard flyers (10:1 rule, 2 cm minimum), placement (next to the call to action, a caption, a printed short address, off folds and trim edges, keep the margin), colour/paper/photocopies, a test-print checklist, and UTM counting. CTA opens the generator with type=url and the caption "Scan for details" (tested: preset applied, no page errors).
- **Own measurement (no outside source needed):** in ForeverQR at error correction M, a 24-character URL makes a code 25 modules wide and a 134-character URL with UTM tags makes one 49 modules wide.
- **Sources not re-opened today:** the fetch agent's permission prompt timed out again (PROVENANCE_REQUIRED) for Bitly, Scanova and Keyence. The page repeats only size and margin claims already published on the real-estate, packaging and church guides from those sources (2 cm minimum, about 10:1, four-module margin), the same reuse earlier guides did. Nothing new is claimed from them. Re-open them when fetching works again.
- Linked from: homepage hub, ForeverQR guide list, "More guides" on all other ForeverQR guides. Added to foreverqr/sitemap.xml (lastmod 2026-12-23).

**Checks:** site_check OK (46 pages, 42 sitemap URLs); sitemaps parse; checked at 390 px. No JS changed.

**Metrics:** not read (GoatCounter still not reachable from here).

**Next:** Thu — re-check the remove.bg shutdown page's credit/refund lines if pages can be opened; otherwise an internal-link/meta pass (e.g. link the flyer guide from real-estate, church bulletin and craft fair related lists). Fri 25 Dec — short scan only.

**Needs Vedant:** web page reads keep timing out on the permission prompt in these unattended runs (goatcounter and source sites). Allow the fetch tool or those domains for this task so runs can cite fresh sources and read metrics. Still open: post Dec 11 and Dec 18 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-24 (Thu) — Improve what exists: contextual links from the two landing pages

**Planned re-check of the remove.bg shutdown page's credit/refund lines: not done.** The fetch agent's permission prompt timed out again (PROVENANCE_REQUIRED) for remove.bg/pricing, the Photoroom article and GoatCounter. The page still labels those lines as "reported" via Photoroom, so nothing was changed.

**Updated (fallback: link/copy pass):**
- https://hyphenatesi.com/peelo/ — FAQ "Can I use iPhone HEIC photos?" now links to the HEIC guide (Mac, Windows and iPhone steps). FAQ "What happened when remove.bg shut down?" now reads as past events and links to the shutdown page (credits, plans, API); JSON-LD text matched.
- https://hyphenatesi.com/foreverqr/ — three FAQ answers now link to the matching guide: "stopped working after the free trial" → why-did-my-qr-code-stop-working; "Which file for printing" → flyer-qr-code; "Why doesn't the scanner open links" → check-qr-code-before-scanning.
- Sitemap lastmods for both landing pages → 2026-12-24.
- Found: every guide is already in every "More guides"/hub list (17–23 inbound links each), so list-style links are saturated; contextual links from the landing pages were the gap.
- Left alone: peelo/LAUNCH.md still talks about the shutdown in future tense (internal launch plan, not linked); ForeverQR FAQ line "Ours will be a one-time purchase (coming soon)" (product/pricing statement, not mine to change).

**Checks:** site_check OK (46 pages, 42 sitemap URLs); sitemaps parse. No JS changed. PRO_PRICE still "$19".

**Metrics:** not read (GoatCounter fetch timed out again).

**Next:** Fri 25 Dec — Christmas; short scan only, if fetching works. Mon — metrics + plan.

**Needs Vedant:** same blocker as yesterday — allow page reads for this scheduled task (fetch permission prompts time out with nobody there), otherwise no metrics and no fresh sources. Still open: post Dec 11 and Dec 18 threads 1–2, iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-25 (Fri) — Distribution + market scan (short, Christmas)

**Metrics:** not read. GoatCounter fetch timed out on the permission prompt again (PROVENANCE_REQUIRED). Last known: 11–18 Dec 0 visits.

**Threads (Vedant posts; nothing posted by the agent).** PRO_PRICE read from peelo/config.js today: "$19", 3 free batch photos. Threads 1–3 opened today via the fetch agent; Adobe 1654401 is a stored copy from 16 Dec. Re-check PRO_PRICE and each thread before posting.

1. **Adobe Community 1654401 (Express remover made Premium)** — still the best fit. Copy from 16 Dec: 10 replies, latest 29 Nov; staff (Rose DV, 17 Nov, marked correct answer) still says "The experiences being tested are not necessarily permanent." Use the reply drafted on 18 Dec. https://community.adobe.com/questions-329/the-background-remover-has-been-made-premium-on-the-free-version-of-adobe-express-which-means-i-have-to-start-paying-for-it-why-1654401
2. **Microsoft Tech Community, "What is the best photo background remover ai tool?"** (asked 21 Oct 2025, 8 replies, not marked solved; asker says free online tools gave poor edges and lost quality; visible reply suggests Krita + U²-Net/DeepLab masks): https://techcommunity.microsoft.com/discussions/windows10space/what-is-the-best-photo-background-remover-ai-tool/4463319
   Suggested reply: "Disclosure: I made Peelo (https://hyphenatesi.com/peelo/), so I'm biased. If you'd like the Krita/U²-Net route without the setup: Peelo runs a larger model (IS-Net) right in your browser, nothing is uploaded, and it keeps the full resolution up to 16 MP, which addresses the quality-loss part. On edges, honestly: products, people and pets with a clear outline usually come out clean; fine flyaway hair and see-through things can still need a few seconds with the erase/restore brush."
3. **Shopify Community, "How I make permeant QR Code for my Shopify website?"** (asked 19 Oct 2024, 3 replies, latest 11 Feb 2025, open; code stopped working after a few days; replies suggest Shopify's built-in QR tool and several generators, and one warns about free-period traps): https://community.shopify.com/t/how-i-make-permeant-qr-code-for-my-shopify-website/367657
   Suggested reply: "Adding for anyone who lands here from search: the code most likely pointed at the generator's own short link, which got switched off when the free period ended. A static code has your store URL inside it, so there's nothing to switch off. I made ForeverQR (https://hyphenatesi.com/foreverqr/) for exactly this, free, no account, static only; Shopify's built-in QR tool mentioned above is a good option too. Either way, scan the downloaded code and check the preview shows your own domain. More on why codes stop working: https://hyphenatesi.com/foreverqr/why-did-my-qr-code-stop-working/"
4. **Microsoft Tech Community, "Any simple way to remove background from image quickly?"** (asked 24 Sep 2025, 8 replies, marked Solved; lower priority, only if Vedant has time): https://techcommunity.microsoft.com/discussions/windows10space/any-simple-way-to-remove-background-from-image-quickly/4456511
   Suggested reply: "Late, but for anyone doing this for work with lots of images: I made Peelo (https://hyphenatesi.com/peelo/), which runs in the browser with no upload and no account. Batch mode does 3 photos free at a time; unlimited batch is a one-time $19. How-to for several photos: https://hyphenatesi.com/peelo/bulk-background-remover/"
- Skipped: Adobe 1472250 and 1220962 (closed to replies, 2023); Adobe 1219174 (Adobe Aero QR, moved, 2025); Square 770587 (closed). Adobe 1468437 was listed earlier.

**Competitor moves:**
- **remove.bg help pages now redirect to Canva:** www.remove.bg/help/a/where-are-my-credits returns HTTP 302 to canva.com/help/removebg-migrated-to-canva/. The Canva page itself could not be read (permission timeout), so its contents are unknown. Monday: try to read it; if it states credit/refund rules, it is a better source than Photoroom's summary for the shutdown page (Thursday's unfinished re-check).
- Search results for "remove.bg alternative" still all vendor listicles (cutout.pro, pixelcut, notegpt, magichour, dev.to); nothing new from the big players found today.

**Product/content ideas (ranked):**
1. **Vedant posts thread 1 and 3** — both are people who hit the exact pain (lost free remover; QR code switched off). 10 minutes total.
2. **Shutdown page source upgrade** to Canva's own migration page once it can be read (no feature needed).
3. **HEIC input in Peelo** (still the top feature idea; needs approval).

**Checks:** log-only change; site_check OK (46 pages, 42 sitemap URLs).

**Needs Vedant:** allow page reads for this scheduled task (GoatCounter and canva.com timed out again; forum pages did load today). Still open: post threads (Dec 11, Dec 18, today's 1 and 3), iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-28 (Mon) — Metrics + plan

**Metrics (GoatCounter public dashboard, read with curl, which works; only the fetch agent times out):**
- 21–27 Dec: 2 visits, both on / (homepage). 14–20 Dec: 2 visits (/peelo/remove-bg-shutting-down 1, /peelo 1). Events: none new.
- Since 19 Oct: 99 visits (95 on 13 Dec, so +4 in two weeks). Top: / 34, /peelo 14; car photo, LinkedIn headshot and remove-bg-alternative 3 each; shutdown page, Amazon white bg, /foreverqr 2 each. Events all-time: batch-open 2, upgrade-click 2. No purchases seen.
- Referrers/browsers/locations: the `load-widget?widget=N` endpoint answers but returns "Nothing to display" in the public view, so referrers are still unknown.
- Read: 24 guides published since mid-Nov haven't moved organic traffic yet (~2 visits/week). Guides are a slow, long-term bet; the threads Vedant posts are the only short-term lever. Nothing is "growing" enough to name a winning page or query.

**Quick fix (published):** https://hyphenatesi.com/ had no favicon (browsers' /favicon.ico was a 404, and Google takes the site icon from the homepage) and no social-preview tags, so a shared homepage link showed no image. Added /favicon.ico, /favicon.svg (an "H-" mark in the site's colours), /apple-touch-icon.png, and /og-image.png (1200×630, the homepage's own headline and one line per tool); plus og:type, og:site_name, og:image, twitter:card on /. The sitemap index's lastmods were stale (pages 16 Dec, Peelo 17 Dec, ForeverQR 16 Dec); they now match each child sitemap's newest entry. The homepage lastmod is today.
- Also checked: no future-tense remove.bg shutdown wording is left in any published page, and the "2026" in titles/descriptions are all real dates (1 Dec 2026), so nothing goes stale on 1 Jan.
- Tried: IndexNow ping (key file exists) — api.indexnow.org is blocked from this sandbox. Canva's remove.bg migration page — fetch timed out again.

**This week's three target topics:**
1. **Tue 29 Dec (Peelo): "Remove the background from a jewelry photo".** Why: a product-photo job with clear intent from Etsy/eBay/Depop sellers, and it isn't covered (the Etsy guide is general). It needs no outside numbers, so it doesn't depend on fetching working. Be honest: thin chains, gaps inside rings and shiny/see-through stones are where cutout models struggle, so show the erase/restore brush and the "shoot on plain light paper" tip. Don't claim results that weren't tested; if a test image is used, say what it was. Link from Etsy, eBay, Depop and make-background-transparent guides. Fallback if this is weaker than expected: "Facebook Marketplace listing photos", only if Facebook's help page can be opened.
2. **Wed 30 Dec (ForeverQR): "QR codes for an Airbnb / vacation rental".** Why: hosts print Wi-Fi cards and house-guide signs that stay up for years, which is the strongest case for codes that don't expire. Angle: a Wi-Fi code embeds the password, so it must be reprinted when the password changes (say so plainly); a URL code that points at a house-guide doc you control keeps working while you edit the doc. Link to the Wi-Fi guide instead of repeating it. Make no claims about Airbnb's rules unless an Airbnb page is opened.
3. **Thu 31 Dec (improve):** if fetching works, upgrade the shutdown page's credit/refund lines to Canva's own migration page and re-open the Bitly/Scanova/Keyence sources behind the flyer guide. Otherwise do a title/meta pass on the pages with repeat visits (car photo, LinkedIn headshot, remove-bg-alternative), checking each promise matches the page.
Fri 1 Jan is New Year's Day: a short scan is enough.

**Checks:** site_check OK (46 pages, 42 sitemap URLs); all four sitemaps parse; at 390 px the homepage has no horizontal scroll, no page errors and no 4xx; the new icon and image files serve with 200. No JS changed.

**Needs Vedant:** (1) In Search Console, glance at Pages → Indexed: if most guides are "Discovered/Crawled – currently not indexed", that explains the flat traffic and changes the plan (fewer new guides, more links and outreach). (2) Allow page reads for this task (canva.com, source sites) and api.indexnow.org if you want the agent to ping Bing for new pages. Still open: post the Dec 11, Dec 18 and Dec 25 threads (1 and 3), iPhone Peelo fix (segment.js), $9 vs $19 decision.

## 2026-12-29 (Tue) — Peelo guide: jewelry photos

**Published:** https://hyphenatesi.com/peelo/remove-background-jewelry-photo/ (target from Monday's plan: "remove background from jewelry photo").
- Angle: why jewelry is hard (thin chains, ring holes, reflections, clear stones), how to shoot it, and the Peelo settings that matter. Every Peelo-behaviour claim was checked against the code, not guessed:
  - The IS-Net mask is computed at 1024 px and applied to the full photo (segment.js `hq.size`), so cropping close before adding gives chains more pixels.
  - "Keep main subject only" (`mainSubject`) keeps the largest region plus regions ≥8% of its area and drops rows of ≥3 similar-sized blobs as text, so a small stud or a row of rings can vanish. Page tells people to untick it.
  - `fillUncertain` fills tiny enclosed holes (<0.05% of the mask), so a small ring hole can keep old background. Page says to erase with a small brush (min size 4).
  - "Plain background" keys per pixel at full resolution against the border's median colour, so it can keep thin chains on even white paper but removes pearls/silver highlights close to the backdrop.
- No external facts or sources on the page (none needed; marketplace rules are linked to our existing eBay/Amazon/Etsy guides). No test image was run, and the page claims no results.
- Internal links: new page has related links to Etsy, eBay, make-transparent, bulk; Etsy, eBay, Depop and make-transparent now link to it (Etsy's jewellery bullet links inline too). Added to /peelo/ #guides, the homepage hub, and peelo/sitemap.xml; lastmods bumped for changed pages and both sitemap indexes.

**Metrics:** not checked today (Monday's read: ~2 visits/week).

**Checks:** site_check OK (47 pages, 43 sitemap URLs); sitemaps parse. No JS changed.

**Backlog:** Wed 30 Dec ForeverQR "QR codes for an Airbnb / vacation rental" (per Monday's plan). Idea: a "gaps" or "keep small pieces" hint in the Peelo UI when mainSubject drops a region ≥0.5% of the largest (needs approval — touches segment.js logic).

**Needs Vedant:** nothing new. Still open from Monday: Search Console indexed-pages glance; allow page reads (canva.com, api.indexnow.org); post the pending threads; iPhone Peelo fix; $9 vs $19 decision.

## 2026-12-30 (Wed) — ForeverQR guide: Airbnb / vacation rental QR codes

**Published:** https://hyphenatesi.com/foreverqr/airbnb-qr-code/ — "Airbnb QR Codes: Wi-Fi, House Guide & Host Contact" (~930 words of body plus FAQ and sources). It covers three codes (Wi-Fi card, a house guide on a page the host controls, a text/call-the-host code), a table showing when each must be reprinted, what to keep off printed codes (door/lockbox codes, street-facing cards, trial short links), and size/placement. The CTA opens the generator with type=wifi and the caption "Scan for Wi-Fi".
- **Sources opened today (fetch agent worked for airbnb.com):** Airbnb Help 1255 (house manual: "Only guests with a confirmed reservation can access your manual"; edited under Listing editor > Arrival guide), Airbnb Help 1926 (detailed check-in instructions shown "48 hours before check-in"), and the Airbnb Resource Center house-manual article (stored copy 25 Oct: "Include the wifi password first", laminated sign). The page makes no other Airbnb claims.
- **Not re-opened:** Bitly/Scanova (permission timeout again). The page repeats only the 2 cm minimum and the 10:1 rule already published on other guides from those sources.
- **Checked against code:** the printable sign is 6×8 in with a ~4.3 in code (app.js SIGN_*), the sign's second line shows "Network: <ssid>" for Wi-Fi, and the SMS type has a prefilled-message field (?type=sms preset tested: no page errors).
- **Internal links:** homepage hub, ForeverQR guide list, "More guides" on all 17 other ForeverQR guides, Wi-Fi guide related list. The new page's own More guides list also includes the flyer guide. Sitemap: new URL plus lastmods for /foreverqr/, the Wi-Fi guide, /, and both sitemap indexes.

**Checks:** site_check OK (48 pages, 44 sitemap URLs); sitemaps parse; no horizontal scroll at 390 px. No JS changed.

**Metrics:** not read today (Monday: ~2 visits/week).

**Next:** Thu 31 Dec: fetching airbnb.com worked today, so try canva.com's remove.bg migration page for the shutdown page's credit/refund lines; fallback is the title/meta pass from Monday's plan. Fri 1 Jan: short scan.
**Idea:** an "Airbnb host kit" preset (Wi-Fi + house guide + SMS codes on one printable sheet). This is a feature, so it needs approval.

**Needs Vedant:** nothing new. Still open: Search Console indexed-pages glance; allow page reads for bitly.com/scanova.io/canva.com; post the pending threads; iPhone Peelo fix; $9 vs $19 decision.

## 2026-12-31 (Thu) — Improve what exists: related-guide links + title/meta audit

**Planned source upgrade for the shutdown page (Canva's remove.bg migration page): not done.** The fetch agent's permission prompt timed out again (PROVENANCE_REQUIRED). The shutdown page still labels credit/refund lines as "reported" via Photoroom; unchanged.

**Fallback 1: title/meta audit of all 44 indexable pages.** Every title is ≤60 and every description ≤155 characters (counted as characters, not bytes). For the three pages with repeat visits (car photo, LinkedIn headshot, remove-bg-alternative), each promise in the description is delivered on the page (windows/shadows/plates; square/400×400+; Peelo/Canva/Photoroom comparison). Nothing worth rewriting; changing working titles on pages that are just starting to get visits would be churn. All 7 pages that show "$19" match PRO_PRICE "$19" in peelo/config.js.

**Fallback 2: closed related-guide gaps (published):**
- QR code on a flyer is now in the Related guides of https://hyphenatesi.com/foreverqr/craft-fair-qr-code/, /church-bulletin-qr-code/, /real-estate-sign-qr-code/ and /event-check-in-qr-code/ (the to-do from 23 Dec).
- https://hyphenatesi.com/peelo/remove-background-shopify-product-photos/ → jewelry guide; https://hyphenatesi.com/peelo/linkedin-headshot-background/ → iPhone HEIC guide (edited tools/peelo-guides/related.py and regenerated; only those two pages changed).
- Sitemap lastmods for the 6 pages and both child sitemaps in the index → 2026-12-31.

**Checks:** site_check OK (48 pages, 44 sitemap URLs); all four sitemaps parse; changed pages 200 with no horizontal scroll at 390 px. No JS changed.

**Metrics:** not read today (Monday: ~2 visits/week).

**Next:** Fri 1 Jan (New Year's Day): short scan. Mon 4 Jan: metrics + plan. If reads keep timing out, take the remove.bg/Canva source upgrade off the list.

**Needs Vedant:** nothing new. Still open: Search Console indexed-pages glance; allow page reads for canva.com/bitly.com/scanova.io (the fetch agent's permission prompt can't be answered in unattended runs); post the pending threads; iPhone Peelo fix; $9 vs $19 decision.

## 2027-01-01 (Fri) — Distribution + market scan (short, New Year's Day)

**Metrics (GoatCounter public dashboard via curl):** 28–31 Dec: 2 visits (/foreverqr 1, / 1). No new events. Flat, as Monday's read said.

**Threads (Vedant posts; nothing posted by the agent).** All opened today via the fetch agent (1–3 live; 4–5 stored copies from Oct/Dec 2026, so re-check reply counts before posting). PRO_PRICE in peelo/config.js today: "$19"; re-check before posting.

1. **Microsoft Tech Community, "What is the best image background remover app for PC?"** (asked 22 Sep 2026, 10 replies, not solved; wants "clean results without complicated steps", accurate edges, no quality loss; replies are mostly rembg/U²-Net CLI and some undisclosed app plugs): https://techcommunity.microsoft.com/discussions/windows10space/what-is-the-best-image-background-remover-app-for-pc/4558951
   Suggested reply: "Disclosure: I made this one. If you want rembg-style results without installing Python: Peelo (https://hyphenatesi.com/peelo/) runs an IS-Net model in your browser, nothing is uploaded, no account, and it keeps full resolution up to 16 MP. Clear subjects (products, people, pets) usually come out clean; fine flyaway hair or glass can need a few seconds with the erase/restore brush."
2. **Microsoft Tech Community, "How to easily delete background from image on a Windows PC?"** (asked 20 Sep 2026, 9 replies, latest 23 Sep, not solved; wants it "without spending too much time on manual editing"): https://techcommunity.microsoft.com/discussions/windows10space/how-to-easily-delete-background-from-image-on-a-windows-pc/4558321
   Suggested reply: "Paint's built-in remover (mentioned above) is the quickest if it's good enough for your photo. If edges come out rough: I made Peelo (https://hyphenatesi.com/peelo/), free in the browser, no upload or signup; drop the photo in, download a transparent PNG or a JPG on white. For several photos at once, batch mode does 3 free: https://hyphenatesi.com/peelo/bulk-background-remover/"
3. **Adobe Community, "Issue: Dynamic QR code tracking is gone"** (asked 26 Oct 2026, 46 replies, "Acknowledged", not solved; Manage QR Codes vanished from Express. Pinned staff reply: it was an experimental beta, no date or commitment; existing dynamic codes still redirect; destination changes by private message): https://community.adobe.com/bug-reports-328/issue-dynamic-qr-code-tracking-is-gone-1653146
   Suggested reply: "For anyone printing new material while this is unresolved: a static QR code has your URL inside it, so it doesn't depend on any dashboard or beta staying around. The trade-off is you can't change the destination or track scans, so point it at a page you control (your own site or a doc) and update that page instead. I made ForeverQR (https://hyphenatesi.com/foreverqr/) for this, free and no account; any static generator works, just scan the download and check it shows your own URL, not a short link. Your existing Express codes still redirect per the pinned reply, so no need to reprint those yet."
4. **Adobe Community, Firefly QR code "worked then but doesn't work now"** (asked 6 Mar 2026, 2 replies, open; "a lot of material has been printed with the code"; no resolution posted): https://community.adobe.com/bug-reports-403/i-created-a-qr-code-in-firefly-a-few-weeks-ago-which-worked-then-but-doesn-t-work-now-1552686
   Suggested reply: "Late, but for anyone landing here: first check what the code actually contains. Scan it with a phone camera and look at the preview: if it's your own URL and that page changed (like the Instagram handle case above), fix the page; if it's a redirect/short link, the service behind it is the problem. For the reprint, a static code with your URL inside can't be switched off. I made ForeverQR (https://hyphenatesi.com/foreverqr/), free; walkthrough: https://hyphenatesi.com/foreverqr/why-did-my-qr-code-stop-working/"
5. **Microsoft Tech Community, "How do I remove white background from image without quality loss?"** (asked 4 Aug 2026, 10 replies, marked Solved; lower priority): https://techcommunity.microsoft.com/discussions/windows10space/how-do-i-remove-white-background-from-image-without-quality-loss/4543815
   Suggested reply: "Adding one for later readers, disclosure, I made it: Peelo (https://hyphenatesi.com/peelo/) has a 'Plain background' mode for photos on an even white backdrop; it keys at full resolution, so edges stay crisp, and it runs in the browser without uploading. Highlights very close to white can drop out, so check and restore with the brush."
- Skipped: Adobe 1469246 (Mar 2025, about SVG download; old). All "remove.bg alternative" search results are still vendor listicles; no new Reddit threads surfaced (search can't filter to reddit reliably; allowed_domains got a proxy 400 today).

**Competitor moves:**
- Adobe Express dynamic QR: staff say Manage QR Codes was an experimental beta with no return date (thread 3). This supports the "static codes don't depend on a dashboard" angle; a ForeverQR guide on "Adobe Express QR code management gone" could be a Wednesday topic (only claims from the thread's staff reply).
- remove.bg: SERPs are saturated with "remove.bg has shut down" listicles (lassocut, aitoolspolice, imagic-ai, techyorker, laptop251…). Competing there with more pages is low value; Peelo's shutdown page is enough.

**Product/content ideas (ranked):**
1. **Vedant posts threads 1 and 3** (10 minutes; both fresh-ish and unsolved).
2. **ForeverQR guide: "Adobe Express QR code management disappeared — what to do"** (Wed 6 Jan candidate; source: the Adobe thread's pinned staff reply).
3. **HEIC input in Peelo** (still the top feature idea; needs approval).

**Checks:** log-only change; site_check run before push.

**Next:** Mon 4 Jan — metrics + plan (consider idea 2 as the Wednesday topic).

**Needs Vedant:** nothing new. Still open: Search Console indexed-pages glance; post pending threads; iPhone Peelo fix (segment.js); $9 vs $19 decision.
