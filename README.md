# The World in One Day — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/revvtenebrae/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/revvtenebrae/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world's news of Sunday 6 December 2026:
an illustrated newspaper front page, "THE WORLD IN ONE DAY", with 32
stories across 6 regions — every one happened, was first reported, or
was scheduled that Sunday, and a red DATE CHECK box at the bottom
names the big stories left out because they happened on other days
(Fort Hood, Reko Diq, the F-16 loss). A timeline strip, a big-number
strip and a region-count bar break the day down; every story is
numbered 1–32, the numbers match the pins on the world map, every big
card carries a HOW SURE tag (CONFIRMED / REPORTED / CLAIM / OFFICIAL
/ TODAY / COUNTING / DEADLINE) and a "WHY IT MATTERS" line.

The lead story is Israel saying it killed Nafiz Sabih, head of Hamas's
armed wing, in an overnight strike on Gaza City. Six more stories get
illustrated cards — Iran saying five oil tankers are on fire in the
Strait of Hormuz (tagged CLAIM, one side's claim), Gadi Eisenkot's
Sunday-night deadline to form an Israeli government, floods sweeping
cars through the streets of the Azores, 12 dead in Russian strikes on
Ukraine with the Kaniv dam targeted, Adama Barrow leading the count
in Gambia's presidential election, and the F1 season finale in Abu
Dhabi. Below the map, "THE WORLD IN BRIEF" carries 25 more sourced
stories, the first five with small drawn scenes, including Northern
Cyprus voting for its 50-seat parliament, Wall Street going to
23-hour trading, and the Doha Forum closing. A closing strip carries
the day's market numbers: Bitcoin, Ether, Nasdaq, Nikkei, Brent and
gold.

## V5 — the pictures, redrawn to Top 5 quality

V4's stories, words and layout are unchanged. What changed is the
drawing: the world map is now tan lon/lat continents on a pale-blue
sea with red numbered pins and a "MIDDLE EAST ZOOM" inset; the
tanker card shows five black tankers on fire at sunset; the
Eisenkot card shows the Knesset building with columns, a flag and a
midnight clock; the Kaniv card shows the dam wall between hills with
a river below; the F1 card shows a race car on the track under a
chequered flag; the Gambia card shows three marble voting drums;
the lead gains a moon and the Azores card gains rain. Every drawing
is original vector art made in code — the Top 5 posters were studied
for what a scene must show, never copied.

## The 32 stories

Lead: Hamas military chief killed in Gaza (Reuters / AP).
Grid: Iran says five oil tankers are on fire in Hormuz (IRGC via Al
Jazeera); Eisenkot deadline ends tonight (Reuters); floods sweep cars
through Azores streets (Al Jazeera); Ukraine: 12 dead, dam targeted
(Horizon / AP); Gambia counts: Barrow leads (IEC / Alkamba Times);
F1 finale in Abu Dhabi (Formula 1 / Reuters).
Briefs: Meta bars 1.54m teen accounts in Australia (Reuters);
N. Cyprus votes: 227,642 pick 50 MPs (Bosphorus News); Wall Street
goes 23-hour trading (Nasdaq); Doha Forum closes Sunday (AP); Gukesh
must win Game 10 for chess title (FIDE); India: 7 states ratify
women's quota (Horizon); Ladakh: Congress leads first 8-council
count (Times of India); Senegal president visits Bargny families
(Horizon); three migrants die in the Channel in 2 days (Horizon);
surfer killed by shark in New South Wales (Horizon); France halves
Russian tourist visas (Horizon); Houthis threaten Riyadh tower and
Aramco HQ (Horizon); Hezbollah launches political campaign (Horizon);
DRC fighting nears Uvira (Horizon); UK may back NATO shooting down
Russian missiles (Le Monde); CIA: Russia won't end Ukraine war this
winter (SCMP); Lavrov: Moscow will 'never' accept Ukraine in NATO
(Politico); US rebukes China over water-cannon clash (Reuters);
Madagascar seeks arrest of ex-president Rajoelina (Jeune Afrique);
NZ Labour wins second election recount (Straits Times); search for
MH370 resumes (Straits Times); Sri Lanka arrests 120 in online-scam
raids (Straits Times); Ecuador floods kill 1, three missing
(Al Jazeera); three die as market collapses in East Java (The Hindu);
Georgia take third SEC title in a row (Yahoo Sports).

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) verifies the bundled
`entry.png` — PNG magic, chunk CRCs, IHDR geometry 1024x1024, the
decompressed pixel-data size, and its recorded sha256 — then copies
it to the output directory as `entry.png`. Both runs write the same
bytes.
