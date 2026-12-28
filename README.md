# Hot Shots Golf Fore! Wiki

By **nawid03** and **GreatSymphonia**. See [credits](docs/credits.md).

## Updating from a new archive version

    python3 tools/sync_archive.py "<archive folder>"

Review the changes with `git diff`, then commit and push. The site rebuilds on
every push to `main`. The sync stops if a cheat file has a code that isn't on
its approved list. Edit `docs/index.md` and `docs/credits.md` by hand; the
other pages are generated.

## Preview

    pip install -r requirements.txt
    mkdocs serve
