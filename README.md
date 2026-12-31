<h1 align="center"><img src="docs/images/logo.svg" alt="Classic VGUI"></h1>

<div align="center">

[![Support my work](docs/images/button-support.svg)](https://ko-fi.com/mattfor) [![Website](docs/images/button-website.svg)](https://vgui.mattfor.com/) [![Support server](docs/images/button-server.svg)](https://discord.gg/T2yNra8A9x)

The maintained successor of OldSteam: the olive look of old Steam on today's Steam client, as a Millennium theme.

</div>

![Classic VGUI on four Steam views: the library home, a game page, a store page and the Settings window.](docs/images/showcase.png)

## Features

- The library, downloads, settings, game properties, friends list, chat, menus, notifications and in-game overlay in the olive VGUI look, with their hover and selected states.
- Store, community and checkout pages recoloured from Steam's own stylesheets, so every button, tab and panel state follows the palette.
- Profiles with their own background or theme keep the look their owner chose.
- Steam's logos and artwork stay, tinted to the palette.
- Four palettes: olive, the dark grey of Steam in 2010, the grey of Source games, or custom colours.
- Options in Millennium for the library, avatars and chat, such as the text size of the game list or a home page without What's New.

![The pointer moves over the menus, tabs, title bar buttons, Play button and game list, and each one turns maize.](docs/images/hover.gif)

## Requirements

- Steam
- [Millennium](https://steambrew.app) 3.7.0 or later

## Install

1. Install [Millennium](https://steambrew.app) and start Steam.
2. Open Steam → Millennium → Themes and click "Install a theme".
3. Paste the theme ID: `FfYRkTcqvqCCKj0OJKko`
4. Pick Classic VGUI in the list.

<details>
<summary>Install with Git</summary>

Clone the theme into Millennium's themes folder, then pick it under Themes. The latest [release](https://github.com/MattFor/steam-classic-vgui/releases/latest) also has a zip for that folder.

Linux:

```sh
git clone https://github.com/MattFor/steam-classic-vgui.git ~/.local/share/Steam/millennium/themes/steam-classic-vgui
```

With Flatpak Steam, the folder is `~/.var/app/com.valvesoftware.Steam/.local/share/Steam/millennium/themes`.

Windows, in PowerShell:

```powershell
git clone https://github.com/MattFor/steam-classic-vgui.git "C:\Program Files (x86)\Steam\millennium\themes\steam-classic-vgui"
```

</details>

## Usage

The options are under Steam → Millennium → Themes → Classic VGUI. To change the theme itself, see [docs/editing.md](docs/editing.md).

Report a fault on the [support server](https://discord.gg/T2yNra8A9x) or in an [issue](https://github.com/MattFor/steam-classic-vgui/issues).

## License

MIT, see [LICENSE](LICENSE). By [MattFor](https://github.com/MattFor).

### Credits

- [MapleAtMorning](https://github.com/MapleAtMorning): [OldSteam](https://github.com/MapleAtMorning/OldSteam-Theme), the theme this one is built on. Used with permission.
- naii\_ ([eyedine2](https://github.com/eyedine2)): [Classic Steam Library](https://github.com/eyedine2/Classic-Steam-Library), the fallback colours and the scrollbar, checkbox and dropdown images. Used with permission.
- [Ungstein](https://github.com/ungstein): [OG-Steam](https://github.com/ungstein/OG-Steam), the original classic skin and its palette.
- [ShadowMonster99](https://github.com/SteamClientHomebrew/Millennium): help with the Millennium integration of OldSteam.
- [LaserFlash](https://github.com/LaserFlash): the wait-for-element script.
- [Valve](https://www.valvesoftware.com): `images/steam_logo.svg` is the Steam logo.
