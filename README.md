[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/xinyao904575755-lang/news-image-20261207-4usd/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/xinyao904575755-lang/news-image-20261207-4usd/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

# The World in One Day — Monday, 7 December 2026

An entry for the make.fun bounty
[Today's News in One Image: sum up Monday 7 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202):
"Build a program that writes ONE newspaper-style image summing up Monday
7 December 2026's world news."

The image is a newspaper-style front page, **1024 × 1024 px**, summing up
six of the day's biggest world stories. Every main story is dated
7 December 2026 by the source named on the page; the two older items sit in
a strip clearly labelled "BACKGROUND — 6 DECEMBER 2026".

1. **16 killed in mine camp attack** — Separatist gunmen stormed the Reko
   Diq copper-and-gold mine in Balochistan, executing eight hostages; troops
   killed all seven attackers. 16 dead in all, 1,251 workers evacuated.
   (Associated Press, 7 December 2026)
2. **Rodriguez calls for calm** — Venezuela's interim president Delcy
   Rodriguez urged "a period of calm — on both sides" after government
   supporters stoned opposition leader Maria Corina Machado's convoy in
   Guanare. (Agence France-Presse, 7 December 2026)
3. **China's "brazen" space weapon test** — Adm. Samuel Paparo, the top US
   commander in the Pacific, said China fired a weapon from an orbiting
   satellite in late October to intercept a missile launched from Earth.
   (Reuters, 7 December 2026)
4. **Le Pen meets Meloni in Rome** — France's far-right leader, leading the
   polls for April's presidential vote, met Italy's prime minister to mend
   ties, then addressed her party's festival at the Circus Maximus.
   (Agence France-Presse, 7 December 2026)
5. **Lula has surgery; Bolsonaro home** — Brazil's president, 81, had a
   skin-cancer lesion removed from his arm plus eyelid surgery and returns
   to work today; ex-president Bolsonaro, 71, left hospital after 16 days
   and is back under house arrest. (Agence France-Presse, 7 December 2026)
6. **120 held in scam raid** — Police raided a suspected cyber-scam centre
   in Colombo on a tip from Chinese police, arresting 120 foreigners — 79
   Vietnamese, 39 Chinese and two Cambodians. (Agence France-Presse,
   7 December 2026)

Background (6 December 2026, labelled on the page): Israel says it killed
Hamas military chief Nafez Sabih in an overnight strike on Gaza City (AP);
results awaited in Gambia as President Adama Barrow seeks a third term (AFP).

## How it works

`render.py` (Pillow) draws the front page once, at build time, and writes
`entry.png`. `main.py` (Python 3, standard library only) copies that
pre-rendered `entry.png` to the output directory (`MAKEFUN_OUTPUT_DIR`,
`OUTPUT_DIR`, `OUTPUT_PATH`, or `/output`) as `entry.png`, mode `0644`,
and checks it is a 1024×1024 PNG under the 1 MiB cap. It needs no network
and no fonts, so the entry is fully reproducible from the files in this
repository: run `python3 render.py`, then `python3 main.py`.
