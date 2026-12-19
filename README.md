# Bookplate · e-reader sleep screens, calendars and reading recaps

**[Make a year-end reading recap](#year-on-the-shelf)** with monthly counts or a local Goodreads CSV.

**[Get three free ornaments for KOReader Bookshelf](ornaments/)** to display on a shelf of spines. Tap a print to enlarge it or add a month from the calendar maker.

Make a print for a sleeping e-reader. Choose the desk lamp, herbarium or moon lake. Print just the illustration or add a calendar for any month from 2000 to 2099. Calendar images stay on the selected month until you replace the file.

[**Make a free calendar**](https://sabre-coder.github.io/ink-calendar/) · [**Get the offline editor**](https://github.com/sabre-coder/bookplate/releases/download/v1.1.0-beta.1/Bookplate.html) · [Reader setup](#reader-setup) · [Free KOReader plugin](https://github.com/sabre-coder/bookplate.koplugin) · [Terms](LICENSE.md)

<p><img src="august.png" alt="Moon lake, August 2026 calendar with weeks starting on Monday" width="260"> <img src="february.png" alt="Herbarium on black, February 2028 with weeks starting on Sunday" width="260"></p>

### How to use it

1. [Preview an inscription](https://sabre-coder.github.io/ink-calendar/#lettering) or try the sample. The web preview keeps the text in your tab. Its free downloads omit custom text. To keep your inscription, download `Bookplate.html`, open the file in a browser and enter your text again. The file works offline.
2. Choose the size in pixels and light or dark ink. For a calendar, select your month, year and week start. Check the preview. Fonts and available characters depend on your device.
3. Save a free image first. Check the margins, image orientation and sleep messages. [Read the licence](#what-is-free) before saving a personalised image. Copy only the finished image to your reader.

### Year on the Shelf

[**Open the reading recap**](https://sabre-coder.github.io/reading-shelf/) · [**Download the offline edition**](https://github.com/sabre-coder/bookplate/releases/download/shelf-v1.0.0/Year-on-the-Shelf.html) · [Release and checksums](https://github.com/sabre-coder/bookplate/releases/tag/shelf-v1.0.0)

<p><img src="reading-year.png" alt="Illustrated 2026 example. 49 books in 11 months, with a peak of 12 in July." width="380"></p>

Enter the number of books you finished each month. The first edited count clears the other example counts. Pick your year, colour and output size. Each compartment holds up to ten illustrated spines. The label gives the exact total. **View text version** provides a description for sharing.

You can save uninscribed prints for free and share your finished recap for noncommercial personal use. Choose the 4 to 5 PNG for a social post, a taller PNG for a reader or a monochrome BMP for Xteink X4 or X3 with CrossPoint. No scan of a device, book cover or reading account is needed.

### Count dates from Goodreads

The downloadable edition adds a free, local CSV importer. Use **Import a Goodreads CSV** with the [library export](https://www.goodreads.com/review/import) from the desktop site. Review the counts, choose the year and apply it. Correct any missing reads by hand. Keep the original file private. There is no upload, account connection or analytics.

- The input is a UTF-8 comma-separated file up to 8 MiB and 100,000 rows. Only `Date Read` is required. The accepted date forms are YYYY/MM/DD and YYYY-MM-DD, from 1900 to 2099.
- When `Exclusive Shelf` is present the import counts only rows marked `read`. If `Book Id` is provided, a duplicate ID and finish date pair counts once.
- Blank and invalid dates are reported separately. `Date Added` is never treated as a finish. If `Read Count` exceeds one, the row still supplies only one dated finish. Rereads can be missing from the export. These counts can differ from an annual reading challenge.
- Titles, private notes and reviews are left off the print. Closing the file clears the working copy. Use **Forget import** to clear the file summary while keeping numbers you applied.

### Personal inscription

The optional offline inscription uses the existing Bookplate personal licence. The price is **3,000 satoshis or 0.001 native ETH** once, plus any network fees. The editor previews the inscription for free. If you already hold a Bookplate licence, use it without paying again. See [terms](LICENSE.md). Review your inscription for personal details before sharing.

### Verify the recap

Save `Year-on-the-Shelf.html` and `SHELF-SHA256SUMS` together. On macOS, run `shasum -a 256 -c SHELF-SHA256SUMS`. On Linux, use `sha256sum -c SHELF-SHA256SUMS`. The [tests](test_shelf.cjs) exercise the bundled JavaScript directly with Node.js 22. Run `node --test test_shelf.cjs` in a trusted checkout. The editor was tested in Chrome on macOS using fictional data. Physical e-readers remain untested.

## Reader setup

**[Bookshelf ornaments](ornaments/)** use a folder of images. Copy the folder into Bookshelf's ornaments directory and choose the prints in Spines view. The [optional sleep screen picker](https://github.com/sabre-coder/bookplate.koplugin) is separate. Use either one on its own.

| Reader or software | Preset | File |
| --- | --- | --- |
| Xteink X4 with CrossPoint | 480 × 800 | 24-bit uncompressed BMP |
| Xteink X3 with CrossPoint | 528 × 792 | 24-bit uncompressed BMP |
| KOReader or software supporting PNG | Select your resolution, or use custom portrait | PNG |

**[CrossPoint 2.1.0](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/USER_GUIDE.md#custom-images)** · Back up any existing `sleep.bmp` on your SD card. For a fixed image, copy the selected BMP as `sleep.bmp` to the card root and choose **Custom** in your sleep settings. The root file takes priority over images in `.sleep`. To rotate several illustrations, keep them in that folder without a root `sleep.bmp`. Keep only one month active for a calendar.

**[KOReader](https://github.com/koreader/koreader/blob/master/frontend/ui/screensaver.lua)** · Copy a PNG into its own folder on the reader and use that folder for random sleep images. With only one file it will show the same print each time. Check the crop and sleep message settings. Custom PNG dimensions are 480 to 3000 pixels per side. Height can range from the width to twice the width.

**[Bookplate for KOReader](https://github.com/sabre-coder/bookplate.koplugin#install-and-try-a-print)** is a separate free plugin. Preview the three prints or long-press a PNG you copied to your reader, try it as the sleep screen and restore your previous choice. Use **Restore or review backup** before removing the plugin. The picker was tested with simulated reader controls.

This preview exports ordinary images. No reader plugin or firmware change is part of the download. Browser and format tests have passed. Actual reader hardware is untested, including stock firmware and other models.

### What is free

Save all three illustrations and their calendars for personal use without custom text. Light and dark variants, every supported size and a local preview of your own text are included.

For **personalised exports**, one [personal licence](LICENSE.md) covers versions 1.0 and 1.1 preview and all of your devices. Pay **3,000 satoshis on Bitcoin mainnet or 0.001 native ETH on Ethereum mainnet** once. Wallet fees may apply. If you have already paid, use the existing licence option when saving. The offline editor shows both payment options, including the addresses. Check the address, network, amount and fee independently. Transfers can be public and irreversible. Keep your receipt. No subscription, online check, wallet connection or key.

The file has no external requests, uploads or analytics. Take care with personal details visible on a sleeping reader and fields left in a shared browser.

<details>
<summary>See the offline editor</summary>

![Bookplate with the reading lamp print, size selection, calendar controls and optional name fields](editor.png)
</details>

### Verify the preview

The [release](https://github.com/sabre-coder/bookplate/releases/tag/v1.1.0-beta.1) contains exactly the HTML in this repository and a SHA-256 file. Save both in one folder. On macOS run `shasum -a 256 -c SHA256SUMS`. On Linux use `sha256sum -c SHA256SUMS`. Inspect the HTML before opening.

The [calendar test](test_calendar.py) reads the embedded JavaScript from this checkout and runs its date and bitmap functions with Node.js. On a trusted copy, use `python3 -IB test_calendar.py` with Node 22 and Python 3.9 or newer. It compares all 2,400 month layouts from 2000 to 2099 with the Python calendar, including leap years, and verifies the byte order and padding of a sample BMP.

[Report an issue](https://github.com/sabre-coder/bookplate/issues) with the browser, preset and what happened. Please omit names and payment details. For the matching free ZenOS icon pack, see [Lamp & Leaf](https://github.com/sabre-coder/lamp-and-leaf).

Independent, AI-assisted project by sabre-coder. No affiliation with Goodreads, Xteink, CrossPoint or KOReader.
