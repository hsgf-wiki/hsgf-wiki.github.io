"""mkdocs hook: player, golfer and caddie pages aren't in the menu, so they show the menu of the page that lists them."""
LISTS = {"leaderboards/players/": "leaderboards/players/index.md", "game/golfers/": "game/golfers.md", "game/caddies/": "game/caddies.md"}
marked = []


def on_page_context(context, page, config, nav):
    for folder, home in LISTS.items():
        if page.file.src_uri.startswith(folder) and page.file.src_uri != home:
            marked.append(next(p for p in nav.pages if p.file.src_uri == home))
            marked[-1].active = True
    return context


def on_post_page(output, page, config):
    while marked:
        marked.pop().active = False
    return output
