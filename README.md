# Watchaa Styla

**Not fast fashion. Forever drip.** — Zimbabwe-rooted streetwear from the BTWBC / BTWBG movement.

A lightweight static site (no framework, no build step) hosted on GitHub Pages:
https://tarieciphertech.github.io/Watchaa-stylaa/

## What's included

- Black / paper / red art direction with the Jamaica–Zimbabwe tricolour as a brand device
- Masonry gallery that shows every photo in full, with filters (Looks, Bandanas, Headwear, Brand marks)
- Full-size photo viewer (keyboard: ← → Esc)
- "Your selection" drawer — saved in the browser, copied or sent as an enquiry message with photo links
- SEO and sharing: Open Graph / Twitter card (`assets/og.jpg`), favicon, canonical URL, structured data
- Accessible: skip link, visible focus, labelled controls, reduced-motion support

## Switch on WhatsApp / Instagram

Open `index.html` and fill in the `CONTACT` line near the top of the `<script>`:

```js
const CONTACT={whatsapp:"",instagram:""};
```

WhatsApp number = country code + number, digits only. This adds a **Send on WhatsApp** button in the selection drawer and contact buttons under *Find us*.

## Add or rename photos

Drop the image into the repo root and add a row to the `items` list in `index.html`:
`[number, category, "Name", width, height]` — categories are `looks`, `bandanas`, `headwear`, `brand`.

## Deploy

Pushes to `main` publish automatically via `.github/workflows/deploy-pages.yml`.

## Before launch

This is an enquiry site, not a checkout. Add real product names, sizes and prices when they're confirmed.


## Supplied design assets
The approved favicon, touch icon, 512px icon and Open Graph image are supplied under `watchaa-styla-update/assets/` and referenced from the root storefront. Original JPG product photography in the repository root is unchanged.
