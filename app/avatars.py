from markupsafe import Markup

PALETTE = {
    "k": "#0d1117",
    "d": "#3d444d",
    "g": "#00ff41",
    "w": "#e6edf3",
    "c": "#00e5ff",
    "r": "#ff3860",
}

AVATARS = {
    "hacker": [
        "..dddd..",
        ".dkkkkd.",
        "dkgkkgkd",
        "dkkkkkkd",
        "dkkwwkkd",
        ".dkkkkd.",
        "..dddd..",
        "...dd...",
    ],
    "skull": [
        ".wwwwww.",
        "wwwwwwww",
        "wkkwwkkw",
        "wkkwwkkw",
        "wwwkkwww",
        ".wwwwww.",
        ".wkwkwk.",
        "..wwww..",
    ],
    "robot": [
        "...r....",
        ".cccccc.",
        "cggccggc",
        "cccccccc",
        "ckkkkkkc",
        "cccccccc",
        ".cc..cc.",
        "cc....cc",
    ],
    "alien": [
        "..g..g..",
        "...gg...",
        ".gggggg.",
        "gkkggkkg",
        "gkkggkkg",
        "gggggggg",
        ".gg..gg.",
        "..g..g..",
    ],
    "ghost": [
        ".wwwwww.",
        "wwwwwwww",
        "wkkwwkkw",
        "wkkwwkkw",
        "wwwwwwww",
        "wwwwwwww",
        "wwwwwwww",
        "w.ww.ww.",
    ],
    "bug": [
        "r..rr..r",
        ".r.rr.r.",
        "..rrrr..",
        "rrkrrkrr",
        "..rrrr..",
        "rrrrrrrr",
        ".r.rr.r.",
        "r..rr..r",
    ],
}


def avatar_svg(key, size=48):
    rows = AVATARS.get(key, AVATARS["hacker"])
    rects = "".join(
        f'<rect x="{x}" y="{y}" width="1" height="1" fill="{PALETTE[c]}"/>'
        for y, row in enumerate(rows)
        for x, c in enumerate(row)
        if c != "."
    )
    return Markup(f'<svg class="av" width="{size}" height="{size}" viewBox="0 0 8 8" shape-rendering="crispEdges"><rect width="8" height="8" fill="#05080a"/>{rects}</svg>')
