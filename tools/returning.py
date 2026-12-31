"""Who and what came back from Hot Shots Golf 3, for the facts on golfer, caddie and course pages. The page itself is docs/game/returning.md.

North America: read from the Hot Shots Golf 3 disc (SCUS-97130), whose menu pictures have every name.
Japan: https://ja.wikipedia.org/wiki/みんなのGOLF4
"""
GAME = "Hot Shots Golf 3"
JAPAN = "Minna no Golf 3"
GOLFERS = {name: GAME for name in ("Tiffany", "Lin", "Kamala", "Toni", "T-Bone", "Zeus", "Louise")}
GOLFERS |= {"Hubert": f"{GAME}, as a caddie", "Mel": f"{GAME}, as a caddie. He was a golfer in Hot Shots Golf 2"}
GOLFERS |= {name: JAPAN for name in ("Nanako", "Gonzou", "Shark", "Gloria", "Rin", "Rose")}
GOLFERS |= {name: f"Minna no Golf 2. A caddie in {JAPAN}" for name in ("Suzuki", "Hitomi", "Leila", "Cougar")}
GOLFERS |= {name: "Minna no Golf 2" for name in ("Sylvia", "Vader")}
CADDIES = {name: GAME for name in ("Bertha", "Sophie")}
COURSES = {number: GAME for number in range(1, 6)}


def row(found, key, page):
    """The table row, or an empty one that the pages leave out. page = the way to returning/ from that page."""
    return (f'<a href="{page}">Returned from</a>', found.get(key, ""))
