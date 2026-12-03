# Case study photos

Slide 10 uses a cropped reference photo supplied from [Chiprobot’s InMoov Petit listing on Printables](https://www.printables.com/model/1419974-inmoov-petit-part-2-of-10-chest-shoulder-and-arms). It shows the robot for context, not a test print of the foot.

Slide 3 uses [Pluto’s Tinkercad screenshots](https://discord.com/channels/1476399253290094624/1577352000713003048/1577844350275162142) of a similar clock part modeled by hand years earlier. This is not the clock selector featured in the later case study.

Slides 9–14 separate original references, digital revisions, and physical checks. The clock source is Pluto’s [original sticky-note photo](https://discord.com/channels/1476399253290094624/1572674298303488000/1572676419593703495). The [Badgeware concept image](https://discord.com/channels/1476399253290094624/1576777313897554075/1576777921689817269) is a design reference, not a photo of the build. Images labelled CAD are renders or inspection views. The [basketball chair process images](https://discord.com/channels/1476399253290094624/1577352000713003048/1577831216831406221) include a ChatGPT concept, a Rodin mesh screenshot, and two photos of the finished miniature; no slicer screenshot was supplied.

The DeckRail physical check uses [Pluto’s test-print photo](https://discord.com/channels/1476399253290094624/1577352000713003048/1577834958909734952). The exact revision and fit results weren’t specified.

To add physical evidence, put a verified photo in `deck/assets/` as `<project>-print.jpg` (PNG also works) and rebuild with `uv run --with python-pptx --with pillow deck/build_deck.py`. Project names are `clock`, `inmoov`, `cyberdeck`, `growbot`, `basketball-chair`, and `deckrail`. Update the slide caption and speaker notes with the exact revision and what the test showed when known. A fit coupon, a failed print, and a finished assembly are different outcomes; label them accordingly.
