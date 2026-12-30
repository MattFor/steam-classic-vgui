# Classic VGUI

[![CI](https://github.com/MattFor/steam-classic-vgui/actions/workflows/ci.yml/badge.svg)](https://github.com/MattFor/steam-classic-vgui/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MattFor/steam-classic-vgui)](https://github.com/MattFor/steam-classic-vgui/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

The maintained successor of OldSteam: the olive look of old Steam on today's Steam client, as a Millennium theme.

![Classic VGUI on four Steam views: the library home, a game page, a store page and the Settings window.](docs/images/showcase.png)

**[vgui.mattfor.com](https://vgui.mattfor.com/)** shows a Steam page with and without the theme, in three palettes.

## Features

- The library, downloads, settings, game properties, friends list, chat, menus, notifications and in-game overlay in the olive VGUI look, with their hover and selected states.
- Store, community and checkout pages recoloured from Steam's own stylesheets, so every button, tab and panel state follows the palette.
- Profiles with their own background or theme keep the look their owner chose.
- Steam's logos and artwork stay, tinted to the palette.
- Four palettes: olive, the dark grey of Steam in 2010, the grey of Source games, or your own colours.
- Options in Millennium for the library, avatars and chat, such as the text size of the game list or a home page without What's New.

![The pointer moves over the menus, tabs, title bar buttons, Play button and game list, and each one turns maize.](docs/images/hover.gif)

## Requirements

- Steam
- [Millennium](https://steambrew.app) 3.7.0 or later

## Install

Clone the theme into Millennium's themes folder, then open Steam → Millennium → Themes and pick Classic VGUI. Without Git, extract the zip from the latest [release](https://github.com/MattFor/steam-classic-vgui/releases/latest) into that folder. If Steam is installed elsewhere, use the folder that Show in folder opens for any theme in Millennium.

### Linux

```sh
cd ~/.local/share/Steam/millennium/themes
git clone https://github.com/MattFor/steam-classic-vgui.git
```

With Flatpak Steam, clone into `~/.var/app/com.valvesoftware.Steam/.local/share/Steam/millennium/themes`.

### Windows

In PowerShell:

```powershell
cd "C:\Program Files (x86)\Steam\millennium\themes"
git clone https://github.com/MattFor/steam-classic-vgui.git
```

## Usage

The options are under Steam → Millennium → Themes → Classic VGUI. To change the theme, edit the files under `css/`, then:

```sh
python3 tools/bundle.py          # join css/ into the three files Millennium loads
python3 tools/bundle.py --check  # fail when a joined file is out of date
python3 tools/gate.py            # copy the profile rule into the hand-written web stylesheets
uv run --with tinycss2 tools/recolor.py tools/recolor-sources.txt > css/webkit/recolor.css  # rebuild the web layer
```

Reload Steam's UI after each change. How the files fit together and what to do after a Steam update: [docs/editing.md](docs/editing.md).

### Help

Ask on [Discord](https://discord.gg/T2yNra8A9x) or open an [issue](https://github.com/MattFor/steam-classic-vgui/issues). **[Want to leave a tip? Check out my Ko-fi](https://ko-fi.com/mattfor)**.

## License

MIT, see [LICENSE](LICENSE). By [MattFor](https://github.com/MattFor).

### Credits

- [MapleAtMorning](https://github.com/MapleAtMorning): [OldSteam](https://github.com/MapleAtMorning/OldSteam-Theme), the theme this one is built on. Used with permission.
- naii\_ ([eyedine2](https://github.com/eyedine2)): [Classic Steam Library](https://github.com/eyedine2/Classic-Steam-Library), the fallback colours and the scrollbar, checkbox and dropdown images. Used with permission.
- [Ungstein](https://github.com/ungstein): [OG-Steam](https://github.com/ungstein/OG-Steam), the original classic skin and its palette.
- ShadowMonster99: help with the Millennium integration of OldSteam.
- LaserFlash: the wait-for-element script.
- Valve: `images/steam_logo.svg` is the Steam logo.
