# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.1] - 15:22 CET 22-12-2026

### Changed

- Buttons, menus, chat tabs and the list of settings pages are flat, without gradients. ([#3](https://github.com/MattFor/steam-classic-vgui/issues/3), reported by [@WXLR56](https://github.com/WXLR56))

### Fixed

- Name in the title bar shows status again: bright when online, maize in a game, dim when away or offline. Picture is greyed out when offline or invisible. The status line next to the picture stays when the lines of friends are off. ([#3](https://github.com/MattFor/steam-classic-vgui/issues/3), reported by [@WXLR56](https://github.com/WXLR56))

## [1.2.0] - 03:35 CET 22-12-2026

### Added

- Palettes: Olive, Dark (the Steam of 2010), Grey (the windows of Source games) and Custom, with seven colour pickers.
- Options to hide What's New and the announcements button, and to show workshop and guide pictures in their own colours.
- Sliders for the text size of the game list and for how visible uninstalled games are.

### Changed

- The options are in three tabs: Look, Library and Friends.
- Olive colours in the panel with the theme options.

### Fixed

- The Play, Install and Update buttons, the link bar and the activity boxes of a game page have their borders again. ([#2](https://github.com/MattFor/steam-classic-vgui/issues/2), reported by [@WXLR56](https://github.com/WXLR56))
- The help button next to Community Content shows its question mark.
- The titles of the Points Shop are readable.
- Unread topics, awards, review thumbs and the 100% medal are no longer blue.
- The bottom bar was at the top of Millennium's settings page.

## [1.1.0] - 01:14 CET 22-12-2026

### Added

- Olive colours for reviews, guides, community messages, notification settings, gift cards, curators, family management and people search.
- Olive colours for the featured post, open posts and workshop panel of a game page, and for the Remote Play windows.
- Links to Ko-fi and the Discord server in Millennium.

### Changed

- The stylesheet for store and community pages is a fifth smaller.

### Fixed

- The title bar buttons keep the same edge and size when you hover over them. ([#1](https://github.com/MattFor/steam-classic-vgui/issues/1), reported by [@WXLR56](https://github.com/WXLR56))
- Steam restyles less when the pointer moves over the menus and tabs. ([#1](https://github.com/MattFor/steam-classic-vgui/issues/1), reported by [@WXLR56](https://github.com/WXLR56))
- An avatar with a frame shows again next to the reply box.
- The marker of the open account page is maize, not blue, and the title band ends above the page list.
- The report and Funny buttons on a review show their icons again.
- Guide text no longer touches the edge of its panel.

## [1.0.0] - 22:38 CET 19-12-2026

### Added

- The green look of old Steam on today's Steam client, built on OldSteam by MapleAtMorning.
- The library, downloads, settings, game properties, friends and chat, menus, notifications and the in-game overlay in the olive VGUI look.
- Store, community and checkout pages in the same colours, from Steam's own stylesheets.
- Profiles with their own background or theme keep their look.
- Works with the current Steam client through Millennium 3.7.0 or later.

[1.2.1]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.2.1
[1.2.0]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.2.0
[1.1.0]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.1.0
[1.0.0]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.0.0
