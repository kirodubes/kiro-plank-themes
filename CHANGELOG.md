# Changelog — kiro-plank-themes

## 2026.12.12

### What Changed
- New package: the 200 Plank dock themes that `kiro-dot-files` used to ship, split out into a package of their own,
  and reworked for **plank-reloaded** (the maintained Plank fork). The KiroTux XFCE premium app uses them as dock
  designs; `kiro-dot-files` now depends on this package, so nothing goes missing on an update.
- 23 themes that plank-reloaded drew as plain defaults now show as designed again.

### Technical Details
- Checked every `dock.theme` / `hover.theme` against plank-reloaded 0.11.179's own Default theme (section names,
  keys, colour `r;;g;;b;;a` and number formats): 85 of 257 files had issues, 0 after the rework.
- Renamed the pre-Plank-0.10 sections `[PlankDrawingTheme]` → `[PlankTheme]` and `[PlankDrawingDockTheme]` →
  `[PlankDockTheme]` (dropped when the new name was already there); dropped `[PlankDrawingThemeRenderer]`.
- Fixed `lideTime` → `SlideTime` (Glassient Prime, Glassient Trend), alpha 300 → 255 (cyberpunkcerulean,
  cyberpunkteal, cyberpunktiger), `.5` → `0.5` (Chameleon), trailing tabs/spaces after values; removed 14 `*~`
  editor backups.
- Theme folder names are unchanged, so a theme a user picked keeps working.
- Tested on the kirotux-xfce QEMU VM with plank-reloaded-git 0.11.179: Camilaes, DarkPanel, Froyo,
  ElementaryPantheon (reworked), Kiro, Glassient Prime and cyberpunkteal render.

- Later the same day (Erik: "some themes start with a # so they come first can we remove the #"): renamed the six
  `#Electro - …` and six `#Window-…` themes without the `#`, so they sort with the rest. A dock that was set to one
  of the old names shows Plank's default theme until the theme is picked again.

- `tests/check_themes.py`: the plank-reloaded check as a script (reference keys built in, exit 1 on a problem);
  200 themes, 0 problems.

### Files Modified
- `usr/share/plank/themes/` (200 themes), README.md, CHANGELOG.md, CLAUDE.md, LICENSE, setup.sh, up.sh, .gitignore
