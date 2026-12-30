# Hot Shots Golf Fore! Wiki

By **NawidNation**. See [credits](docs/credits.md).

## Updating from a new archive version

    python3 tools/sync_archive.py "<archive folder>"

Review the changes with `git diff`, then commit and push. The site rebuilds on
every push to `main`.

The script makes the guides, tables, codes, mods, history, archive and
changelog pages, plus the downloads. Don't edit those by hand. Edit
`docs/credits.md`, `docs/index.md` (except its "latest" line), the styles and
`mkdocs.yml` directly. New pages also need a line in `mkdocs.yml`.

It stops without writing anything if:

- a cheat file has a code that isn't on its approved list,
- a word from a guide would be lost or added, or
- the README's version line and newest history entry disagree.

## Pictures and caddie lines

The small pictures in `docs/assets/img` come from the archive. To remake them:

    nix shell nixpkgs#imagemagick -c tools/make_pictures.sh "<archive folder>"

    nix shell nixpkgs#imagemagick -c tools/make_maps.sh "<archive folder>"

`tools/make_cast.sh` makes the golfer and caddie close-ups. It says how to run it.
`docs/assets/icon.png` is the Mel icon from the Windows version.

`tools/pictures.py` says which page each one goes on.
`tools/leaderboard.py --fetch` rebuilds the Leaderboards pages with the newest speedrun.com scores.
Sony's top 100 lists of the official national tournaments are in `data/sony-rankings.csv`. Scores from anywhere else go in `data/leaderboard.csv`, one per line. Japanese names need a reading in `data/name-readings.csv`. Points and characters for speedrun.com runs go in `data/run-details.csv`.

Every YouTube link gets a player when the site is built, except on the leaderboards and golfer pages. Give each new video a title and year in `data/videos.csv`.
Big Cup scores go in `data/big-cup.csv`, and Hiro's totals are in `data/hiro-totals.csv`.
Speedrun.com has no points, so the ones shown in videos go in `data/run-details.csv` too.
`tools/corrections.py` fixes mistakes in the archive's text and shortens what another page tells in full. The sync runs it last. Put a correction to a copied page there, then run it.
`tools/discoveries.py` splits discoveries.txt into pages and holds the quick answers.
A phrase from the archive backs each answer; if it's gone, the sync stops.

The caddie lines are in `data/caddie-lines.json`. Correct a line there, then
run the sync again. The old "caddie dialogue trees" text file isn't used.

## Records the archive doesn't have yet

Add them to `EXTRA_RECORDS` in `tools/sync_archive.py`. Each one is skipped once
its video is in the archive's records.txt.

## Preview

    pip install -r requirements.txt
    mkdocs serve
