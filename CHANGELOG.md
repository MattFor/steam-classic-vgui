# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.5.1] - 12:31 CET 01-01-2027

### Fixed

- Fixed regression of store search dark rows.
- Fixed regression of store text brightness on game and bundle pages.
- Fixed regression of the black bars in the trailer box on game pages.

## [1.5.0] - 10:20 CET 01-01-2027

### Added

- The startup window shows the version of the theme under its name.

### Changed

- The logo of the startup window stands at the top.
- Menus draw a line only between groups of items, not around each item.
- Profiles, the store, the community pages and the library scroll more smoothly.
- The library no longer freezes on Linux while the mouse wheel turns.
- Profiles load a stylesheet that is a third smaller.
- An open news post in the library has a dark background without blur.

### Fixed

- Group Settings of a group chat uses the palette on every tab, with check boxes for the permissions of a role.
- The invite dialog of a group chat uses the palette.
- The controller layout window uses the palette.
- Pending friend invites use the palette: buttons, check boxes, numbers and notes.
- The Leave Group Chat dialog and the What's New settings use the palette.
- A friend that is dragged to the favourites has a green background.
- The pages to add a friend, and the friends and games pages of a profile, use the palette on every tab.
- The hardware pages of the store use the palette, with readable text.
- The pages for game recording, broadcasts, the cart, friend activity and the personal calendar use the palette.
- The pages behind the links at the bottom of the store use the palette: mobile apps, about, privacy, legal, refunds and others.
- The Workshop uses the palette on its home, about, discussions and subscribed items pages.
- The pages to edit a collection and to write a guide use the palette.
- The page that is open has a readable number in the lists of the Workshop.
- The menu of a forum post has readable text.
- The Share dialog has square buttons in the palette.
- The background of the Community Market has no blue glow.
- The price sliders of the Community Market search have square handles.
- The tiles in the Browse menu of the store have no purple tint.
- Loading screens, spinners and upload bars use the palette in chats too.
- Link previews, reactions and copy icons in chats use the palette.
- Profile pictures in the friends list and chats have no shadow.
- Profile pictures sit in the centre of their avatar frames in the friends list and chats. ([#6](https://github.com/MattFor/steam-classic-vgui/issues/6), reported by [@zuzumi-f](https://github.com/zuzumi-f))

## [1.4.3] - 14:21 CET 31-12-2026

### Changed

- Trade Offers and More stand next to the name in the inventory, and the games start higher up. (Reported by mcone on Discord)
- With the SteamDB extension, the game list beside the inventory has a panel of its own. (Reported by mcone on Discord)
- Friend invites and groups each have a dark box. (Reported by mcone on Discord)
- The price slider in the store search is filled up to its value. (Reported by mcone on Discord)
- Game names on the Community Market have space inside their border. (Reported by mcone on Discord)
- The startup window has the Classic VGUI logo in its background.

### Fixed

- The selected entry on the Trade Offers page is highlighted in full. (Reported by mcone on Discord)
- The More menu of the inventory has no white border. (Reported by mcone on Discord)
- A Community post under the pointer keeps its border on all four sides. (Reported by mcone on Discord)
- The buttons and text under Manage Screenshots match the theme. (Reported by mcone on Discord)
- Tooltips, lists and check boxes in the Recordings & Screenshots window are no longer blue. (Reported by mcone on Discord)
- The Family Settings icon on the account page is no longer blue. (Reported by mcone on Discord)
- The Privacy Feedback page shows its text fields, and its text is no longer blue.
- The main window is no longer dark blue while Steam loads.

## [1.4.2] - 23:16 CET 29-12-2026

### Fixed

- Achievement set headers, ribbon icons and the friend comparison panel use the palette colours instead of blue. (Reported by mcone on Discord)
- The hero image on the achievements page fades into the background above the filter bar instead of overlapping Show Global Stats and Pin Achievements.
- Game stats and leaderboards pages use the theme's header, tabs and panels, with space below the title and no blue tab line. (Reported by mcone on Discord)

## [1.4.1] - 22:19 CET 29-12-2026

### Fixed

- Friend Activity cards keep their outer frame around the author header. (Reported by mcone on Discord)
- Phone, Steam Deck, VR and Big Picture icons next to online and away friends use the palette colours instead of blue. (Reported by mcone on Discord)
- Cards on Community hub tabs (All, Screenshots, Artwork, Broadcasts, Videos) stay side by side instead of wrapping to one column.
- The achievements progress bar fills to the unlocked percentage instead of staying solid yellow. The 100% completion icon no longer has a blue gradient. (Reported by mcone on Discord)

## [1.4.0] - 13:19 CET 29-12-2026

### Added

- The startup window and the sign-in window have the theme's look.

### Changed

- Sliders are sunken and filled up to their value.
- Check boxes look the same in every window.
- Dialogs on customised profiles, such as Report Player, have the theme's look.
- The bar and legend of Settings > Storage use the palette's colours.

### Fixed

- Small Mode opens without an error. The layout and the cover sizes stay correct after each switch.
- The Downloads button no longer covers SCROLL TO TOP.
- The Game Servers window, the drive list in Settings > Storage and the volume of the soundtrack player match the theme.
- The Browse Local Files button on soundtrack pages has its right edge.
- The Recordings & Screenshots window has a border, and its unavailable icons are easier to see.
- The review dialog, the chosen drive in the Install dialog, the System Report, the Steam Runtime System Information window and the loading icon are no longer blue.
- Captions and the selected picture in a game's activity are no longer blue.
- Hover cards in "More like this" stand next to their game, and their platform icons are no longer blue.
- The tag dialog, like and dislike icons, report flags, achievements and the Steam Deck box on store pages match the theme.
- Category pages, upcoming games, charts, curator pages and the store's Browse menu no longer mix old and new styles.
- The "DLC For You" filters, the wallet page, news pages, group announcements, "Schedule an event" and group forum settings are no longer blue.
- The dot of a selected radio button is centred.

## [1.3.1] - 18:15 CET 26-12-2026

### Fixed

- Game covers in the library lift and tilt under the pointer.
- The link buttons on a game page (Store Page, Community Hub, Discussions) keep their text in place under the pointer.

## [1.3.0] - 16:02 CET 26-12-2026

### Changed

- The game list and open posts restyle about four times faster.
- Store pages restyle about three times faster while they scroll, and workshop pages about nine times.
- Older community pages (groups, activity, screenshots and other content, broadcasts, discussions, trade offers) have the theme's panels, font, lines and icons.
- Discount labels on the store's front page, sale pages, wishlist and cart are maize, as on game pages.
- Game tiles and their hover cards on the personal calendar and sale pages are raised panels. The filters above them have sunken fields and check boxes.
- Windows, dialogs and the server list have a flat background.
- Inventory items show the colour and border of their rarity. ([#4](https://github.com/MattFor/steam-classic-vgui/issues/4), reported by [@WXLR56](https://github.com/WXLR56))
- The message box of a chat is sunken. The emoji and file buttons next to it are raised, with maize icons under the pointer. (Reported by mcone on Discord)
- Check boxes, radio buttons and text fields on store and community pages are in the palette's colours. (Reported by mcone on Discord)

### Fixed

- Notifications about friends show the Steam logo, and the name of the game in green. The blue line at the top is gone. ([#5](https://github.com/MattFor/steam-classic-vgui/issues/5), reported by [@WXLR56](https://github.com/WXLR56))
- The panel behind the inventory, notifications, badges and profile editor reaches the bottom of the page. (Reported by mcone on Discord)
- The bars of the download graph are maize, no longer purple. (Reported by Fausty on Discord)
- The selected row of a drop-down list, such as the devices on the downloads page, is no longer blue.
- The "Updated" label on the hover card of a game is no longer blue.
- The window behind View > Update News has the theme's look.
- The selected tab and carousel dot on sale pages are no longer blue. The other dots are easier to see.
- The calendar arrows and mail icons on community pages, and the Steam News logo, are no longer blue.
- The member list of a group has space to the left edge.
- The queue button on store pages shows its text in every language, without overlap.
- Unread notifications are yellow. Links in chats are yellow. (Reported by mcone on Discord)
- The background of the community home page is no longer blue. (Reported by mcone on Discord)
- The cookie banner, workshop covers, and the buttons, store boxes and tables in posts are no longer blue.
- Text on workshop pages has space to the edge of its box. (Reported by mcone on Discord)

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

- The title bar buttons keep the same edge and size under the pointer. ([#1](https://github.com/MattFor/steam-classic-vgui/issues/1), reported by [@WXLR56](https://github.com/WXLR56))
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

[1.5.1]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.5.1
[1.5.0]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.5.0
[1.4.3]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.4.3
[1.4.2]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.4.2
[1.4.1]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.4.1
[1.4.0]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.4.0
[1.3.1]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.3.1
[1.3.0]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.3.0
[1.2.1]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.2.1
[1.2.0]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.2.0
[1.1.0]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.1.0
[1.0.0]: https://github.com/MattFor/steam-classic-vgui/releases/tag/v1.0.0
