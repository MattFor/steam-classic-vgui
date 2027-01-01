# Editing the theme

## Files

| Path                                                                   | What it holds                                                                                             |
|------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| `skin.json`                                                            | Theme entry and the options shown in Millennium                                                           |
| `libraryroot.imports.css`, `friends.imports.css`, `webkit.imports.css` | Which files make up the client windows, the friends and chat windows, and web pages, in order             |
| `libraryroot.custom.css`, `friends.custom.css`, `webkit.css`           | Generated: those files joined, the ones Millennium loads; `webkit.css` is for profile pages               |
| `webkit.pages.css`                                                     | Generated: `webkit.css` without its `@scope` blocks, for all other web pages                              |
| `controller.imports.css`, `controller.custom.css`                      | The same pair for the controller layout window                                                            |
| `libraryroot.custom.js`                                                | Speeds up the stylesheet, and keeps Millennium off outside pages                                          |
| `css/universal.css`                                                    | The palette, shared by every window                                                                       |
| `css/client`, `css/library`, `css/misc`, `css/friends`, `css/webkit`   | The original OldSteam styles                                                                              |
| `css/misc/windows.css`                                                 | Windows of the present client: startup, storage, recordings, install and review dialogs                   |
| `css/webkit/dialogs.css`                                               | Dialogs of web pages, without `@scope`: customised profiles get them too                                  |
| `css/classic-fallback-*.css`                                           | Colours and borders from Classic Steam Library for panels OldSteam no longer matches                      |
| `css/vgui*.css`                                                        | Everything added for the current client, loaded last                                                      |
| `css/webkit/recolor.css`                                               | Generated: Steam's own store and community stylesheets with their colours moved to the palette            |
| `css/config`                                                           | The styles behind the Millennium options                                                                  |
| `css/client/recolor.css`                                               | Generated: the same for posts, store boxes and chats inside the client                                    |
| `css/client/recolor-main.css`                                          | Generated: the same for all stylesheets of the client, loaded first: the base that the other files refine |
| `css/controller.css`                                                   | The controller layout window                                                                              |
| `tools/recolor.py`, `tools/recolor-sources.txt`                        | The generator for the three `recolor` files, and the web stylesheets it reads                             |
| `tools/gate.py`                                                        | Copies the `@scope` line that keeps customised profiles unthemed into the hand-written web files          |
| `tools/bundle.py`                                                      | Joins the files listed in `*.imports.css` into the files Millennium loads                                 |
| `tools/class-pairs.txt`                                                | Class names that Millennium's table lacks, as `OLD NEW`; `bundle.py` writes both                          |
| `tools/literal-names.txt`, `tools/literals.py`                         | Readable names Steam still writes as they are, and the script that finds them                             |

## Editing

Edit the files under `css/`, then run `python3 tools/bundle.py` and reload Steam's UI. Millennium serves theme files one request at a time, so a new window (a menu, a dialog, a hover card) that loaded some twenty `@import` files was drawn late. One joined file loads in a third of the time. `python3 tools/bundle.py --check` fails when a joined file does not match its sources.

Edges on store and community pages are outlines (`outline: var(--Outset); outline-offset: -1px`) or inset shadows (`--BevelOut`, `--BevelIn`). A new border makes its box bigger, and a row of fixed-width boxes then wraps.

React draws the client. Never move one of its elements with a script: React then throws `removeChild` when Small Mode opens. The old window layout is therefore only CSS (`css/client/main.css`, `css/client/navbar.css`).

The startup window has no class of its own. `Patches` in `skin.json` finds it by its title, in every language of Steam. It shows the version: `tools/bundle.py` writes the one of `skin.json` in place of `{version}`.

Client menus open in their own windows, and Steam sizes each window from the menu's measured box. Keep a menu's edge inside that box (`box-sizing: border-box`): Steam writes the measured width back as the menu's `min-width`, and an outer border grows the menu on every pass.

## Palettes and options

