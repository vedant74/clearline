NEW_PAGES = [
dict(
slug="remove-bg-shutting-down",
title="remove.bg Shut Down on Dec 1, 2026: What to Use Now",
og_title="remove.bg's website closed on 1 Dec 2026. What to use now",
description="remove.bg's standalone website closed on 1 December 2026 and moved to Canva. Free ways to remove backgrounds now, and what happened to credits.",
crumb="remove.bg shut down",
h1="remove.bg shut down on 1 December 2026: what to use now",
lede="remove.bg's own pricing page said the standalone website would no longer be available from <strong>1 December 2026 at 9:00am CET</strong>, and that background removal was moving to Canva. Here's what that means for credits and invoices, and what you can use now.",
cta=dict(href="", label="Try a free remove.bg replacement", note="Peelo: full-resolution cutouts, no account, nothing uploaded."),
body="""
<h2>What we actually know</h2>
<p>remove.bg's pricing page said the standalone remove.bg website would no longer be available from 1 December 2026 at 9:00am CET, and that background removal was moving into Canva.</p>
<p>Photoroom's write-up of the shutdown (29 October 2026), which cites remove.bg's FAQ, adds the account details. We couldn't open that FAQ ourselves, so treat these as reported:</p>
<ul>
<li><strong>Unused pay-as-you-go credits expired on 1 December.</strong></li>
<li><strong>Subscriptions ended on 1 December.</strong> Annual plans get a pro-rata refund for unused time, to the original payment method. Monthly renewals on or after 1 November were free.</li>
<li><strong>Invoices and usage reports can't be downloaded after the shutdown.</strong></li>
<li><strong>The self-serve API stopped at the same time,</strong> and API access moves to Leonardo.ai (also owned by Canva). The Photoshop plugin and other integrations were discontinued too.</li>
</ul>
<p>Plenty of articles go further and predict what Canva will charge or which features disappear. That isn't confirmed, so we've left it out.</p>

<h2>If you used remove.bg: a short checklist</h2>
<ul>
<li><strong>Look for invoices you already have.</strong> Check your email for remove.bg receipts; per Photoroom's summary, they can't be downloaded from the site any more. Contact remove.bg or Canva support if you need one for your accounting.</li>
<li><strong>Annual plan?</strong> Watch for the pro-rata refund to your original payment method, as reported above, and contact support if it doesn't arrive.</li>
<li><strong>Fix your automations.</strong> If a plugin, script, Zapier step or shop integration called remove.bg, it will now fail. Find it and switch it to a new provider.</li>
<li><strong>Pick your replacement and test it on your hardest photo.</strong> Hair, glass and product shots with text on the packaging show differences between tools fast.</li>
</ul>

<h2>Where to go next</h2>
<p>It depends on how you used remove.bg:</p>
<ul>
<li><strong>You already pay for Canva:</strong> Canva's Background Remover is the official destination and is included with paid Canva plans. On a free account, see <a href="../canva-background-remover-free-alternative/">what Canva gives you free</a>.</li>
<li><strong>You want something free with no account:</strong> an in-browser tool like <a href="../">Peelo</a> removes backgrounds at your photo's full resolution, with no signup, credits or watermark. Your photo is processed on your device and never uploaded.</li>
<li><strong>You process batches of product photos:</strong> look for batch support and check the price per photo. Peelo's batch mode is free for 3 photos at a time, and Batch Pro handles up to 200 per run for a one-time $19, with no subscription.</li>
<li><strong>You sell on eBay, Poshmark, Mercari, Depop or other marketplaces:</strong> the platform's rules matter more than the tool. We've written up <a href="../ebay-white-background-photos/">white background eBay photos</a>, <a href="../poshmark-cover-photo-background/">Poshmark's new 3:4 cover photos</a>, <a href="../mercari-listing-photos-background/">Mercari listing photos</a> (where a blurred background may beat white), <a href="../depop-photo-background/">square Depop photos</a> and <a href="../white-background-amazon-product-photo/">Amazon main images</a>.</li>
<li><strong>You used the API:</strong> you'll need another API provider (remove.bg points API users to Leonardo.ai, per Photoroom's summary). Peelo is a browser tool and doesn't offer an API.</li>
</ul>
<p>For a side-by-side table of the main options, see our <a href="../remove-bg-alternative/">remove.bg alternative comparison</a>.</p>

<h2>Why we built Peelo</h2>
<p>Peelo runs an open-source AI model (IS-Net, Apache-2.0) inside your browser, so there's no server receiving your photos and no reason to charge per image. It also automatically removes leftover background text and specks, a common problem with background removers when there's a sign or poster behind your subject. It's honest about its limits: very fine hair, glass and crowded scenes are the hardest cases for any remover, and Peelo includes an erase and restore brush for those.</p>
""",
steps_title="Replace remove.bg with Peelo in two minutes",
steps=[
"<strong>Open <a href=\"../\">Peelo</a></strong> and drop in a photo you'd normally send to remove.bg. The first run downloads the AI model once (about 91 MB); after that it loads from your browser cache.",
"<strong>Check the result</strong> with the before/after slider. If anything's off, switch to <em>Refine edges</em> and use Erase or Restore.",
"<strong>Pick your output:</strong> transparent PNG, or JPG on white, any colour, a blurred background or your own image. <em>Marketplace photo</em> makes a white, square, centred product shot.",
"<strong>Download.</strong> The file keeps your original resolution (up to 16 megapixels).",
"<strong>Got a folder of photos?</strong> Use the <a href=\"../#batch\">Batch</a> tab: one set of settings, one ZIP out.",
],
faqs=[
("When did remove.bg shut down?", "remove.bg's pricing page said the standalone website would no longer be available from 1 December 2026 at 9:00am CET, and that background removal was moving to Canva."),
("What happened to my remove.bg credits or subscription?", "According to Photoroom's summary of remove.bg's FAQ, unused pay-as-you-go credits expired on 1 December 2026, subscriptions ended that day, and annual plans get a pro-rata refund for unused time. Contact remove.bg or Canva support about anything missing."),
("Will I need a Canva account?", "To use Canva's background remover, yes. Canva's help centre says its Background Remover is included with paid plans, and its feature page mentions a limited number of free downloads. Independent tools like Peelo need no account."),
("Is there a free remove.bg replacement with no signup?", "Yes. Peelo is free for single photos at full resolution, with no account, credits or watermark, and processes images in your browser without uploading them."),
("Can I still remove backgrounds in bulk?", "Yes. Peelo's batch mode handles 3 photos at a time for free, or up to 200 per run with Batch Pro for a one-time $19."),
],
sources=[
("remove.bg pricing page (shutdown notice)", "https://www.remove.bg/pricing", "“The standalone website will no longer be available from 1 December 2026 at 9:00am CET.”"),
("Photoroom: remove.bg shutting down (29 Oct 2026)", "https://www.photoroom.com/blog/remove-bg-shutting-down", "competitor's summary of remove.bg's FAQ: credits expire 1 Dec, subscriptions end with refunds, API moves to Leonardo.ai, invoices not downloadable afterwards"),
("Canva Help: Remove photo and video backgrounds", "https://www.canva.com/help/background-remover/", "available with paid plans; photos above 10MP downscaled to 10MP"),
("Canva: Background Remover feature page", "https://www.canva.com/features/background-remover/", "“a limited number of free high-resolution downloads”"),
],
checked="19 November 2026 (remove.bg's own pricing page: 29 October 2026; Canva: 15 December 2026)",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="bulk-background-remover",
title="Bulk Background Remover: Many Photos at Once, No Upload",
og_title="Remove the background from a whole folder of photos at once",
description="Remove backgrounds from many images at once: one set of settings, one ZIP, original filenames. 3 photos free; up to 200 per run for $19 once. No upload.",
crumb="Bulk background remover",
h1="Bulk background remover: a whole folder of photos at once",
lede="Doing product photos one by one gets old fast. Peelo's batch mode takes a set of photos, applies the same settings to every one, and gives you a single ZIP with your original filenames. It runs in your browser, so nothing is uploaded.",
cta=dict(href="#batch", label="Open batch mode", note="3 photos free at a time. Batch Pro: up to 200 per run, $19 once."),
body="""
<h2>What batch mode does</h2>
<ul>
<li><strong>One set of settings for every photo:</strong> transparent, white, any colour or a blurred background; PNG or JPG; an optional maximum size.</li>
<li><strong>Marketplace squares:</strong> tick one box to get white, square, centred product shots, which is what Amazon, Etsy and Shopify listings usually want.</li>
<li><strong>One ZIP at the end,</strong> with each file named after your original plus a suffix, so it's easy to match results to products.</li>
<li><strong>Automatic clean-up:</strong> leftover background text and specks are removed for you, which matters when shelves, signs or price tags are in the shot.</li>
<li><strong>No upload:</strong> every photo is processed on your device. That's useful for unreleased products, client work or anything under NDA.</li>
</ul>

<h2>Free vs Batch Pro</h2>
<div class="table-wrap">
<table class="compare-table">
<thead><tr><th></th><th>Free</th><th>Batch Pro</th></tr></thead>
<tbody>
<tr><th>Photos per run</th><td>3</td><td>Up to 200</td></tr>
<tr><th>Price</th><td>$0</td><td>$19 once, no subscription</td></tr>
<tr><th>Full resolution</th><td>Yes</td><td>Yes</td></tr>
<tr><th>Watermark</th><td>None</td><td>None</td></tr>
<tr><th>Photos uploaded?</th><td>No</td><td>No</td></tr>
</tbody>
</table>
</div>
<p>Single photos in the main tool are always free at full resolution. Batch Pro is for when you have a catalogue to get through.</p>

<h2>How long does a batch take?</h2>
<p>Each photo is processed on your own computer, so speed depends on your device. With a graphics chip the browser can use (WebGPU), photos typically take a few seconds each; on processor-only devices, expect longer per photo. A batch of 100 can take anywhere from a few minutes to about 20 on slower machines. Keep the tab open while it runs. You can pause and resume.</p>

<h2>Getting consistent results across a catalogue</h2>
<ul>
<li><strong>Shoot on a plain background</strong> with even light. Any remover does better when the subject clearly stands out.</li>
<li><strong>Keep the product a similar size in frame</strong> across shots. With <em>Marketplace square</em> on, Peelo centres each product at the same fill.</li>
<li><strong>Spot-check a few results</strong> before uploading the lot. For the odd hard photo (glass, fine hair), open it in the single-photo tool and touch it up with the Erase and Restore brush.</li>
</ul>
""",
steps_title="How to remove backgrounds in bulk",
steps=[
"<strong>Open the <a href=\"../#batch\">Batch</a> tab</strong> in Peelo.",
"<strong>Drop in your photos</strong>, or choose a folder's worth with the file picker.",
"<strong>Choose settings once:</strong> background (transparent, white or colour), Marketplace square on or off, PNG or JPG, and maximum size.",
"<strong>Run the batch.</strong> The first run downloads the AI model once (about 91 MB). Keep the tab open; you'll see progress for each photo.",
"<strong>Download the ZIP</strong> with all results, named after your original files.",
],
faqs=[
("How many photos can I process at once?", "3 per run for free, or up to 200 per run with Batch Pro."),
("Is Batch Pro a subscription?", "No. It's a one-time $19 payment, processed by Stripe. It unlocks in the browser you buy it in, and there's a 14-day refund if it doesn't work for you."),
("Are my photos uploaded?", "No. Peelo runs the AI model in your browser, so photos stay on your device during the whole batch."),
("Do results keep full resolution?", "Yes, up to 16 megapixels per photo, unless you set a smaller maximum size."),
("Can I use it for Amazon, Etsy or Shopify listings?", "Yes. Use a white background with Marketplace square on for centred, square product photos, then check your marketplace's current image rules before uploading."),
],
checked="29 October 2026",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="make-background-transparent",
title="Make an Image Background Transparent (Free PNG, No Upload)",
og_title="Make any image background transparent, free, in your browser",
description="Make an image's background transparent and download a full-resolution PNG. Free, no signup, no watermark, and your image never leaves your device.",
crumb="Make background transparent",
h1="Make an image background transparent",
lede="A transparent background means everything around your subject is see-through, so you can put it on any colour, slide or design. Here's how to do it for free in your browser, plus which format to save in so the transparency doesn't vanish.",
cta=dict(href="", label="Make a background transparent", note="Free, full resolution, no account. Your image stays on your device."),
body="""
<h2>Which method to use</h2>
<p>Peelo has two ways to remove a background. Picking the right one is the biggest quality win:</p>
<ul>
<li><strong>AI subject (default):</strong> for photos of people, products, pets, cars and food. The AI finds the main subject and removes everything else, including leftover background text and specks.</li>
<li><strong>Plain background:</strong> for logos, icons, signatures, scans and screenshots on a flat white or solid colour. It removes that colour directly, which keeps sharp edges on flat artwork. See our guide to <a href="../remove-white-background/">removing a white background</a>.</li>
</ul>

<h2>Save as PNG, not JPG</h2>
<p>Only some formats can store transparency. <strong>PNG</strong> keeps it and is what Peelo gives you for transparent cutouts. <strong>JPG can't store transparency</strong>: if you save a cutout as JPG, the see-through area turns into a solid colour (Peelo lets you pick which). WebP and GIF also support transparency, but PNG works almost everywhere: Google Slides, PowerPoint, Canva, Figma, Word and most websites.</p>

<h2>Why does my transparent image show a white or black background?</h2>
<ul>
<li><strong>The viewer is drawing a background behind it.</strong> Many image viewers and chat apps show transparency as white or black. Open it in a slide or design tool to check.</li>
<li><strong>It was converted to JPG</strong> somewhere along the way, for example by a messaging app that compresses images. Send it as a file or document instead.</li>
<li><strong>The checkerboard is part of the image.</strong> Some sites let you download a "transparent" image that actually has a grey-and-white checkerboard baked in. Peelo's PNGs contain real transparency.</li>
</ul>

<h2>Tips for clean edges</h2>
<ul>
<li>Use <em>Edge softness</em> to go from crisp (products, logos) to soft (hair, fur).</li>
<li>Switch to <em>Refine edges</em> and brush with Erase or Restore to fix any spot the AI got wrong.</li>
<li>Start from the largest version of the image you have. Peelo keeps your original resolution, up to 16 megapixels.</li>
</ul>
""",
steps_title="How to make a background transparent",
steps=[
"<strong>Open <a href=\"../\">Peelo</a></strong> and drop in your image, choose it with the file picker, or paste it.",
"<strong>Pick the method:</strong> AI subject for photos, Plain background for logos and flat graphics.",
"<strong>Keep the background on Transparent</strong> (the default) and check the edges with the before/after slider.",
"<strong>Fix any spots</strong> in <em>Refine edges</em> with Erase or Restore.",
"<strong>Download PNG.</strong> The transparency is preserved at full resolution.",
],
faqs=[
("Is it free?", "Yes. Transparent PNG downloads are free at full resolution, with no account, credits or watermark."),
("Does my image get uploaded?", "No. The AI model runs in your browser, so the image never leaves your device."),
("Why is my transparent PNG showing a white background?", "Usually the app you're viewing it in draws white behind transparent areas, or the image was converted to JPG when it was sent. Open it in a design or slide tool to check."),
("Can I make a transparent background on my phone?", "Yes. Peelo works in mobile browsers. Very large photos may be scaled to 16 megapixels so the browser doesn't run out of memory."),
("Which is better for logos: AI or Plain background?", "Plain background, if the logo sits on a flat white or solid colour. It keeps sharp edges and small details that subject-detection AI can smooth over."),
],
checked="29 October 2026",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="remove-white-background",
title="Remove a White Background From an Image (Free PNG)",
og_title="Remove the white background from a logo, scan or image, free",
description="Remove a white background from a logo, signature, scan or product photo and get a transparent PNG. Free, no signup, nothing uploaded.",
crumb="Remove white background",
h1="Remove a white background from an image",
lede="A white background is the most common one people want gone: logos saved as JPG, scanned signatures, screenshots, product shots on white. Peelo has a method built for exactly this, so you get crisp, transparent edges without the white halo.",
cta=dict(href="?preset=logo", label="Remove a white background", note="Opens Peelo set to Plain background with a transparent result."),
body="""
<h2>Two cases, two methods</h2>
<ul>
<li><strong>Flat white behind flat artwork</strong> (a logo, icon, signature, scan or diagram): use <strong>Plain background</strong>. It removes the white directly, pixel by pixel, which keeps thin lines and small text intact. The link above opens Peelo with this already selected.</li>
<li><strong>A photo on a white backdrop</strong> (a product shot, a person against a white wall): use <strong>AI subject</strong>. Real photos have shadows and gradients that aren't pure white, and the AI separates the subject from them better.</li>
</ul>

<h2>Getting rid of the white halo</h2>
<p>The thin white outline you sometimes see around a cutout comes from edge pixels that are part subject, part white. To clean it up:</p>
<ul>
<li>In Plain background mode, raise <em>Edge softness</em> slightly so edge pixels fade out instead of keeping a white fringe.</li>
<li>If your design has a dark background, test the PNG on dark. Halos are invisible on white and obvious on black.</li>
<li>Start from the highest-resolution original you have; JPG compression adds speckles around edges.</li>
</ul>

<h2>When white is part of your subject</h2>
<p>If the logo or product itself has white areas (white text inside a dark badge, a white mug), Plain background can make those see-through too. Two fixes:</p>
<ul>
<li>Switch to <strong>AI subject</strong>, which keeps the whole object as long as it's clearly separate from the background.</li>
<li>Or stay in Plain background and use <em>Refine edges → Restore</em> to paint the white parts back in.</li>
</ul>
""",
steps_title="How to remove a white background",
steps=[
"<strong>Open <a href=\"../?preset=logo\">Peelo with Plain background</a></strong>, or open Peelo and choose <em>Plain background</em> under Cut-out method.",
"<strong>Drop in your image.</strong> Peelo detects the background colour from the edges, usually white.",
"<strong>Adjust Edge softness</strong> until the edges look clean, with no white fringe.",
"<strong>Restore anything</strong> that should stay white using <em>Refine edges → Restore</em>.",
"<strong>Download PNG</strong> to keep the transparency.",
],
faqs=[
("What's the best way to remove a white background from a logo?", "Use the Plain background method. It removes flat white directly and keeps sharp edges and small text, which subject-detection AI can soften."),
("Why does my logo have a white outline after removing the background?", "Edge pixels are a mix of logo colour and white. Raise Edge softness a little and check the result on a dark background."),
("Can it remove off-white or grey backgrounds?", "Yes. Plain background removes whatever solid colour is around the edges, not just pure white. For photos with shadows or gradients, use AI subject instead."),
("Is it free and private?", "Yes. It's free at full resolution with no account, and the image is processed in your browser without being uploaded."),
],
checked="29 October 2026",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="ebay-white-background-photos",
title="eBay White Background Photos Without an App | Peelo",
og_title="White background eBay listing photos, free, no app needed",
description="Make clean white-background eBay listing photos in your browser: 1600 px squares, no text or borders, no app or signup. Your photos stay on your device.",
crumb="eBay white background",
h1="White background eBay photos, without installing an app",
lede="eBay recommends a plain white background and has its own background tool in the listing flow. That works well on a phone. If you prepare photos on a computer, sell the same item on several sites, or want to fix edges by hand, here's how to make clean white-background eBay photos in your browser, free.",
cta=dict(href="?preset=marketplace", label="Open in Marketplace photo mode", note="White background, square canvas, product centred at 85% fill. Nothing is uploaded."),
body="""
<h2>What eBay asks for</h2>
<p>eBay's photo rules are looser than Amazon's, but a few are firm. From eBay's own help pages:</p>
<ul>
<li><strong>At least 500 pixels on the longest side.</strong> Every listing needs at least one photo that size. eBay recommends about <strong>1600 × 1600 pixels</strong>, which gives buyers a sharp zoom.</li>
<li><strong>Up to 24 photos per listing,</strong> each up to 12 MB. JPEG, PNG, WebP, HEIC and several other formats are accepted.</li>
<li><strong>No added borders, text, logos or watermarks.</strong> eBay's picture policy doesn't allow them, and says they can affect where your listing shows up in search.</li>
<li><strong>White is recommended, not required.</strong> eBay calls white backgrounds "generally best", but suggests a darker background can work better for shiny items like jewellery.</li>
</ul>

<h2>eBay's own tool or Peelo?</h2>
<p>Be practical about this. If you shoot and list from your phone in the eBay app, eBay's built-in background tool is the quickest route: it replaces the background with white (or a studio or AI scene) right inside the listing. eBay's help pages describe the same option in the website's listing tool too.</p>
<p>Peelo is more useful when:</p>
<ul>
<li><strong>You crosslist.</strong> Peelo gives you a file on your device, so the same white-background photo can go to eBay, Poshmark, Mercari, Depop, Vinted or your own shop.</li>
<li><strong>You want to fix edges yourself.</strong> Straps, buckles, laces and chain links sometimes get clipped by any automatic remover. Peelo's <em>Refine edges</em> brush lets you restore them or erase leftover background.</li>
<li><strong>You have a pile of photos.</strong> <a href="../bulk-background-remover/">Batch mode</a> applies the same settings to many photos and can resize them all to 1600 px.</li>
<li><strong>You'd rather not install another app or create an account.</strong> Peelo runs in the browser, on a computer or a phone, and photos aren't uploaded.</li>
</ul>

<h2>Getting to 1600 pixels</h2>
<p>Peelo never upscales. In Marketplace photo mode it builds a square around the cut-out product from your original pixels, so the output size depends on how big the item is in your photo. For a 1600 px square at 85% fill, the item needs to span about 1360 px in the original. Most phone cameras manage that easily if you fill the frame when you shoot. The tool shows the output size before you download, so you can check.</p>
<p>Larger is fine too: eBay accepts files up to 12 MB. If you'd rather cap every photo at 1600 px for smaller files, Batch mode has a <em>Max size</em> setting with a 1600 px option. It only shrinks larger photos; it never enlarges small ones.</p>

<h2>Shiny, white and see-through items</h2>
<ul>
<li><strong>Jewellery and chrome:</strong> following eBay's own tip, try a black background (one of the colour swatches) or a dark grey custom colour instead of white.</li>
<li><strong>White items on white:</strong> shoot on a darker or coloured backdrop so the AI can tell the item from the background, then put it on white in Peelo.</li>
<li><strong>Glass and clear plastic:</strong> these are hard for every background remover. Check the edges closely and use Restore where parts went missing.</li>
</ul>

<h2>Keep the photos honest</h2>
<p>A clean background makes a listing look better, but buyers still need to see what they're getting. Don't erase scratches, stains or wear marks along with the background, and keep at least one photo that shows any flaws clearly. Close-ups of labels, tags and damage usually don't need background removal at all.</p>
""",
steps_title="How to make an eBay photo with a white background",
steps=[
"<strong>Open <a href=\"../?preset=marketplace\">Peelo in Marketplace photo mode</a>.</strong> It sets a white background, a square canvas and 85% fill.",
"<strong>Add your photo</strong> by dropping it in, choosing it or pasting it. The first run downloads the AI model once (about 91 MB); after that it loads from your browser's cache.",
"<strong>Check the edges</strong> with the before/after slider. If a strap or handle is missing, use <em>Refine edges → Restore</em>. Paint over leftover background with <em>Erase</em>.",
"<strong>Check the size</strong> shown under the download buttons. Aim for about 1600 px; at least 500 px is required.",
"<strong>Download JPG</strong> and add it as the first photo in your eBay listing.",
],
faqs=[
("Does eBay require a white background?", "No. eBay says white backgrounds are generally best and a plain white background is a safe choice, but it isn't required. For shiny items like jewellery, eBay suggests a darker background may work better."),
("What size should eBay listing photos be?", "At least 500 pixels on the longest side, and eBay recommends about 1600 × 1600 pixels. Files can be up to 12 MB each, and you can add up to 24 photos per listing."),
("Doesn't eBay already have a background remover?", "Yes. eBay has a background tool in its app and listing tool that can swap the background for white. Peelo is an alternative when you want a file you can reuse on other sites, want to fix edges by hand, or want to process many photos at once."),
("Will Peelo add a watermark?", "No. Peelo never adds watermarks, text or borders, which eBay's picture policy doesn't allow anyway."),
("Can I do a whole batch of eBay photos at once?", "Yes. Batch mode handles 3 photos at a time for free with the same settings for each, including white background, Marketplace square and a 1600 px size cap. Batch Pro, a one-time purchase, handles up to 200 per run."),
],
sources=[
("eBay Help: Picture policy", "https://www.ebay.com/help/policies/listing-policies/picture-policy?id=4370", "“Photos must be at least 500 pixels on the longest side”; no added borders, text or watermarks"),
("eBay Help: Adding pictures to your listings", "https://www.ebay.com/help/selling/listings/adding-pictures-listings?id=4148", "about 1600 × 1600 recommended; up to 24 pictures, 12 MB each; “White backgrounds are generally best”"),
("eBay Seller Center: Take great photos", "https://www.ebay.com/sellercenter/listings/photo-tips", "“A plain white background is always a safe choice”; background removal tool in the eBay app"),
],
checked="10 November 2026",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="poshmark-cover-photo-background",
title="Poshmark Cover Photo Background Remover, Free | Peelo",
og_title="Clean Poshmark cover photos in the new 3:4 portrait format",
description="Clean, bright Poshmark cover photos in the 3:4 portrait format: remove a messy background in your browser, free, no app or signup. Nothing is uploaded.",
crumb="Poshmark cover photos",
h1="Clean Poshmark cover photos, in the new portrait format",
lede="Your cover photo is the only thing shoppers see in the feed before they tap. Poshmark now shows it as a 3:4 portrait, not a square, and asks for clean, uncluttered backgrounds. Here's how to get there when your backdrop is a busy bedroom, and when you're better off not editing at all.",
cta=dict(href="?bg=white&format=original", label="Open Peelo with a white background", note="Keeps your photo's own shape, so a portrait phone photo stays 3:4. Nothing is uploaded."),
body="""
<h2>What Poshmark shows now</h2>
<ul>
<li><strong>Portrait, not square.</strong> In March 2026 Poshmark announced that listing photos appear in a 3:4 portrait format across the site, and that cover photos "now display in portrait (3:4) instead of square (1:1)". It says it's rolling the change out gradually, so the app and desktop may differ for a while.</li>
<li><strong>Old square photos are kept.</strong> Existing listings need no action: the originals are preserved, and Poshmark frames them into portrait view in search and feeds, which "may slightly adjust" square photos.</li>
<li><strong>Up to 16 photos</strong> per listing, according to Poshmark's listing guide. The first one is the cover photo.</li>
<li><strong>Clean backgrounds and good light.</strong> Poshmark's tips: keep backgrounds "clean and uncluttered", use bright, even lighting, and leave a little space around the edges. Its older photography guide suggests a white or simple background, such as a plain white sheet or poster board.</li>
</ul>
<p>Poshmark doesn't publish a required pixel size, so a normal photo from your phone is fine.</p>

<h2>First, try not to need a background remover</h2>
<p>A white sheet or poster board by a window often gives a better result than any editing: true colours, natural shadows and nothing for software to get wrong. If you can shoot that way, do. Background removal earns its place when you can't control the backdrop (a patterned bedspread, a cluttered closet, a dark hallway), when you want every cover in your closet to match, or when you're fixing photos you've already taken.</p>

<h2>Keep the 3:4 shape</h2>
<p>Peelo doesn't have a 3:4 canvas option. It doesn't need one if you shoot in portrait: Poshmark notes that phone cameras already default to 3:4 in portrait, and Peelo's <em>Original size</em> framing keeps your photo's exact shape and resolution. So:</p>
<ul>
<li><strong>Hold the phone upright</strong> and leave some room around the item, as Poshmark suggests. Peelo keeps your crop; it doesn't add margins.</li>
<li><strong>Don't use the Marketplace photo preset for your Poshmark cover.</strong> It makes a square, which Poshmark will reframe as a portrait. The square is still handy if you crosslist the same item on <a href="../ebay-white-background-photos/">eBay</a> or a site that uses square images.</li>
</ul>

<h2>Clothes, shoes and bags</h2>
<ul>
<li><strong>Hangers and mannequins:</strong> the AI usually keeps a hanger or dress form as part of the item. That's fine for a lot of listings. To remove a hanger hook, paint over it with <em>Refine edges → Erase</em>.</li>
<li><strong>Straps, laces and fringe:</strong> thin parts can get clipped by any automatic remover. Check them with the before/after slider and paint them back with <em>Restore</em>.</li>
<li><strong>White and cream items:</strong> shoot them against something darker so the AI can separate the item from the backdrop. Then pick a background that isn't pure white, such as Peelo's warm grey swatch or a light custom colour, so the garment's edges still show.</li>
<li><strong>Lace, sheer and fuzzy fabrics:</strong> these are hard for every background remover. Zoom in on the edges before you download, and keep the original photo in the listing too.</li>
</ul>

<h2>Keep it honest</h2>
<p>A clean cover sells the first click; the rest of the photos should show what buyers actually get. Don't erase pilling, stains or wear along with the background. Poshmark's own guide recommends close-ups of the tag and of any rips, stains or signs of wear, and those photos don't need background removal at all.</p>
""",
steps_title="How to clean up a Poshmark cover photo",
steps=[
"<strong>Shoot in portrait</strong> with the item centred and a little space around it.",
"<strong>Open <a href=\"../?bg=white&amp;format=original\">Peelo with a white background</a></strong> and add your photo. The first run downloads the AI model once (about 91 MB); after that it loads from your browser's cache.",
"<strong>Check the edges</strong> with the before/after slider. Use <em>Refine edges → Restore</em> for clipped straps or laces and <em>Erase</em> for leftover background or a hanger hook.",
"<strong>Pick the background.</strong> White suits most items; for white or cream items, try the warm grey swatch or a light custom colour.",
"<strong>Download JPG</strong> and upload it as the first photo of your listing.",
],
faqs=[
("What size are Poshmark cover photos now?", "Poshmark displays listing photos, including the cover photo, in a 3:4 portrait format, replacing the old square. It doesn't publish a required pixel size. A portrait photo straight from a phone camera is already 3:4."),
("Do I need to redo my old square photos?", "No. Poshmark says existing photos are preserved and no action is needed. Square cover photos are framed into portrait automatically in search and feeds, which may crop them slightly, so you may want to retake covers for your best items."),
("Does Poshmark remove backgrounds automatically?", "Not as a documented feature. In late 2025 sellers reported Poshmark testing automatic white backgrounds on cover photos, and a later update reported it had been rolled back on the web. Poshmark's March 2026 photo guide doesn't mention it, so check what your app shows."),
("Can I do several listing photos at once?", "Yes. Batch mode processes 3 photos at a time for free, with one set of settings for all of them. Leave <em>Marketplace square</em> unticked to keep the portrait shape. Batch Pro, a one-time purchase, handles up to 200 per run."),
("Is Peelo free, and are my photos uploaded?", "It's free at full resolution with no account or watermark, and photos are processed in your browser on your device, not uploaded."),
],
sources=[
("Poshmark Blog: A New Look for Listing Photos (25 March 2026)", "https://blog.poshmark.com/2026/03/25/your-guide-to-portrait-photos/", "“Cover photos now display in portrait (3:4) instead of square (1:1)”; existing photos preserved; clean, uncluttered backgrounds"),
("Poshmark: How do I list an item?", "https://poshmark.com/posh_guide/how_to_list_item", "“The maximum number of photos you can upload is 16”"),
("Poshmark Blog: The Poshmark Listing Photography Guide", "https://blog.poshmark.com/2020/01/16/the-poshmark-listing-photography-guide/", "white or simple background; natural light; photograph the tag and any wear"),
("Value Added Resource: Poshmark photo aspect ratio updates (Nov 2025)", "https://www.valueaddedresource.net/poshmark-photo-aspect-ratio-item-condition-updates/", "reports of automatic background removal on cover photos, later reverted on the web"),
],
checked="17 November 2026",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="mercari-listing-photos-background",
title="Mercari Photo Background Remover, Free | Peelo",
og_title="Mercari listing photos: clean backgrounds that still look real",
description="Clean up Mercari listing photos in your browser: blur or replace a messy background, keep the real item and its flaws visible. Free, no app or signup.",
crumb="Mercari listing photos",
h1="Mercari listing photos: a clean background that still looks real",
lede="Mercari asks for plain backgrounds, natural light and honest photos of the item you're actually selling. A messy room behind the item is the usual problem. Here's how to fix that without making the listing look like a stock photo, which matters more on Mercari than you might think.",
cta=dict(href="?bg=blur&format=original", label="Open Peelo with a blurred background", note="Keeps your item sharp and softens the room behind it. Full resolution, nothing uploaded."),
body="""
<h2>What Mercari asks for</h2>
<p>From Mercari's own help pages:</p>
<ul>
<li><strong>Up to 12 photos per listing.</strong> The first photo is the one shoppers see first, so Mercari says to make it your best. You can reorder photos at any time.</li>
<li><strong>Plain backgrounds.</strong> "Plain backgrounds are the best so there aren't any distractions."</li>
<li><strong>Natural light,</strong> to show the item's exact colour.</li>
<li><strong>Every side, and every flaw.</strong> Mercari asks you to photograph all sides and to "photograph and call out any of the item's flaws".</li>
<li><strong>Your own photos.</strong> Mercari's selling tips say you must photograph your item yourself; photos from other websites aren't allowed.</li>
</ul>
<p>The help pages don't give a required pixel size or shape, so a normal phone photo is fine. Check how your first photo is cropped in the listing preview before you publish.</p>

<h2>White isn't automatically better on Mercari</h2>
<p>This is the useful surprise. In a case study published in November 2026 by Photoroom, the company that supplies Mercari's photo AI, Mercari's team says it first tried replacing sellers' backgrounds with plain white, and that seller conversion and sell-through rates went <em>down</em>. It switched to a one-tap <strong>background blur</strong> in the camera instead, and says sellers published more items with it.</p>
<p>That's a vendor's write-up of one marketplace's test, not a law of selling, and it doesn't say which country's app the test ran in. But it fits how Mercari feels: it's a person-to-person marketplace, and a photo that looks like a real item in a real home can read as more trustworthy than a catalogue cut-out. So a sensible default is:</p>
<ul>
<li><strong>Blur the background</strong> for clothes, home goods and most everyday items. The room is still there, just out of focus.</li>
<li><strong>Use plain white or light grey</strong> for small, boxed or branded items (electronics, games, cosmetics, collectibles) where a clean catalogue look is normal.</li>
<li><strong>Try both on a few listings</strong> and keep whatever sells for you.</li>
</ul>
<p>If your Mercari app's camera already has a blur button, that's the quickest route for photos you take in the app. Peelo helps when you shoot first and list later, prepare photos on a computer, crosslist, or want control over how strong the blur is.</p>

<h2>How Peelo's blur works</h2>
<p>Peelo finds the item, keeps it sharp at full resolution, and blurs only what's behind it, with a <em>Blur amount</em> slider from subtle to heavy. With <em>Original size</em> framing your photo keeps its shape and pixel size. It all runs in your browser, so your photos aren't uploaded anywhere.</p>
<p>Light blur is usually best. Too much, and the edge where the sharp item meets the soft background starts to look cut out, especially around hair, fur, fringe and fluffy knits. Check those edges with the before/after slider and use <em>Refine edges → Restore</em> to paint back anything that got clipped.</p>

<h2>Keep the photos honest</h2>
<p>Only change the background, never the item. Don't brush out stains, scratches, pilling or missing parts: Mercari asks you to show flaws, and a buyer who gets something worse than the photos isn't going to leave a good review. Background editing belongs on your first photo and maybe one or two others; close-ups of tags, labels and wear are better left exactly as shot.</p>

<h2>Crosslisting the same item</h2>
<p>Peelo saves an ordinary file to your device, so you can make one version per marketplace from the same photo: a blurred cover for Mercari, a <a href="../ebay-white-background-photos/">white square for eBay</a>, a <a href="../poshmark-cover-photo-background/">3:4 portrait for Poshmark</a> and a <a href="../vinted-listing-photos-background/">clean first photo for Vinted</a>.</p>
""",
steps_title="How to clean up a Mercari listing photo",
steps=[
"<strong>Shoot in natural light</strong> with the whole item in frame and a little space around it.",
"<strong>Open <a href=\"../?bg=blur&amp;format=original\">Peelo with a blurred background</a></strong> and add your photo. The first run downloads the AI model once (about 91 MB); after that it loads from your browser's cache.",
"<strong>Set the blur.</strong> Start light and raise <em>Blur amount</em> only until the room stops being distracting. For a clean catalogue look, pick White or a light colour instead.",
"<strong>Check the edges</strong> with the before/after slider; use <em>Refine edges</em> to restore clipped parts or erase leftovers.",
"<strong>Download JPG</strong> and add it as the first photo of your Mercari listing, followed by your unedited close-ups and flaw photos.",
],
faqs=[
("How many photos can a Mercari listing have?", "Up to 12, according to Mercari's help center. The first one is what shoppers see first, and you can rearrange them whenever you want."),
("Should Mercari photos have a white background?", "Mercari asks for plain, uncluttered backgrounds, not white specifically. In Photoroom's case study, Mercari reports that switching sellers to white backgrounds lowered conversion and sell-through, and that a background blur worked better. White still suits small boxed or branded items."),
("Does Mercari have its own background tool?", "Photoroom's November 2026 case study describes a one-tap background blur built into Mercari's camera. It doesn't say which country's app or when it launched, so check what your app shows. Peelo is an alternative for photos you've already taken or edit on a computer."),
("Can I do several listing photos at once?", "Yes. Batch mode applies the same background to 3 photos at a time for free; Batch Pro, a one-time purchase, handles up to 200 per run."),
("Is Peelo free, and are my photos uploaded?", "It's free at full resolution with no account or watermark, and photos are processed in your browser on your device, not uploaded."),
],
sources=[
("Mercari Help Center: Creating a Listing", "https://www.mercari.com/us/help_center/topics/listing/guides/creating-a-listing/", "“You can add up to 12 photos”; “Plain backgrounds are the best”; photograph every side and any flaws; first photo is what shoppers see"),
("Mercari Help Center: How It Works", "https://www.mercari.com/us/help_center/topics/account/guides/how-it-works/", "make the first photo your best; natural lighting for the item's colour"),
("Mercari Blog: 6 ways to optimize your listings (31 March 2022)", "https://blog.mercari.com/us/6-ways-to-optimize-your-listings-for-more-mercari-sales", "you must photograph your item yourself; photos from other websites are prohibited"),
("Photoroom: Mercari customer story (19 November 2026)", "https://www.photoroom.com/customer-stories/mercari", "white-background test lowered seller conversion and sell-through; one-tap background blur in the camera instead (vendor case study)"),
],
checked="24 November 2026",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="depop-photo-background",
title="Depop Photos: White Background, Square Fit | Peelo",
og_title="Depop listing photos: a clean square photo without cropping your item",
description="Make Depop photos with a pure white or solid background, framed square so nothing gets cropped. Free, full resolution, runs in your browser.",
crumb="Depop listing photos",
h1="Depop photos: a clean background and a square frame that doesn't crop your item",
lede="Depop shows listings in a square grid, and its own guides ask for a clean, plain backdrop. Most phone photos are tall, so a dress on a hanger or a full outfit gets its top or bottom cut off. Here's how to get a square photo on pure white (or a colour that suits your shop) with the whole item in it.",
cta=dict(href="?bg=white&format=square", label="Open Peelo with a white, square frame", note="Keeps the whole item and fills the rest of the square with white. Full resolution, nothing uploaded."),
body="""
<h2>What Depop asks for</h2>
<p>From Depop's own seller blog and curation guide:</p>
<ul>
<li><strong>Square photos.</strong> The curation guide asks for "photos to be square so they'll fit on the grid within the app", and Depop's tips call the feed square.</li>
<li><strong>A plain backdrop.</strong> Depop's photography guide suggests a white backdrop, and says that whatever you use should be "pure white". A solid colour works for flat lays; busy or clashing patterns don't.</li>
<li><strong>A clean first photo.</strong> The first photo is the one people see first, so Depop says to make it a clean shot of the entire item.</li>
<li><strong>No borders.</strong> Depop says borders look messy in the square feed and that bordered photos won't be featured on Explore.</li>
<li><strong>Your own photos.</strong> Depop says stock photos are often a breach of copyright and that listings using them get removed.</li>
<li><strong>Natural light</strong>, so buyers see the item's true colour, and photos of tags and any flaws.</li>
</ul>
<p>Depop's listing tips page says each listing has space for up to four photos and recommends adding a video too. Its blog posts aren't dated, so go by what your app currently allows.</p>

<h2>The real problem: tall photos in a square grid</h2>
<p>Clothes are usually shot tall: on a hanger, on a door, or worn in a mirror. Crop that to a square and you lose the neckline or the hem, which are often exactly what a buyer wants to see. Shooting from further away fixes the crop but leaves lots of wall, floor and room in the photo.</p>
<p>Peelo handles both. It cuts out the item (or you wearing it), puts it on the background you pick, and with <em>Square, centred</em> framing it places the whole item in the middle of a square with even space around it. The <em>Subject fills</em> slider sets how much of the square the item takes up; 85% is the default, and 90–95% works well for clothes so they don't look small in the grid.</p>
<p>Because the extra space is the same colour as the background, it doesn't look like a border. Avoid adding a contrasting frame or a different-coloured edge around the photo yourself.</p>

<h2>White, a colour, or blur?</h2>
<ul>
<li><strong>Pure white</strong> is the safe default and what Depop's photography guide describes. It suits flat lays, hanger shots, shoes and accessories.</li>
<li><strong>A solid colour</strong> can give your shop a consistent look, which Depop's curation guide says the most successful shops have. Pick one and use it on every cover photo. Choose a colour that doesn't clash with or blend into the item.</li>
<li><strong>Blur</strong> keeps a real setting (your room, a street) but softens it. Useful for worn shots where the location adds to the style. Keep it light so edges around hair and loose fabric don't look cut out.</li>
</ul>

<h2>Keep it honest</h2>
<p>Change the background, never the item. Don't brush out stains, pilling, fading or holes, and keep the colour true: Depop asks for natural light so buyers see the real colour. Use the cleaned-up photo as your cover and keep tag, label and flaw close-ups exactly as shot.</p>
<p>Edge detail matters on clothing. Lace, mesh, fringe, fluffy knits and loose hair are where any background remover struggles. Check them with the before/after slider and use <em>Refine edges → Restore</em> to paint back anything that got clipped, or <em>Erase</em> to remove leftover bits of hanger or wall. If the gap between the arm and body of a garment still shows the old background, erase it so the white shows through.</p>

<h2>Crosslisting the same item</h2>
<p>Peelo saves an ordinary file to your device, so one photo can become a square white cover for Depop, a <a href="../poshmark-cover-photo-background/">3:4 portrait cover for Poshmark</a>, a <a href="../mercari-listing-photos-background/">blurred-background photo for Mercari</a> and a <a href="../vinted-listing-photos-background/">clean first photo for Vinted</a>.</p>
""",
steps_title="How to make a square Depop cover photo",
steps=[
"<strong>Shoot in natural light</strong> with the whole item in frame: flat lay on a plain surface, on a hanger, or worn. Iron or steam it first.",
"<strong>Open <a href=\"../?bg=white&amp;format=square\">Peelo with a white, square frame</a></strong> and add your photo. The first run downloads the AI model once (about 91 MB); after that it loads from your browser's cache.",
"<strong>Set the fill.</strong> Move <em>Subject fills</em> to about 90% so the item is big in the grid without touching the edges. Pick a colour or Blur instead of white if that suits your shop.",
"<strong>Check the edges</strong> with the before/after slider; use <em>Refine edges</em> to erase leftover hanger or wall and restore any clipped fabric.",
"<strong>Download JPG</strong> and add it as the first photo of your Depop listing, followed by your unedited tag and flaw photos.",
],
faqs=[
("What size should Depop photos be?", "Depop's guides ask for square photos so they fit the grid, but they don't give a pixel size. A square at your phone photo's full resolution is fine. Peelo's square framing keeps the full resolution of your item."),
("Should Depop photos have a white background?", "Depop's photography guide suggests a white backdrop and says it should be pure white, with solid colours also fine for flat lays. Busy or clashing patterns are the thing to avoid."),
("Why does Depop crop my photos?", "Depop's feed shows listings as squares, so a tall photo gets its top or bottom cut off. Framing the item in a square yourself, with even space around it, means nothing important is cropped."),
("Can I use photos from the brand's website?", "No. Depop says stock photos are often a breach of copyright and that listings using them are removed. Photograph the item you're actually selling."),
("Can I do several photos at once?", "Yes. Batch mode applies the same background and framing to 3 photos at a time for free; Batch Pro, a one-time purchase, handles up to 200 per run."),
("Is Peelo free, and are my photos uploaded?", "It's free at full resolution with no account or watermark, and photos are processed in your browser on your device, not uploaded."),
],
sources=[
("Depop Curation Guide (PDF)", "https://sellers.depop.com/Depop_CurationGuide.pdf", "“Photos to be square so they'll fit on the grid within the app”; simple, bold backgrounds; plain surface for flat lays; no stock images; consistent look"),
("Depop blog: How to take great photos for your shop", "https://blog.depop.com/articles/lets-talk-photography", "white backdrop that is “pure white”; solid colour for flat lays; first photo should be a clean shot of the entire item"),
("Depop blog: Tips to take you higher", "https://blog.depop.com/articles/tips-to-take-you-higher", "square feed; no borders (bordered photos won't be featured on Explore); natural light for true colour"),
("Depop blog: List like a pro", "https://blog.depop.com/articles/list-like-a-pro", "show tags and flaws; stock photos are often a breach of copyright and get removed"),
("Depop blog: How to list an item on Depop", "https://blog.depop.com/articles/top-10-listing-tips", "space for up to four photos; add a video"),
],
checked="1 December 2026",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="vinted-listing-photos-background",
title="Vinted Photos: Clean Background, Real Details | Peelo",
og_title="Vinted listing photos: a clean first photo that still shows the real item",
description="Give your Vinted cover photo a clean white, colour or blurred background while keeping labels and flaws real. Free, full resolution, in your browser.",
crumb="Vinted listing photos",
h1="Vinted photos: a clean first photo that still shows the real item",
lede="Vinted lets you add up to 20 photos, and its help pages care far more about what they show (the whole item, labels, flaws) than about the backdrop. That makes the first photo the one worth tidying: the item on a plain or softly blurred background, at full resolution, with every other photo left exactly as shot.",
cta=dict(href="?bg=white&format=original", label="Open Peelo with a white background", note="Keeps your photo's shape and full resolution. Nothing is uploaded."),
body="""
<h2>What Vinted's help pages ask for</h2>
<p>From Vinted's own help centre (the UK and US versions say the same on photos, except where noted):</p>
<ul>
<li><strong>Up to 20 photos.</strong> The step-by-step listing page says to "upload clear photos of your item (up to 20 images)".</li>
<li><strong>Show the flaws.</strong> Vinted asks you to "show any item flaws or defects in the photos and mention them in the description". The US page adds that an item that's significantly not as described can be returned for a refund.</li>
<li><strong>Clean items.</strong> The UK page recommends washing or disinfecting items in a way that suits the material before you list them.</li>
<li><strong>For branded items, a set order.</strong> Vinted's branded-items page says to start with "a photo of the entire item from the front", show the back next, then the labels, tags or codes, plus at least 3 close-ups of details such as stitching, zips or serial numbers, and proof of purchase when you have it. It asks for "good, natural lighting" with any text readable.</li>
<li><strong>Size labels for repeat items.</strong> If you list the same item in several sizes, Vinted asks for photos of each item's sizing label.</li>
</ul>
<p>Vinted says it may hide or delete a listing whose photos don't show the item's authenticity. None of these pages sets a background colour or a photo shape, so there's no "Vinted white background rule" to follow. A clean first photo is about standing out in the feed, not about passing a check.</p>

<h2>Which photo to clean up (and which to leave alone)</h2>
<p>Only the first photo, the full view of the item from the front. That's the one buyers see while scrolling, and it's usually the one with a bed, a door or a cluttered floor behind it.</p>
<p>Leave the rest exactly as shot: the back, labels, care tags, stitching, serial numbers, receipts and every flaw. Those are evidence. Vinted asks for them so buyers (and Vinted) can see what you're really selling, and a cut-out or retouched label photo works against you. The same goes for colour: don't brighten or recolour the item, because a buyer who receives a different shade has a fair complaint.</p>

<h2>White, a colour, or blur?</h2>
<ul>
<li><strong>White</strong> looks tidy and makes the item's outline easy to read at thumbnail size. Good for shoes, bags, accessories and flat lays.</li>
<li><strong>A light, neutral colour</strong> (soft grey, beige) is easier on white or cream clothes, which can disappear on pure white. Using the same colour on every first photo also gives your wardrobe a consistent look.</li>
<li><strong>Blur</strong> keeps the real room or street but softens it. It suits worn or mirror shots, keeps the photo feeling like a real person's listing, and is the most forgiving option around loose hair and fabric edges.</li>
</ul>

<h2>Shape and size</h2>
<p>Because Vinted's help pages don't specify a shape, keep Peelo's <em>Original</em> framing, which keeps your photo's own proportions. Then check how the first photo looks in Vinted's preview before you publish. If the app crops off a hem or a neckline, switch Peelo to <em>Square, centred</em> so the whole item sits in the middle with even, same-colour space around it.</p>
<p>Peelo exports at full resolution (up to 16 MP), so close-up details stay sharp if a buyer zooms in.</p>

<h2>Getting clothing edges right</h2>
<p>Lace, mesh, fringe, fluffy knits and hair are where every background remover struggles. Drag the before/after slider and look closely. Use <em>Refine edges → Restore</em> to paint back any fabric that got clipped, and <em>Erase</em> to remove leftover bits of hanger, door or wall, including the gap between a sleeve and the body. If an edge still looks cut out, Blur is a better choice for that photo than a solid colour.</p>

<h2>Crosslisting</h2>
<p>Peelo saves an ordinary file to your device, so the same cleaned-up photo can be reused elsewhere: a <a href="../depop-photo-background/">square cover for Depop</a>, a <a href="../poshmark-cover-photo-background/">3:4 portrait cover for Poshmark</a> or a <a href="../ebay-white-background-photos/">white photo for eBay</a>.</p>
""",
steps_title="How to make a clean Vinted first photo",
steps=[
"<strong>Shoot the whole item from the front</strong> in natural light: flat lay, on a hanger, or worn. Make sure it's clean and pressed first.",
"<strong>Open <a href=\"../?bg=white&amp;format=original\">Peelo with a white background</a></strong> and add the photo. The first run downloads the AI model once (about 91 MB); after that it loads from your browser's cache.",
"<strong>Pick the background:</strong> white, a light colour, or Blur. Keep <em>Original</em> framing unless Vinted's preview crops the item.",
"<strong>Check the edges</strong> with the before/after slider and use <em>Refine edges</em> to restore clipped fabric or erase leftover hanger and wall.",
"<strong>Download JPG</strong> and add it as the first photo of your Vinted listing, followed by the back, labels, details and flaws, all unedited.",
],
faqs=[
("Does Vinted require a white background?", "No. Vinted's help pages ask for clear photos in good natural light that show the whole item, its labels and any flaws, but they don't set a background colour. A plain or blurred background on the first photo is a choice to make it stand out, not a rule."),
("How many photos can I add on Vinted?", "Vinted's listing help says up to 20. For branded items it asks for the front, the back, the labels or codes and at least 3 close-ups of details."),
("Can I edit my Vinted photos?", "Changing the background of your first photo is fine as long as the item itself is unchanged. Don't retouch flaws, labels or colours: Vinted asks you to show defects, and it can hide or delete listings whose photos don't show authenticity."),
("What shape should Vinted photos be?", "Vinted's help pages don't say. Keep your photo's original proportions, check Vinted's preview, and if the item gets cropped, use square framing so it sits in the middle with space around it."),
("Can I do several photos at once?", "Yes. Batch mode applies the same background and framing to 3 photos at a time for free; Batch Pro, a one-time purchase, handles up to 200 per run."),
("Is Peelo free, and are my photos uploaded?", "It's free at full resolution with no account or watermark, and photos are processed in your browser on your device, not uploaded."),
],
sources=[
("Vinted help: Uploading step by step (UK)", "https://www.vinted.co.uk/help/4/375-uploading-step-by-step", "“Upload clear photos of your item (up to 20 images)”; show flaws or defects; clean items; sizing labels for the same item in different sizes"),
("Vinted help: Uploading an item step by step (US)", "https://www.vinted.com/help/375-uploading-an-item-step-by-step", "up to 20 images; items significantly not as described can be returned for a refund"),
("Vinted help: How to take photos of branded items", "https://www.vinted.co.uk/help/601", "front of the entire item first, then the back, labels/tags/codes, at least 3 detail close-ups, proof of purchase; good natural lighting; listings may be hidden or deleted if photos don't show authenticity"),
],
checked="8 December 2026",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="canva-background-remover-free-alternative",
title="Canva Background Remover: Is It Free? What to Use Instead",
og_title="Is Canva's Background Remover free? What its help pages say, and a free alternative",
description="Canva's help page says Background Remover is for paid plans; its feature page offers limited free downloads. What that means, and a free way to do it.",
crumb="Canva background remover, free?",
h1="Is Canva's Background Remover free? What to do on a free account",
lede="Mostly no. Canva's help centre says Background Remover is for paid plans, and downloading a design with a transparent background is too. Canva's feature page does mention a limited number of free downloads. If you only need the background gone, you can do that part free elsewhere and still use the result in Canva.",
cta=dict(href="?bg=transparent", label="Make a transparent PNG free", note="Full resolution up to 16 MP, no account. Your photo isn't uploaded."),
body="""
<h2>What Canva's own pages say</h2>
<p>Canva's pages don't quite agree with each other, so here is each one as we read it on 15 December 2026:</p>
<ul>
<li><strong>Help centre, Background Remover:</strong> "Background Remover is available with paid plans." It doesn't mention any free uses.</li>
<li><strong>Feature page, Background Remover:</strong> "you can try the background remover with a limited number of free high-resolution downloads", with a paid plan needed for unlimited downloads. It doesn't say how many are free.</li>
<li><strong>Help centre, transparent downloads:</strong> on Canva Free, "Downloading with a transparent background is a premium feature available on paid and eligible Education or Nonprofit plans."</li>
</ul>
<p>So a free account may get you a few cutouts, but don't plan a batch of work around it. We couldn't open Canva's pricing page, so check there for what your plan includes today.</p>

<h2>Two limits worth knowing even if you pay</h2>
<p>Canva's help page also lists these limits for photos:</p>
<ul>
<li><strong>File size:</strong> it "only works for photos under 9MB in size".</li>
<li><strong>Resolution:</strong> a photo above 10 megapixels is "downscaled to 10MP after removing its background".</li>
</ul>
<p>For a social post, neither matters. For a large print or a tightly cropped product photo, they can.</p>

<h2>Canva or Peelo: which one fits?</h2>
<div class="table-wrap">
<table class="compare-table">
<thead><tr><th></th><th>Peelo</th><th>Canva Background Remover</th></tr></thead>
<tbody>
<tr><th>Cost</th><td>Free for single photos</td><td>Paid plans; the feature page mentions a limited number of free downloads</td></tr>
<tr><th>Transparent PNG</th><td>Free</td><td>Paid and eligible Education or Nonprofit plans, for designs</td></tr>
<tr><th>Largest result</th><td>16 MP</td><td>10 MP</td></tr>
<tr><th>Several photos</th><td>3 at a time free; up to 200 with Batch Pro, a one-time purchase</td><td>Up to 50 uploaded images at a time</td></tr>
<tr><th>Video</th><td>No, photos only</td><td>Yes, for videos under 10 minutes</td></tr>
<tr><th>Text, templates, layouts</th><td>No</td><td>Yes, it's a full design editor</td></tr>
</tbody>
</table>
</div>
<p>If you already pay for Canva, use its remover. It's one click inside the design you're working on, and Peelo won't save you anything. Peelo makes sense if you're on Canva Free, you'd be upgrading only for this one button, or you'd rather not upload the photo.</p>

<h2>Using the cutout in a free Canva design</h2>
<p>Canva accepts PNG uploads, so you can cut the subject out first and then add it to your design like any other image. A competing tool's guide, from getPNG, reports that Canva keeps the transparency of an uploaded PNG. We haven't tested that on every plan, so try one image before you prepare twenty.</p>
<p>The finished design is a separate question. If it has a background (a flyer, a post, a thumbnail), a normal PNG or JPG download is all you need. If the <em>whole design</em> has to be transparent, such as a logo with text, that's the paid download option described above.</p>

<h2>Where Peelo struggles</h2>
<p>Peelo runs an open-source model on your own device. It's good with one clear subject: a product, a person, a pet, a mug. Wispy hair, glass and crowded scenes are harder, and you may need the erase and restore brush. The first run also downloads the model (about 91 MB), so start on Wi-Fi.</p>
""",
steps_title="How to remove a background free, then use it in Canva",
steps=[
"<strong>Open <a href=\"../?bg=transparent\">Peelo with a transparent background</a></strong> and add your photo. There's no sign-up.",
"<strong>Check the edges</strong> with the before/after slider. Use <em>Refine edges</em> to erase leftovers or restore anything that got clipped.",
"<strong>Download PNG.</strong> Don't pick JPG here, because JPG can't store transparency.",
"<strong>In Canva, upload the PNG</strong> and place it on your design. Check that the area around the subject is see-through.",
"<strong>Download the design</strong> as a normal PNG or JPG.",
],
faqs=[
("Is Canva's Background Remover free?", "Canva's help centre says it's available with paid plans. Canva's feature page says you can try it with a limited number of free high-resolution downloads, without saying how many. For regular use, expect to need a paid plan."),
("Can I download a transparent PNG from Canva Free?", "Not for a design. Canva's help centre calls downloading with a transparent background a premium feature, available on paid and eligible Education or Nonprofit plans."),
("Does Canva reduce image quality when it removes a background?", "Only for large photos, according to its help page: anything above 10 megapixels is downscaled to 10 megapixels, and the photo has to be under 9 MB."),
("Didn't remove.bg use to do this free?", "remove.bg's standalone website closed on 1 December 2026 and background removal moved into Canva. Our <a href=\"../remove-bg-shutting-down/\">remove.bg shutdown page</a> covers what happened to credits and plans."),
("Is Peelo connected to Canva?", "No. Peelo is independent and has no Canva plug-in. You download a file from Peelo and upload it to Canva yourself."),
],
sources=[
("Canva Help: Remove photo and video backgrounds", "https://www.canva.com/help/background-remover/", "paid plans; photos under 9MB; above 10MP downscaled to 10MP; up to 50 images at a time; videos under 10 minutes"),
("Canva: Background Remover feature page", "https://www.canva.com/features/background-remover/", "“a limited number of free high-resolution downloads”"),
("Canva Help: Download design with transparent background", "https://www.canva.com/en_in/help/transparent-background/", "a premium feature on Canva Free"),
("Canva: Image uploader", "https://www.canva.com/features/image-upload/", "supports JPG, PNG and SVG images"),
("getPNG: Remove a background in Canva", "https://getpng.app/guides/remove-background-in-canva", "a competing tool; reports that Canva keeps the transparency of an uploaded PNG"),
],
checked="15 December 2026",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="remove-background-iphone-heic-photo",
title="Remove the Background From iPhone HEIC Photos | Peelo",
og_title="How to remove the background from an iPhone HEIC photo",
description="iPhone HEIC photo won't open in Peelo, Chrome, Edge or Firefox? Save it as a JPG on a Mac, Windows or the iPhone, then remove the background free.",
crumb="iPhone HEIC photos",
h1="How to remove the background from an iPhone photo (HEIC)",
lede="iPhones save photos as HEIC by default. Peelo can't open HEIC files, because Chrome, Edge and Firefox can't decode them. The fix takes a minute: get the photo as a JPG, then remove the background as usual. Here is how to do that on a Mac, on Windows and on the iPhone itself, using only the steps Apple and Microsoft document.",
cta=dict(href="?bg=white&format=original", label="Open Peelo with a white background", note="Add the JPG here. Full resolution up to 16 MP; nothing is uploaded."),
body="""
<h2>Why a HEIC photo won't open</h2>
<p>HEIC (also called HEIF) is the space-saving format Apple calls <em>High Efficiency</em>. Browsers have to decode an image before a web tool can work with it, and when we checked caniuse.com on 21 December 2026, only Safari 17 and later could display HEIC; Chrome, Edge and Firefox could not. Peelo works on the image inside your browser, so if your browser can't open the file, Peelo can't either. You'll see "This file couldn't be opened" instead of a cutout.</p>
<p>Peelo's file picker lists JPG, PNG, WebP, GIF, BMP and AVIF. Even in Safari, we haven't tested HEIC files, so converting first is the reliable route.</p>

<h2>Option 1: Convert on a Mac</h2>
<p>Apple's help page on HEIF says: open the image in Preview or Photos on your Mac, "choose File &gt; Export, then choose a format such as JPEG or PNG before saving".</p>
<ul>
<li><strong>Preview:</strong> double-click the HEIC file, choose <em>File &gt; Export</em>, set Format to JPEG and save.</li>
<li><strong>Photos:</strong> select the photos, choose <em>File &gt; Export &gt; Export [number] Photos</em>, set <em>Photo Kind</em> to JPEG, click Export and pick a folder. Apple's guide notes that Photos can also set the JPEG quality and size here. For listing photos, keep the full size: Peelo can shrink it later if a marketplace needs that.</li>
</ul>

<h2>Option 2: On Windows</h2>
<p>Microsoft's support page lists two ways, both written for Windows 10:</p>
<ul>
<li><strong>Install the extensions.</strong> The page says to install "HEIF Image Extensions" (free) and "HEVC Video Extensions" ($0.99) from the Microsoft Store, and that "You'll need both, even if you only plan on using photos and not videos." That lets Windows open the photo; you still need to save a JPG copy before Peelo can use it.</li>
<li><strong>Let the transfer convert it.</strong> When you import from an attached iPhone, Apple says the media "might be converted to JPEG". If it keeps arriving as HEIC, check the iPhone setting below.</li>
</ul>
<p>Apple's transfer page says Windows users import through the Apple Devices app and Microsoft Photos, and that with iCloud Photos on you first need the original, full-resolution photos downloaded to the iPhone.</p>

<h2>Option 3: Change it on the iPhone</h2>
<p><strong>For photos you take from now on:</strong> open <em>Settings &gt; Camera &gt; Formats</em> and tap <em>Most Compatible</em>. Apple says the camera then captures "in JPEG and H.264 formats". Choose <em>High Efficiency</em> to switch back. The catch is file size: HEIC exists to save space, so JPGs fill your storage faster.</p>
<p><strong>For photos you already took:</strong> Apple's HEIF page has a setting under <em>Settings &gt; Apps &gt; Photos</em> for transferring to a Mac or PC: <em>Keep Originals</em> sends HEIC as is, so leave it off if you want the photos converted when you import them by USB. Sending a photo by AirDrop, Messages or email can also turn it into a JPEG, but Apple only says it "might", when the receiving device doesn't support HEIC. Check the file name ends in .jpg before you rely on it.</p>

<h2>Then remove the background</h2>
<p>Once you have a JPG, Peelo treats it like any other photo: it keeps the full resolution (up to 16 MP), runs on your own device, and adds no watermark. Batch mode takes 3 photos at a time for free, so a few listing photos can go in one go.</p>
<p><strong>Doing it on the iPhone itself:</strong> we'd suggest a computer for now. Peelo's full-quality model is about 91 MB and needs a lot of memory, and we've had a report of it failing in Safari on iPhone; a fix is in progress. If you try it on your phone, tick <em>Fast mode</em>, which uses a 5 MB model with rougher edges.</p>
""",
steps_title="How to cut out an iPhone photo with Peelo",
steps=[
"<strong>Get a JPG copy:</strong> on a Mac, File &gt; Export as JPEG in Preview or Photos; on Windows, import with the iPhone's Keep Originals setting off, or install HEIF Image Extensions and save a JPG copy.",
"<strong>Open <a href=\"../?bg=white&amp;format=original\">Peelo with a white background</a></strong> on your computer and add the JPG. The first run downloads the AI model once (about 91 MB).",
"<strong>Pick a background:</strong> transparent, white, a colour or Blur.",
"<strong>Check the edges</strong> with the before/after slider. Use <em>Refine edges</em> to restore anything clipped or erase leftovers.",
"<strong>Download</strong> a PNG for transparency or a JPG for listings and messages.",
],
faqs=[
("Why does Peelo say my iPhone photo couldn't be opened?", "It's almost always a HEIC file. Chrome, Edge and Firefox can't decode HEIC, and Peelo works on the image inside your browser, so it can't open the file either. Save it as a JPG first."),
("How do I make my iPhone take JPG photos?", "Go to Settings &gt; Camera &gt; Formats and choose Most Compatible. Apple says the camera then captures photos in JPEG. Photos you already took stay HEIC."),
("Does converting HEIC to JPG lose quality?", "Apple describes HEIC as a more efficient way to store images without compromising quality, so a JPG copy is usually larger for similar quality. Export at full size, and at high quality if your app asks. Peelo keeps the full resolution of whatever you give it."),
("Can Peelo convert HEIC for me?", "No. Peelo doesn't convert HEIC today. Use Preview or Photos on a Mac, or the Windows options above."),
("Can I use Peelo on my iPhone?", "We recommend a computer for now: there's an open report of Peelo failing in Safari on iPhone. If you try on the phone, use Fast mode, the smaller 5 MB model."),
("Are my photos uploaded?", "No. Peelo runs in your browser on your device. The conversion steps above also happen on your own Mac, PC or iPhone."),
],
sources=[
("Apple Support: Using HEIF or HEVC media on Apple devices", "https://support.apple.com/en-us/116944", "Camera &gt; Formats &gt; Most Compatible; Keep Originals under Settings &gt; Apps &gt; Photos; media “might be converted to JPEG” on import and “might automatically be shared in a more compatible format” by AirDrop, Messages or email; Preview/Photos File &gt; Export"),
("Apple Support: Transfer photos from your iPhone or iPad", "https://support.apple.com/en-us/120267", "Mac Photos import; Windows via the Apple Devices app; download iCloud originals first; Most Compatible captures “in JPEG and H.264 formats”"),
("Apple: Export photos on Mac (Photos User Guide)", "https://support.apple.com/guide/photos/export-photos-videos-slideshows-and-memories-pht6e157c5f/mac", "File &gt; Export &gt; Export [number] Photos; Photo Kind: JPEG, HEIC, TIFF, PNG; JPEG quality and size options"),
("Microsoft Support: Can't view this file type", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type", "HEIF Image Extensions (free) and HEVC Video Extensions ($0.99); “You'll need both”; Windows 10"),
("Can I use: HEIF/HEIC image format", "https://caniuse.com/heic", "checked 21 December 2026: Safari 17+ only; not Chrome, Edge or Firefox"),
],
checked="22 December 2026",
),
# ---------------------------------------------------------------------------------------------
dict(
slug="remove-background-jewelry-photo",
title="Remove the Background From Jewelry Photos (Free) | Peelo",
og_title="How to remove the background from a jewelry photo, chains and rings included",
description="Thin chains, ring holes and shiny stones are where cutouts fail. How to shoot jewelry so the background comes off cleanly, and fix the rest by hand, free.",
crumb="Jewelry photos",
h1="How to remove the background from a jewelry photo",
lede="Jewelry is one of the harder things to cut out. Pieces are small, chains are thin, rings have holes, and metal and stones reflect whatever is around them. Most of the work is done before you open any tool: shoot the piece so it's easy to separate, then use the right settings and a small brush for the rest. Here is what works in Peelo, and where it doesn't.",
cta=dict(href="?bg=white&format=square&fill=80", label="Open with white, square, 80% fill", note="A starting point for a jewelry listing photo. Full resolution up to 16 MP; your photo isn't uploaded."),
body="""
<h2>Why jewelry is harder than most products</h2>
<p>Peelo's AI looks at your photo at about 1024 pixels across, works out which part is the subject, and then applies that cutout to your full-resolution photo. A mug fills plenty of those pixels. A fine chain in a wide shot might be only a pixel or two wide at that size, so the AI can miss sections of it. Three other things trip up any background remover, ours included:</p>
<ul>
<li><strong>Holes:</strong> the middle of a ring, a hoop earring or a chain link should be see-through, and small gaps are easy to miss.</li>
<li><strong>Reflections:</strong> polished silver can pick up the colour of the background, so its edge is hard to tell apart from the backdrop.</li>
<li><strong>Clear stones and glass:</strong> they show the background through them, so they can come out patchy or partly missing.</li>
</ul>

<h2>Shoot it so the cutout is easy</h2>
<ul>
<li><strong>Fill the frame.</strong> Get close, or crop the photo to the piece before you add it. Because the AI works at a fixed size, cropping out empty background gives the chain more pixels, and the downloaded result is still full resolution.</li>
<li><strong>Use a plain, matte backdrop that contrasts with the piece:</strong> white or light card for gold and dark stones, mid-grey or dark card for silver, diamonds and pearls. Avoid shiny or patterned surfaces.</li>
<li><strong>Use soft, even light,</strong> such as a window on an overcast day, and skip the flash. Hard light makes strong shadows, and the AI may treat a dark shadow as part of the piece.</li>
<li><strong>Lay chains out in a clear shape,</strong> not in a pile, so every part touches the background.</li>
<li><strong>Leave a clear gap between separate pieces,</strong> or let them overlap clearly. Pieces that nearly touch are the hardest to separate cleanly.</li>
</ul>

<h2>Settings that matter for jewelry</h2>
<p><strong>Keep main subject only.</strong> This option is on by default and is usually what you want: it keeps the largest piece and anything a reasonable size next to it, and removes small specks and leftover text from the background. With jewelry, the "specks" can be your product. A small stud next to a large necklace, or a row of several similar rings, can be treated as clutter and removed. If something goes missing, untick it.</p>
<p><strong>Gaps inside rings and links.</strong> Peelo fills very small enclosed gaps on purpose, so solid products don't end up with speckled holes. On jewelry, that can leave a little of the old background inside a small loop or a tight link. Switch to <em>Refine edges</em>, choose <em>Erase</em>, turn the brush size down and paint over the gap.</p>
<p><strong>Missing bits of chain.</strong> In <em>Refine edges</em>, choose <em>Restore</em> with a small brush and trace along the chain. It brings back the original pixels from your photo, so the restored part stays sharp.</p>
<p><strong>Edge softness.</strong> Metal has crisp edges. If the outline looks blurry or has a faint halo, lower <em>Edge softness</em> a little and compare with the slider.</p>
<p><strong>Try "Plain background" for a dark or gold piece on white paper.</strong> This method doesn't use the AI. It removes every pixel close to the backdrop's colour, one pixel at a time at full resolution, so it can keep a thin chain the AI missed. It needs an evenly lit backdrop, and it will also remove anything close to the backdrop's colour: white pearls, bright silver highlights, clear stones. Shadows can stay as faint grey patches. Try both methods and keep whichever looks better.</p>

<h2>Which background to use</h2>
<p>For a marketplace main photo, white is the safe choice: see our guides for <a href="../ebay-white-background-photos/">eBay</a> and <a href="../white-background-amazon-product-photo/">Amazon</a>, which have their own rules. Etsy allows any background, so a soft off-white or the warm grey swatch can suit handmade pieces (<a href="../remove-background-for-etsy/">Etsy listing photos</a>). For your own website or a mock-up, download a <a href="../make-background-transparent/">transparent PNG</a>.</p>
<p>Small pieces look lost in a big empty square. With <em>Square, centred</em> framing, set <em>Subject fills</em> to around 80% so the piece is large in the thumbnail; Peelo adds the margin for you.</p>

<h2>What Peelo won't do</h2>
<p>It doesn't add a drop shadow or a mirror reflection under the piece, so a cutout on white can look like it's floating. Some sellers prefer a lightly styled photo for that reason. It doesn't retouch dust or scratches either, and it can't make stones sparkle more. That's a good thing for listings: the photo should show what the buyer will receive.</p>
<p>The first run downloads the AI model once (about 91 MB), so start on Wi-Fi. To do several photos with the same settings, batch mode takes 3 at a time for free.</p>
""",
steps_title="How to cut out a jewelry photo with Peelo",
steps=[
"<strong>Crop the photo</strong> to the piece in your phone's or computer's photo app, leaving a small margin.",
"<strong>Open <a href=\"../?bg=white&amp;format=square&amp;fill=80\">Peelo with white, square, 80% fill</a></strong> and add the photo. It's processed on your device.",
"<strong>Check for missing pieces.</strong> If a stud or a small charm has disappeared, untick <em>Keep main subject only</em>.",
"<strong>Zoom in on the edges</strong> with the before/after slider. In <em>Refine edges</em>, use a small <em>Restore</em> brush along chains and a small <em>Erase</em> brush inside ring holes and links.",
"<strong>Download</strong> a JPG for a white listing photo, or a PNG if you need transparency.",
],
faqs=[
("Why did part of my necklace chain disappear?", "Thin chains are only a pixel or two wide when the AI looks at the whole photo, so it can miss sections. Crop the photo closer to the piece before adding it, use a small Restore brush in Refine edges, or try the Plain background method if the chain contrasts with a plain backdrop."),
("Why is there background left inside my ring?", "Peelo fills very small enclosed gaps so solid products don't get speckled holes, and a small ring hole can be filled the same way. Use Refine edges, choose Erase, turn the brush size down and paint over the gap."),
("One of my earrings vanished. What happened?", "\"Keep main subject only\" removes small separate shapes that look like leftover specks or text. Untick it when you photograph several small pieces together."),
("What backdrop is best for photographing jewelry?", "A plain, matte one that contrasts with the piece: light for gold and dark stones, mid-grey or dark for silver, diamonds and pearls. Soft, even light matters as much as the colour."),
("Does Peelo add shadows or reflections?", "No. It removes the background and can place the piece on white, a colour, a blurred copy of the original or your own image, but it doesn't create shadows or reflections."),
("Is my photo uploaded?", "No. Peelo runs in your browser on your own device, and the cutout is made from your original photo at full resolution, up to 16 MP."),
],
),
]
