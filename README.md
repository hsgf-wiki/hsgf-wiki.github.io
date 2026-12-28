# Hot Shots Golf Fore! Wiki

By **nawid03** and **GreatSymphonia**. See [credits](docs/credits.md).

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

## Preview

    pip install -r requirements.txt
    mkdocs serve
