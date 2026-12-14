# Watchaa Styla

**Not fast fashion. Forever drip.**  
**BUILT TO WIN BULLIES GANG · BTWBC / BTWBG**

A responsive, editorial streetwear storefront for Watchaa Styla, rooted in Zimbabwe and the energy of Zimdancehall and Jnr Spragga. This is a lightweight static site: one HTML file with inline CSS and vanilla JavaScript, hosted on GitHub Pages.

## What the site includes

- Responsive hero, streetwear story, movement and location sections.
- Twenty approved JPG photos displayed in a responsive CSS-columns masonry layout.
- Collection filters: All, Looks, Bandanas, Headwear and Brand marks.
- Full-size photo lightbox with previous/next navigation, keyboard controls and add-to-selection.
- Selection drawer with localStorage persistence and copyable enquiry text.
- Optional WhatsApp and Instagram contact links. No contact details are configured by default.
- Reduced-motion support, visible keyboard focus, skip link and mobile navigation.

## Run locally

Open `index.html` in a browser. No framework, package manager or build step is required. The gallery uses the original JPGs in the repository root.

## Contact configuration

At the top of the inline script in `index.html`, edit:

```js
const CONTACT={whatsapp:"",instagram:""};
```

- Set `whatsapp` to the brand's confirmed international phone number using digits only (country code included, no plus sign or spaces). This enables WhatsApp links in the selection drawer and under Find us.
- Set `instagram` to the confirmed Instagram username (with or without `@`) or a full Instagram URL. This enables an Instagram link under Find us.
- Leave either value empty to hide that contact button. Do not add an unconfirmed number or account.

## Add a photo

1. Add the approved JPG to the repository root. Keep the original file unchanged.
2. Add a row to the `items` array in the inline script:

   `[number, category, "Piece name", width, height]`

   The filename is built from `IMG-20261214-WA00` plus the number and `.jpg`. Use one of the categories `looks`, `bandanas`, `headwear` or `brand`.
3. Set the source image's actual pixel width and height. Update the visible filter counts and the total collection count when adding or removing items.
4. Add any photo to a featured section with its actual dimensions as explicit `width` and `height` attributes.

## Social/share assets

Install Pillow and run the asset generator from the repository root:

```bash
python3 -m pip install Pillow
python3 tools/make_assets.py
```

The script reads `IMG-20261214-WA0037.jpg` without modifying it and writes `assets/favicon-32.png`, `assets/apple-touch-icon.png`, `assets/icon-512.png` and `assets/og.jpg`.

## GitHub Pages deployment

Pushes to `main` deploy through `.github/workflows/deploy-pages.yml`. The workflow is intentionally left unchanged. Configure GitHub Pages to use **GitHub Actions** as its deployment source.

Live site: https://tarieciphertech.github.io/Watchaa-stylaa/

## Production note

This is a front-end catalogue and enquiry experience, not a checkout system. Availability and pricing are requested directly; no prices, stock levels or payment claims are presented on the site.