Use the palette variables of `css/universal.css`, never a fixed colour: a fixed colour stays olive in the other palettes. Write a translucent one as `rgb(from var(--GreenBG) r g b / 0.5)`.

- A picture stays olive too. Use it as a `mask` over a palette colour, or blend it with `background-blend-mode: luminosity`. The three `--…Filter` variables of `css/universal.css` tint a picture that has no replacement: each palette sets its own.
- A palette is a file in `css/config` that sets the variables on `:root:root` with `!important`, plus a value of `Palette` in `skin.json`.
- `css/config/colors.css` holds the colour pickers. Millennium sends their values to every page, also when another palette is on. They therefore have names of their own, and only `palette-custom.css` reads them.
- A new option needs a `tab`: Millennium hides options without one as soon as another option has one. The values `yes` and `no` make a switch.
- Do not rename an option or its values: Millennium stores the choice under those names.
- Millennium reads new options when Steam starts, not when the UI reloads. The store and community pages show a changed option only after a Steam restart.

## After a release

A release is complete when [vgui.mattfor.com](https://vgui.mattfor.com) and the page on [mattfor.com](https://mattfor.com/projects/classic-vgui) show it. This applies to every release that changes a colour, a window or a page.

1. In the repo [vgui.mattfor.com](https://github.com/MattFor/vgui.mattfor.com), take the store and community pages again: `share/pictures.py THEME-REPO OUT CHROMIUM`, then `share/tones.py`.
2. Take the library, a game page and Settings from the client, with the names and avatars of people replaced.
3. Update the version and the text in `site/index.html`, and the date in the sitemap.
4. Record the link preview and the GIF of that README again.
5. Publish the site. Its picture on mattfor.com is taken again at the same time.
6. Replace `docs/images/showcase.png` and `docs/images/library.png` here when they show something that changed.

## After a Steam update

Since Steam's December 2026 client, class names are 12-character hashes (`CejrUD0B-k8-`) and most readable names are gone. Millennium 3.7.0 and later translate the theme as they serve it, from a table made for one Steam build: old hashes and readable names (`.DialogButton`) become the new hashes. The theme therefore needs that Millennium or a later one.

When a part of the client loses its style after an update:

1. Wait for the Millennium release that knows the new Steam build. Its log says `theme class remapper: active for table build N`.
2. For a class the table lacks, add an `OLD NEW` line to `tools/class-pairs.txt`.
3. For a readable name that Steam still writes as it is (`RadioButton`), run `tools/literals.py` and add the name to `tools/literal-names.txt`. The translation drops such a name, and `bundle.py` keeps a form that still matches.
4. For a part that exists only in the new build, write the rule with the 12-character name in `css/vgui.css`.
5. Make `css/client/recolor.css` again. The file names change with the client, so find them by the classes in the present file. Write their full paths to a list, one on each line: the files in `steamui/css` that hold `.RTkq2WI2bK4-` (link buttons), `.eNdjZ1XB-fk-` (store boxes), `.nCS2TzxRijY-` (chat messages) and `.gK4c0jTYof8-` (tables). Then run `uv run --with tinycss2 tools/recolor.py LIST > css/client/recolor.css`.
6. Make `css/client/recolor-main.css` again. Write the full paths of the files in `steamui/css` that the desktop windows load to a list, one on each line. Then run `uv run --with tinycss2 tools/recolor.py --plain LIST > css/client/recolor-main.css`. `--plain` writes the rules without `@scope` and leaves out Big Picture.
7. Run `python3 tools/bundle.py`.

## Speed

Millennium serves `.Name` as `:is(.Name, .hash)`. Chromium cannot index a selector that ends in such a list, and tries it on every element. `indexStylesheet` in `libraryroot.custom.js` writes these lists out as plain selectors in the main window, large or small. Without it, a restyle of an open post takes about 50 ms, with it 12 ms, and 8 ms without the theme. Web pages and friends windows do not run that script. Millennium 3.10.1 and later write the lists out themselves.

For a class of the present client, use the 12-character name where possible: it needs no list.

A rule inside `@scope` makes Chromium restyle a whole web page each time the pointer enters another element, and scrolling moves elements under the pointer. Only profile front pages can be customised, so only they get `webkit.css` with its `@scope` blocks. All other pages get `webkit.pages.css`. `Patches` in `skin.json` picks the file by address, and Millennium reads it when Steam starts. On the store's front page, 40 wheel steps cost about 850 ms of restyling with `@scope`, 250 ms without it, and 160 to 300 ms without the theme.

A rule inside `@scope` wins a tie with a rule of Steam's. `tools/bundle.py` keeps that in `webkit.pages.css`: it adds `:not(_)`, the weight of one tag name, to the selector. A bare tag at the end never gets it, because Chromium then restyles everything below. The nearest class or id before it carries the weight.

These selectors make each small change of a page slow, also while it scrolls. Measure a page before and after adding one:

- `body:has(...)`, and `:has()` in the opening line of an `@scope`. The web layer uses a lower limit instead: `@scope (html) to (body.profile_page:is(...))`.
- A selector that ends in `*`, `::highlight()` or another part with no class. Chromium tries it on every element. List the classes instead.
- `.Name:hover *`, `.Name:hover div` or `.Name:hover span` in a client window. On X11, each step of the mouse wheel makes the pointer leave the window and enter it again, and Chromium keeps one list for all `:hover` rules. One such rule makes each step restyle the whole window: 44 ms in place of 11 ms. Colour the element itself and let its content inherit, or set a variable such as `--Icon` on it. `tools/bundle.py` refuses these selectors.
- `filter` on an icon that repeats in a feed. Use a colour, or another icon of the same picture.

`webkit.css` leaves out the stylesheets that only the store, the checkout and the help site load. The generator marks them `store:` in `css/webkit/recolor.css`.

## Web pages

The web layer loads only on Steam's own sites (`Patches` in `skin.json`). `libraryroot.custom.js` detaches Millennium from a tab that leaves them, which keeps Millennium's SDK and backend binding off outside pages. It builds that watcher in Steam's shared context, so it keeps working while the main window is closed to the tray. The same script gives the overlay browser a white canvas under a page from outside Steam: a page with no background would show its dark text on the theme's panel.

Store and community pages are covered by `recolor.css`. When Valve restyles a page:

1. A page or a part of it that stays blue uses a stylesheet that is not in the list. Open the page in a browser, and in the console run
   `copy([...document.querySelectorAll('link[rel=stylesheet]')].map(l => l.href).join('\n'))`.
2. Add the new lines at the top of `tools/recolor-sources.txt`: the rules of a later stylesheet win.
3. Run `uv run --with tinycss2 tools/recolor.py tools/recolor-sources.txt > css/webkit/recolor.css`.
4. Run `python3 tools/gate.py`. It copies the opening `@scope` line into the hand-written web stylesheets.
5. Run `python3 tools/bundle.py`.

The generator skips a listed stylesheet that the CDN no longer serves: no page loads it now. Set `RECOLOR_CACHE` to a folder to keep the downloads between runs.

The generator writes nested rules out in full, and keeps only the last copy of a rule that several stylesheets repeat. It also keeps Steam's own resets (`background: none`), because without them a recoloured rule that they undo would win.

Text that Steam paints with a gradient (`background-clip: text`) keeps its clip: the generator gives it text colours and writes the clip again after the new background.

`uv run --with tinycss2 tools/recolor.py --check` tests the colour mapping. `python3 tools/gate.py --check` fails when a web stylesheet carries an old opening line.

The `@scope` line turns the web layer off on customised profiles. It names each profile theme class (`SummerTheme`, `Steam3000Theme` and so on), taken from Steam's own stylesheets. Do not replace the list with `[class*="Theme"]`: it makes every class change on a page restyle the whole page, about 50 ms each, and pages stutter on hover.
