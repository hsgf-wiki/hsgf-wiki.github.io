"""The golfers as on the Character Select screen: two pages of 12, in the game's order.

docs/assets/img/select has the menu's own faces (MENU06.XB, chara_chipset3: the normal outfit in the first row, the shop costume in the second), tile and frame.
"""
GOLFERS = ["Phoebe", "Mike", "Emma", "Sam", "Misaki", "Brad", "Chaos", "Regis", "Maya", "Falcon", "Renee", "Z",
           "Mel", "Allan", "Tiffany", "Kamala", "Toni", "T-Bone", "Lin", "Louise", "Zeus", "Hubert", "Ratchet", "Jak"]


def grid(link):
    """link(name) is the address each face goes to."""
    cell = lambda i: f'<a href="{link(GOLFERS[i])}"><span style="--n: {i}"></span>{GOLFERS[i]}</a>'
    return '<div class="select">' + "".join("<div>" + "".join(map(cell, range(start, start + 12))) + "</div>" for start in (0, 12)) + "</div>"
