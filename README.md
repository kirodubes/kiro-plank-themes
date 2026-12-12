<p align="center">
  <img src="kiro.jpg" alt="Kiro" width="220" />
</p>

# kiro-plank-themes

Two hundred themes for the [Plank](https://github.com/zquestz/plank-reloaded) dock, checked and reworked for
**plank-reloaded**, the maintained Plank fork. Glass, macOS-style, Pantheon, cyberpunk, neon, Catppuccin, Gruvbox,
Tokyo Night, Solarized and many more, plus the **Kiro** theme.

## What it ships

- `/usr/share/plank/themes/<name>/dock.theme` (and `hover.theme` where a theme has one) for 200 themes.

Every theme was checked against the keys plank-reloaded reads. Themes written for Plank before version 0.10 used
section names plank-reloaded ignores (`[PlankDrawingTheme]`, `[PlankDrawingDockTheme]`); they were renamed, so those
themes show as designed again. Out-of-range colours, a misspelled key and stray editor backup files were fixed too.

## Installation

### From `nemesis_repo` (recommended)

```ini
[nemesis_repo]
SigLevel = Never
Server = https://erikdubois.github.io/$repo/$arch
```

```bash
sudo pacman -Syu
sudo pacman -S kiro-plank-themes
```

Pick a theme in Plank's preferences (right-click the dock while holding Ctrl → Preferences → Theme), or:

```bash
gsettings set net.launchpad.plank.dock.settings:/net/launchpad/plank/docks/dock1/ theme 'Kiro'
```

### Manually

```bash
sudo cp -r usr/share/plank/themes/* /usr/share/plank/themes/
```

## Credits

The themes were made by many people in the Plank community over the years; their own notes and licences are kept
inside the theme folders (`COPYING`, `about-the-autor-*`). Collected and maintained for Kiro by Erik Dubois.

## License

GPL-3.0, see [LICENSE](LICENSE).
