# Design source files

HTML/CSS generators used to build the client graphics (rendered with headless Chrome via Playwright).

- `freehaven/` — Freehaven Materials Dec 2026 campaign (15 designs). `prep.py` crops/grades photos and builds sky masks into `img/`; `gen.py` defines every layout; `render.py` renders to PNG (`DSF=2` for 2160x2700).
- `lake-materials-2026/` — Lake Landscape & Mason year-round materials posts (pavers, bulk, mason, stone, sand, delivery). `gen.py` defines the layouts (paths are relative to the folder); `render.py` renders to `out/` (`DSF=2` for 2160x2700).
- `royal-bike-build-2026/` — Royal Waste Services Bike Build Family Event recap set (hero + 5 info posts). `gen.py` defines layouts; `render.py` renders (`DSF=2` for 2160x2700).
- `holiday-2026/` — Christmas Eve / New Year's Eve posts for Freehaven, A Lot Group and Lake. `hol.py` imports Freehaven helpers from `gen.py`.

Note: scripts use absolute paths from the original workspace (/home/claude/fh, /home/claude/hol); copy folders back there or adjust paths before re-running.
