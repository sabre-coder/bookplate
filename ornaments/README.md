# Bookplate ornaments for KOReader Bookshelf

Three small framed pictures for a shelf of book spines. Tap a print to see the illustration and caption at full size. You can add a monthly calendar or a picture of your own.

[**Get the free ornament pack**](https://github.com/sabre-coder/bookplate/releases/download/ornaments-v1.0.0/Bookplate-ornaments.zip) · [Release notes](https://github.com/sabre-coder/bookplate/releases/tag/ornaments-v1.0.0) · [Personal use terms](../LICENSE.md)

<p><img src="Bookplate/The%20night%20desk.png" alt="The night desk, a lamp on a stack of books" width="190"> <img src="Bookplate/Herbarium.png" alt="Herbarium, leafy branches rising from an open book" width="190"> <img src="Bookplate/Moon%20lake.png" alt="Moon lake, mountains and pines reflected in the water" width="190"></p>

These are the full prints. They will be much smaller between books. This independent pack is for people who already use [Bookshelf for KOReader](https://github.com/AndyHazz/bookshelf.koplugin). The ZIP includes three original black-on-white PNGs, a small JSON file and a text guide. It contains no plugin code.

## Install

1. Unzip the download on a computer. Keep the **Bookplate** folder intact.
2. Copy it to `koreader/settings/bookshelf/ornaments/`. On a Kobo, look inside `.adds/koreader/`. Back up any existing Bookplate folder first.
3. Check that one file is at `ornaments/Bookplate/Herbarium.png`. If the path repeats Bookplate, move the inner folder up one level.
4. In Bookshelf, use **Spines** view. Open **Theme → Ornaments**, find the Bookplate tab and select your prints. Enable ornaments on the shelf if needed. Tap a print to enlarge it.

See [the Bookshelf ornament guide](https://andyhazz.github.io/bookshelf-docs/customise/ornaments/) for placement and controls. Your individual tap settings can override the pack. If a picture no longer opens, check its **On tap** option.

## Add a personal picture

Put an extra PNG in the same Bookplate folder. The following names already have tap-to-zoom settings. Use the exact name, including spaces, and check for a double file extension.

| File to add | What to try |
| --- | --- |
| `This month.png` | [Make a free calendar](https://sabre-coder.github.io/ink-calendar/). Replace the file when the month changes. |
| `My reading year.png` | [Make a free reading recap](https://sabre-coder.github.io/reading-shelf/) in portrait orientation. |
| `My print.png` | Use a picture you own, or save a PNG from the [offline Bookplate editor](https://github.com/sabre-coder/bookplate#what-is-free). |

The pack and your own PNGs are free to use. The separate editor charges only for saving prints with a personal inscription. A single [personal licence](../LICENSE.md) costs 3,000 satoshis or 0.001 native ETH, plus any wallet fees. If you already have that licence, it covers those exports.

To remove the pack, save any images you added, then remove only the Bookplate folder from the ornaments directory.

## Checks

Compare the ZIP with [SHA256SUMS](SHA256SUMS). The source checkout includes a Python 3 check. From this directory run `python3 -I -B verify.py` to verify the artwork, settings and package, or pass the path to your ZIP to compare it with the expected bytes.

The folder and settings follow the [Bookshelf 6.9.0 ornament loader](https://github.com/AndyHazz/bookshelf.koplugin/blob/v6.9.0/lib/bookshelf_ornaments.lua#L689-L764). File contents and paths have been checked. Placement, readability and tapping on physical devices remain untested.
