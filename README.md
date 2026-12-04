# news-image-20261204 — Variant C: "The World in One Day"

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akuraposo/news-image-20261204-c/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akuraposo/news-image-20261204-c/reward.svg)](https://make.fun/c/news-image-20261204)

Entry for the [news-image-20261204 competition on make.fun](https://make.fun/c/news-image-20261204):
sum up Friday 4 December 2026's world news in one 1024×1024 image.

## Concept — variant C: a big lead scene over a timeline of the day

Unlike a dense broadsheet or a map, this image is built as a newspaper
front page with a photograph-style lead and a chronological timeline:

- **Lead scene (top):** Kyiv at dusk, drawn in code — golden-domed
  church, opera house, smoke, and a row of candles. Lead story:
  **"KYIV MOURNS AS STRIKES KILL 13"** — 4 December was declared a day
  of mourning in Kyiv after two days of Russian missile and drone
  attacks on the capital.
- **Timeline (below):** the rest of the day in three bands, following
  the sun — **Morning · Asia & Pacific**, **Midday · Europe, Africa &
  the Middle East**, **Evening · The Americas** — 29 more stories,
  each with a small scene pictogram drawn in code.

**32 stories · 11 regions · 13 illustrations** (1 lead scene + 12+
pictograms). Headlines are 15px in the timeline and 32px for the lead,
so the page stays readable when the image is shown at ~510px wide.

## The image

![entry.png](entry.png)

## Stories (all first reported Friday 4 December 2026)

**Lead + sidebar (Ukraine)**
1. Kyiv mourns as strikes kill 13 — day of mourning declared (4 Dec)
2. UN: 91 nations demand return of Ukrainian children (vote 3 Dec, reported 4 Dec)
3. Germany summons the Russian envoy — Kyiv embassy damaged (reported 4 Dec)

**Morning · Asia & Pacific**
4. Unrest kills 38 in Papua amid protests (reported 4 Dec)
5. India: Parliament passes women's reservation bills (4 Dec)
6. Syrian naval chief killed in Saudi exercise (reported 4 Dec)
7. AI "proves" Riemann Hypothesis, $1m prize in doubt (reported 4 Dec)
8. South Korea bets big on EVs to 2030 (4 Dec)
9. Indonesia: Anti-graft day marked in five provinces (4 Dec)
10. Abhishek Sharma stars as Punjab rout Mumbai (4 Dec)
11. Nepal flood toll rises to 5,366 (4 Dec)
12. Myanmar bus crash kills 24 (reported 4 Dec)
13. Gukesh draws, trails Sindarov 4.5–2.5 — World Chess, Game 7 (reported 4 Dec)

**Midday · Europe, Africa & the Middle East**
14. Magnitude 5.5 quake shakes central Turkey (4 Dec)
15. EU summer weather losses hit €112bn (study, 4 Dec)
16. UK asylum rules "could cost £1bn" (4 Dec)
17. German EV sales pass hybrids in November (4 Dec)
18. Norway moves to axe Nobel committee chief (4 Dec)
19. Strongest El Niño on record set to peak (UN, 4 Dec)
20. UN chief: stop blocking aid to Gaza; child drowns in floods (4 Dec)
21. Palestinians light Christmas tree (4 Dec)
22. Pakistan PM to visit Tehran on Friday (4 Dec)
23. DRC–Uganda rift strains joint operations (4 Dec)
24. Eisenkot faces 6 Dec deadline to form govt (4 Dec)
25. Israel approves Gaza stabilisation force (reported 4 Dec)

**Evening · The Americas**
26. Amazon crime reaches 423 municipalities (study, 4 Dec)
27. Ecuador condemns murder of journalist Tomás Beltrán (4 Dec)
28. Second Oregon dairy worker catches H5N1 (4 Dec)
29. Court clears execution of Fort Hood gunman (4 Dec)
30. Nvidia chief grilled in US Senate (hearing 3 Dec, reported 4 Dec)
31. Rubio warns Ukraine war could spill over (4 Dec)
32. Québec tables its own eviction bill (4 Dec)

Sources: Al Jazeera, AP, Reuters, BBC, Arab News, Dumpling News,
The Guardian, Jagran Josh. Stories dated 3 Dec above are included only
where they were first reported on 4 December; nothing in the image is
about a day before 4 December 2026.

## How it is built

- `render.py` — draws the whole image from scratch with Pillow
  (no copied artwork, no network, no randomness). Run it to regenerate
  `entry.png`.
- `main.py` — stdlib-only entrypoint: re-renders via `render.py` when
  Pillow is available, otherwise copies the bundled `entry.png`.
  Either path writes byte-identical output on repeated runs.
- `entry.png` — the rendered 1024×1024 image (under 1 MiB).

```sh
python3 render.py entry.png        # regenerate the image
MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

## Licence

MIT — see [LICENSE](LICENSE).
