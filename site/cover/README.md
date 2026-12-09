Source for the book cover and share image. To re-render after a change (needs Node and Playwright):

    python3 site/cover/cover_art.py
    node site/cover/shot.js cover.html 1600 2560 images/cover.png
    node site/cover/shot.js cover-scene.html 1600 2560 /tmp/scene.png   # then keep the part from 44% down as images/cover-scene.png (phone homepage)
    python3 site/cover/og_art.py
    node site/cover/shot.js og.html 1200 630 images/og-image.png

Then bump `?v=` on IMAGE in tools/seo.py so social sites refetch the share image.

The title changed on 2026-12-06 to The Liar and the Little Monster (names in red and green). The cover (2026-12-04) is drawn by site/cover/cover_art.py, which writes cover.html with the same drawing helpers as the book (tools/draw_devil_v3.py): a man kicks the Little Monster out the front door while the Liar runs off down the path. The navy shield cover it replaced is in archive/cover/2026-12-04-navy-shield/.


The share image (2026-12-06, nomoremonster.com) is the kick-out scene (images/cover-scene.png) with "No More Monster" in big type, everything inside the middle square so it survives the square crop WhatsApp and other apps apply.
