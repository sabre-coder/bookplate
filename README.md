# Bookplate · sleep screens and calendars

Make a print for a sleeping e-reader. Choose the desk lamp, herbarium or moon lake. Print just the illustration or add a calendar for any month from 2000 to 2099. Calendar images stay on the selected month until you replace the file.

[**Make a free calendar**](https://sabre-coder.github.io/ink-calendar/) · [**Get the offline editor**](https://github.com/sabre-coder/bookplate/releases/download/v1.1.0-beta.1/Bookplate.html) · [Reader setup](#reader-setup) · [Terms](LICENSE.md)

<p><img src="august.png" alt="Moon lake, August 2026 calendar with weeks starting on Monday" width="260"> <img src="february.png" alt="Herbarium on black, February 2028 with weeks starting on Sunday" width="260"></p>

### How to use it

1. Try the free calendar above, or download `Bookplate.html` and open it in a modern browser with JavaScript enabled. Only the standalone file has fields for a name and a short inscription. The file works offline.
2. Choose the size in pixels and light or dark ink. For a calendar, select your month, year and week start. Check the preview. Fonts and available characters depend on your device.
3. Save a free image first. Check your device's margins, image orientation and sleep overlays with it. Copy only the finished image to your reader.

### Reader setup

| Reader or software | Preset | File |
| --- | --- | --- |
| Xteink X4 with CrossPoint | 480 × 800 | 24-bit uncompressed BMP |
| Xteink X3 with CrossPoint | 528 × 792 | 24-bit uncompressed BMP |
| KOReader or software supporting PNG | Select your resolution, or use custom portrait | PNG |

**[CrossPoint 2.1.0](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/USER_GUIDE.md#custom-images)** · Back up any existing `sleep.bmp` on your SD card. For a fixed image, copy the selected BMP as `sleep.bmp` to the card root and choose **Custom** in your sleep settings. The root file takes priority over images in `.sleep`. To rotate several illustrations, keep them in that folder without a root `sleep.bmp`. Keep only one month active for a calendar.

**[KOReader](https://github.com/koreader/koreader/blob/master/frontend/ui/screensaver.lua)** · Copy a PNG into its own folder on the reader and use that folder for random sleep images. With only one file it will show the same print each time. Check the crop and sleep message settings. Custom PNG dimensions are 480 to 3000 pixels per side. Height can range from the width to twice the width.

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

Independent, AI-assisted project by sabre-coder. No affiliation with Xteink, CrossPoint or KOReader.
