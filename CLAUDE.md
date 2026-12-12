# CLAUDE.md — kiro-plank-themes

## Project overview

See [README.md](./README.md). 200 Plank dock themes in `usr/share/plank/themes/`, reworked for plank-reloaded.
Public: GitHub `kirodubes/kiro-plank-themes` → recipe `~/KIRO-PKG-BUILD-APPS/kiro-plank-themes` → `nemesis_repo`.

## Patterns & decisions

- **Split out of `kiro-dot-files` on 2026-12-12**; `kiro-dot-files` depends on this package. Never add Plank themes
  back to `kiro-dot-files` (pacman file conflict).
- **plank-reloaded format:** sections `[PlankTheme]` and `[PlankDockTheme]` only; colours `r;;g;;b;;a` with every
  part 0–255; numbers with a leading digit (`0.5`, not `.5`). The pre-0.10 `[PlankDrawing*]` names are ignored by
  plank-reloaded: a theme using them shows as the plain default.
- **Keep theme folder names**: users' dock settings store the name; renaming one silently resets their dock.
  Exception 2026-12-12 (Erik): the leading `#` was dropped from the 12 `#Electro - …` / `#Window-…` themes so they
  no longer sort first; a dock set to one of them falls back to Plank's default once.
- **Never use the name of Erik's former distro** (Arco…) in names, files or text (Erik, 2026-12-12); its old
  theme is now `Kiro`.
- **Spott and Mirabilis Dark - Mac are CC BY-NC-ND**: shipped exactly as received, never edited (no derivatives),
  and never used in the paid KiroTux premium app's ready-made looks (non-commercial).
- Bash scripts follow the canonical template from Kiro-HQ.

## Checks before a commit

- `python3 tests/check_themes.py` must say `0 with problems`: every theme file against plank-reloaded's Default theme
  (sections, keys, colour/number/true-false values), no `#` at the start of a name, no `*~` backups, no former distro name.
- Spott and Mirabilis Dark - Mac unchanged (`git diff` shows nothing in them).
