# F1 Grand Prix winners: when the wins came in their careers

A connected dot plot of every driver who has won a Formula 1 World Championship Grand Prix (1950–2026).
Each row is one career, counted in races, with four dots: first race, first win, last win and last race.

Inspired by Steve Wexler's [“A better way to connect the dots”](https://www.datarevelations.com/a-better-way-to-connect-the-dots/).

## Files

- `index.html` — the whole site: chart code and data in one file (uses [d3](https://d3js.org) from a CDN).
- `data/f1_winners.json` — the computed rows, one per driver.
- `scripts/fetch.py` — downloads every race winner and their full race history from the [Jolpica F1 API](https://github.com/jolpica/jolpica-f1).
- `scripts/compute.py` — turns that into first race / first win / last win / last race, every win and an active flag per driver.
- `scripts/template.html` — the page template; the data is filled into `index.html` from it.

## Notes on counting

Races are World Championship rounds in which the driver appears in the official results, in date order.
The Indianapolis 500 rounds of 1950–1960 are left out, so drivers whose only win was the Indy 500 are not shown.

## Updating after a new season

```bash
cd scripts && python3 fetch.py && python3 compute.py
```

Then copy the new `f1_winners.json` into `data/` and replace `__DATA__` in `scripts/template.html` with its `rows` to rebuild `index.html`.

Data: Jolpica F1 (Ergast-compatible archive).
