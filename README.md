# The World in One Day — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/revvtenebrae/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/revvtenebrae/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world's news of Sunday 6 December 2026:
an illustrated newspaper front page, "THE WORLD IN ONE DAY", with 32
stories across 6 regions — every one happened, or was first reported,
that Sunday. A gold DATE CHECK strip states the date guarantee, a
region-count bar breaks the day down by region, and a world map panel
with numbered markers shows where the seven big stories happened.

The lead story is Israel saying it killed Nafiz Sabih, head of Hamas's
armed wing, in an overnight strike on Gaza City. Six more stories get
illustrated cards — the Reko Diq mine attack in Pakistan (8 hostages
killed, Barrick suspends work), a US F-16 down near the Strait of
Hormuz with the pilot rescued by an uncrewed drone boat (US officials
now say an Iranian missile is the likely cause; Tehran blames friendly
fire), the execution of Nidal Hasan by firing squad at Fort Hood (the
first US military execution since 1961), Gadi Eisenkot's Sunday-night
deadline to form an Israeli government, 12 dead in Russian strikes on
Ukraine with the Kaniv dam targeted, and Adama Barrow leading the count
in Gambia's presidential election. Below the map, "THE WORLD IN BRIEF"
carries 25 more sourced stories, the first five with small drawn scenes,
including Northern Cyprus voting for its 50-seat parliament and Iran's
claim that five tankers caught fire in the Strait of Hormuz. A closing
strip carries the day's market numbers: Bitcoin, Ether, Nasdaq, Nikkei,
Brent and gold.

## The 32 stories

Lead: Hamas military chief killed in Gaza (Reuters / AP).
Grid: Reko Diq hostages killed (AP / Barrick); F-16 down near Hormuz,
pilot saved (WSJ / CENTCOM); Hasan executed by firing squad (CNN / US
Army); Eisenkot deadline ends tonight (Reuters); Ukraine: 12 dead,
dam targeted (Horizon / AP); Gambia counts: Barrow leads (IEC /
Alkamba Times).
Briefs: Meta bars 1.54m teen accounts in Australia (Reuters); Hadjar
takes first F1 pole in Abu Dhabi (Reuters); Papua unrest toll rises
to 62 (AP); Senegal president visits Bargny families (Horizon);
three migrants die in the Channel in 2 days (Horizon); surfer killed
by shark in New South Wales (Horizon); France halves Russian tourist
visas (Horizon); Houthis threaten Riyadh tower and Aramco HQ
(Horizon); Hezbollah launches political campaign (Horizon); Machado
convoy stoned in Venezuela (Horizon); DRC fighting nears Uvira
(Horizon); UK may back NATO shooting down Russian missiles (Le
Monde); CIA: Russia won't end Ukraine war this winter (SCMP);
Lavrov: Moscow will 'never' accept Ukraine in NATO (Politico);
China fires water cannon at Philippine boat (The Hindu); Madagascar
seeks arrest of ex-president Rajoelina (Jeune Afrique); NZ Labour
wins second election recount (Straits Times); MI6 chief warns of
'catastrophic' AI risks (ABC); search for MH370 resumes (Straits
Times); Sri Lanka arrests 120 in online-scam raids (Straits Times);
Ecuador floods kill 1, three missing (Al Jazeera); Azores floods
injure 5, displace dozens (Al Jazeera); three die as market
collapses in East Java (The Hindu); Northern Cyprus votes: 227,642
choose 50 MPs (Bosphorus News); Iran claims 5 tankers on fire in
Hormuz (IRGC / Reuters).

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) verifies the bundled
`entry.png` — PNG magic, chunk CRCs, IHDR geometry 1024x1024, the
decompressed pixel-data size, and its recorded sha256 — then copies
it to the output directory as `entry.png`. Both runs write the same
bytes.
