#!/usr/bin/env python3
"""Check every Plank theme in this repo against what plank-reloaded reads; exit 1 when one is wrong.

Run before every commit:  python3 tests/check_themes.py
The reference is plank-reloaded 0.11.179's own Default theme (sections, keys and value kinds), built in here so the
check needs no Plank installed. Also refuses names starting with "#" (they sort first), editor backups (*~) and the
name of Erik's former distro.
"""

import re
import sys
from pathlib import Path

THEMES = Path(__file__).resolve().parent.parent / "usr" / "share" / "plank" / "themes"
COLOR, NUMBER, BOOL = "color", "number", "bool"
REFERENCE = {
    "PlankTheme": {
        "TopRoundness": NUMBER, "BottomRoundness": NUMBER, "LineWidth": NUMBER, "OuterStrokeColor": COLOR,
        "FillStartColor": COLOR, "FillEndColor": COLOR, "InnerStrokeColor": COLOR,
    },
    "PlankDockTheme": {
        "HorizPadding": NUMBER, "TopPadding": NUMBER, "BottomPadding": NUMBER, "ItemPadding": NUMBER,
        "SeparatorPadding": NUMBER, "IndicatorColor": COLOR, "IndicatorSize": NUMBER, "IndicatorStyle": NUMBER,
        "IconShadowSize": NUMBER, "UrgentBounceHeight": NUMBER, "LaunchBounceHeight": NUMBER, "FadeOpacity": NUMBER,
        "ClickTime": NUMBER, "UrgentBounceTime": NUMBER, "LaunchBounceTime": NUMBER, "ActiveTime": NUMBER,
        "SlideTime": NUMBER, "FadeTime": NUMBER, "HideTime": NUMBER, "GlowSize": NUMBER, "GlowTime": NUMBER,
        "GlowPulseTime": NUMBER, "UrgentHueShift": NUMBER, "ItemMoveTime": NUMBER, "CascadeHide": BOOL,
        "BadgeColor": COLOR, "BadgeStyle": NUMBER, "BadgeTextColor": COLOR, "ActiveItemStyle": NUMBER,
        "ActiveItemColor": COLOR,
    },
}
_COLOR_RE = re.compile(r"^(\d{1,3});;(\d{1,3});;(\d{1,3});;(\d{1,3})$")
_NUMBER_RE = re.compile(r"^-?\d+(\.\d+)?$")
_OLD_NAME = re.compile(r"arco" + r"linux", re.IGNORECASE)


def check_value(kind, value):
    """Return an error text for value of kind, or None."""
    if kind == COLOR:
        m = _COLOR_RE.match(value)
        if not m or any(int(part) > 255 for part in m.groups()):
            return f"bad colour {value!r}"
    elif kind == NUMBER and not _NUMBER_RE.match(value):
        return f"bad number {value!r}"
    elif kind == BOOL and value not in ("true", "false"):
        return f"bad true/false {value!r}"
    return None


def check_file(path):
    """Return the problems of one dock.theme / hover.theme."""
    problems, section, sections = [], None, set()
    for n, raw in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1]
            sections.add(section)
            if section not in REFERENCE:
                problems.append(f"line {n}: unknown section [{section}] (plank-reloaded ignores it)")
            continue
        if "=" not in line or section is None:
            problems.append(f"line {n}: not a key=value line")
            continue
        key, value = (part.strip() for part in line.split("=", 1))
        kind = REFERENCE.get(section, {}).get(key)
        if section in REFERENCE and kind is None:
            problems.append(f"line {n}: unknown key {section}.{key}")
        elif kind and (err := check_value(kind, value)):
            problems.append(f"line {n}: {key}: {err}")
        if raw != raw.rstrip():
            problems.append(f"line {n}: trailing whitespace")
    if path.name == "dock.theme" and "PlankDockTheme" not in sections:
        problems.append("no [PlankDockTheme] section")
    return problems


def main():
    """Check every theme; print the problems; return 1 when there is one."""
    failed = 0
    themes = sorted(p for p in THEMES.iterdir() if p.is_dir())
    for theme in themes:
        problems = []
        if theme.name.startswith("#"):
            problems.append("name starts with # (sorts before every other theme)")
        if _OLD_NAME.search(theme.name):
            problems.append("name uses the former distro's name")
        if not (theme / "dock.theme").is_file():
            problems.append("no dock.theme")
        for f in sorted(theme.iterdir()):
            if f.name.endswith("~"):
                problems.append(f"editor backup {f.name}")
            elif f.suffix == ".theme":
                problems += [f"{f.name}: {p}" for p in check_file(f)]
            if f.is_file() and _OLD_NAME.search(f.read_text(encoding="utf-8", errors="replace")):
                problems.append(f"{f.name}: mentions the former distro's name")
        if problems:
            failed += 1
            print(f"{theme.name}:")
            for p in problems:
                print(f"  {p}")
    print(f"{len(themes)} themes checked, {failed} with problems")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
