"""Hand-picked "Related guides" for each Peelo guide: slug -> [(slug, why it's related)].
gen_guides.py renders these above the full guide list and fails if a slug doesn't exist."""
R = {
    "remove-bg-alternative": [
        ("remove-bg-shutting-down", "what happened to credits, invoices and the API"),
        ("canva-background-remover-free-alternative", "what Canva's remover costs and where free accounts stop"),
        ("remove-background-full-resolution-free", "why Peelo can export full resolution without charging"),
        ("remove-background-without-uploading", "how in-browser processing works and how to verify it"),
    ],
    "remove-bg-shutting-down": [
        ("remove-bg-alternative", "Peelo, Canva and Photoroom compared side by side"),
        ("canva-background-remover-free-alternative", "if you landed in Canva and hit the paid plan"),
        ("bulk-background-remover", "if you relied on remove.bg for batches"),
        ("ebay-white-background-photos", "if you used remove.bg for marketplace listing photos"),
    ],
    "white-background-amazon-product-photo": [
        ("remove-background-shopify-product-photos", "the same photos, sized and padded for your own store"),
        ("ebay-white-background-photos", "if you list the same items on eBay, without installing an app"),
        ("bulk-background-remover", "do a whole catalogue with one set of settings"),
    ],
    "remove-background-for-etsy": [
        ("remove-background-shopify-product-photos", "square product images for your own store"),
        ("white-background-amazon-product-photo", "the stricter pure-white main image rules"),
        ("bulk-background-remover", "process a whole shop's photos in one run"),
    ],
    "remove-background-shopify-product-photos": [
        ("white-background-amazon-product-photo", "if you sell on Amazon too"),
        ("ebay-white-background-photos", "if you sell on eBay too"),
        ("remove-background-for-etsy", "if you sell on Etsy too"),
    ],
    "transparent-background-logo": [
        ("remove-white-background", "white backgrounds on scans and product shots too"),
        ("make-background-transparent", "for photos rather than flat artwork"),
        ("remove-background-from-signature", "the same technique for a photographed signature"),
    ],
    "remove-background-from-signature": [
        ("transparent-background-logo", "the same technique for flat artwork"),
        ("remove-white-background", "other images on white paper or backgrounds"),
        ("remove-background-without-uploading", "why a signature shouldn't go to a server"),
    ],
    "remove-background-without-uploading": [
        ("remove-background-from-signature", "a good example of an image to keep private"),
        ("linkedin-headshot-background", "tidy a photo of yourself without uploading it"),
        ("remove-background-full-resolution-free", "why running on your device also means free full resolution"),
    ],
    "linkedin-headshot-background": [
        ("remove-background-without-uploading", "how your photo stays on your device"),
        ("remove-background-full-resolution-free", "keep your headshot sharp"),
        ("make-background-transparent", "if you'd rather place it on your own background"),
        ("remove-bg-alternative", "how Peelo compares with Canva and Photoroom"),
    ],
    "remove-background-pet-photo": [
        ("make-background-transparent", "transparent PNGs for stickers and gifts"),
        ("remove-background-full-resolution-free", "keep enough resolution for prints"),
        ("remove-background-car-photo", "another subject with tricky edges and shadows"),
    ],
    "remove-background-car-photo": [
        ("remove-background-full-resolution-free", "keep your listing photos at full resolution"),
        ("bulk-background-remover", "several photos of one car, same settings"),
        ("make-background-transparent", "a transparent PNG to place on your own background"),
    ],
    "remove-background-full-resolution-free": [
        ("remove-background-without-uploading", "what running on your device means for privacy"),
        ("remove-bg-alternative", "how this compares with paid HD downloads elsewhere"),
        ("make-background-transparent", "the simplest way to try it"),
        ("remove-background-car-photo", "large listing photos where full size matters"),
    ],
    "bulk-background-remover": [
        ("white-background-amazon-product-photo", "the settings for Amazon main images"),
        ("ebay-white-background-photos", "the settings for eBay listings, resized to 1600 px"),
        ("remove-background-for-etsy", "the settings for Etsy listings"),
        ("remove-background-car-photo", "windows, shadows and how many photos a car listing needs"),
    ],
    "make-background-transparent": [
        ("remove-white-background", "if your background is plain white"),
        ("transparent-background-logo", "if it's a logo or flat artwork"),
        ("canva-background-remover-free-alternative", "if you need the PNG for a Canva design"),
        ("linkedin-headshot-background", "if it's a profile photo: framing, colours and hair"),
        ("remove-background-full-resolution-free", "why your PNG stays at full resolution"),
    ],
    "remove-white-background": [
        ("transparent-background-logo", "avoid white halos around logos"),
        ("remove-background-from-signature", "signatures photographed on paper"),
        ("make-background-transparent", "for photos with a busier background"),
    ],
    "ebay-white-background-photos": [
        ("white-background-amazon-product-photo", "Amazon's stricter pure-white main image rules"),
        ("bulk-background-remover", "a whole folder of listing photos, resized to 1600 px"),
        ("mercari-listing-photos-background", "if you crosslist to Mercari, where a blurred background may beat white"),
        ("vinted-listing-photos-background", "if you crosslist clothing to Vinted, where labels and flaws matter more than the backdrop"),
        ("remove-background-iphone-heic-photo", "if your iPhone photos won't open (HEIC)"),
    ],
    "mercari-listing-photos-background": [
        ("ebay-white-background-photos", "a white square for the same item on eBay"),
        ("poshmark-cover-photo-background", "a 3:4 portrait cover for the same item on Poshmark"),
        ("bulk-background-remover", "the same background on several listing photos at once"),
        ("vinted-listing-photos-background", "a clean first photo for the same item on Vinted"),
        ("remove-background-iphone-heic-photo", "if your iPhone photos won't open (HEIC)"),
    ],
    "poshmark-cover-photo-background": [
        ("ebay-white-background-photos", "crosslisting the same item on eBay"),
        ("depop-photo-background", "a square cover on white for the same item on Depop"),
        ("mercari-listing-photos-background", "crosslisting to Mercari, with a blurred rather than white background"),
        ("vinted-listing-photos-background", "crosslisting to Vinted: clean up the first photo, keep labels and flaws as shot"),
        ("remove-background-iphone-heic-photo", "if your iPhone photos won't open (HEIC)"),
    ],
    "depop-photo-background": [
        ("poshmark-cover-photo-background", "a 3:4 portrait cover for the same item on Poshmark"),
        ("mercari-listing-photos-background", "crosslisting to Mercari, where a blurred background may beat white"),
        ("bulk-background-remover", "the same background and square framing on several photos at once"),
        ("vinted-listing-photos-background", "crosslisting to Vinted, which cares more about labels and flaws than the backdrop"),
        ("remove-background-iphone-heic-photo", "if your iPhone photos won't open (HEIC)"),
    ],
    "vinted-listing-photos-background": [
        ("depop-photo-background", "a square cover on white for the same item on Depop"),
        ("poshmark-cover-photo-background", "a 3:4 portrait cover for the same item on Poshmark"),
        ("bulk-background-remover", "the same background on several first photos at once"),
        ("ebay-white-background-photos", "a white square for the same item on eBay"),
        ("remove-background-iphone-heic-photo", "if your iPhone photos won't open (HEIC)"),
    ],
    "canva-background-remover-free-alternative": [
        ("remove-bg-alternative", "Peelo, Canva and Photoroom compared side by side"),
        ("make-background-transparent", "more on getting a clean transparent PNG"),
        ("transparent-background-logo", "if the thing you're cutting out is a logo"),
    ],
    "remove-background-iphone-heic-photo": [
        ("ebay-white-background-photos", "white listing photos for eBay once you have a JPG"),
        ("poshmark-cover-photo-background", "a 3:4 portrait cover for Poshmark"),
        ("bulk-background-remover", "several converted photos with one set of settings"),
    ],
}
