# Case study photos

Slides 9–14 separate original references, digital revisions, and physical checks. The clock source is Pluto’s [original sticky-note photo](https://discord.com/channels/1476399253290094624/1572674298303488000/1572676419593703495). The [Badgeware concept image](https://discord.com/channels/1476399253290094624/1576777313897554075/1576777921689817269) is a design reference, not a photo of the build. Images labelled CAD are renders or inspection views.

To add physical evidence, put a verified photo in `deck/assets/` as `<project>-print.jpg` (PNG also works) and rebuild with `uv run --with python-pptx --with pillow deck/build_deck.py`. Project names are `clock`, `inmoov`, `cyberdeck`, `growbot`, `basketball-chair`, and `deckrail`. Update the slide caption and speaker notes with the exact revision and what the test showed. A fit coupon, a failed print, and a finished assembly are different outcomes; label them accordingly.
