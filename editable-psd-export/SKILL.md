---
name: editable-psd-export
description: Deliver any design, for any brand, so the user can download an organised, editable Photoshop file (PSD with folders, named layers, editable text layers and vector shapes), plus PNG and PDF. Use whenever you make a post, carousel, thumbnail, cover, banner or slide, or when the user asks for a PSD / layered / editable file.
---

# Editable PSD Export (any brand) · Version 1.0.0

**Created by Ibrahim Mahmoud** · [Facebook](https://www.facebook.com/ibrahim.mahmoud.965580/) · [Instagram](https://www.instagram.com/ibrahim.eg35/) · [TikTok](https://www.tiktok.com/@ibrahimmahmoud2894) · [YouTube](https://www.youtube.com/@ibrahimmahmoud250)
تابع الإضافات والتحديثات

---

## Goal
When the user opens the file in Photoshop they must find:
- **folders** named by content (Logo, Headline, Cards › Card 1, CTA, Footer…),
- **editable Type layers** (real text, font, size, colour, position),
- **vector shape layers (Live Shapes)** for boxes, cards, pills, bars: radius, fill, stroke and linear gradients stay editable,
- **real layer effects**: CSS `box-shadow` / `text-shadow` become Drop Shadow, CSS opacity becomes layer opacity,
- **Smart Objects** for photos, logos, icons and illustrations (double-click to replace or edit, resize without quality loss),
- a locked **Background** layer,
- the exact canvas size of the design.

## The method (read first)
Do not try to draw a PSD by hand. Build the design as **HTML**, then wrap it in an
**export page** whose button writes the PSD in the browser with the open-source
library **ag-psd**. The page walks the HTML and converts each element:

| In the HTML | In Photoshop |
|---|---|
| `data-group="Name"` on an element | folder "Name" (nested folders allowed) |
| `data-layer="Name"` | layer named "Name" |
| text node | editable **Type layer** (font = PostScript name, e.g. `Montserrat-Bold`, `Inter-SemiBold`) |
| element with background colour / linear-gradient / border / border-radius | **Live Shape** (rounded rectangle + fill or gradient + stroke) |
| `box-shadow`, `text-shadow` | **Drop Shadow** layer effect |
| `opacity`, `rgba()` colour | layer **Opacity** |
| `<img>`, background-image (photo), inline `<svg>` | **Smart Object** (linked PNG inside the PSD) |
| `dir="rtl"` text (Arabic, Hebrew) | Type layer with right alignment, text kept in logical order |
| frame background | locked **Background** |

Your sandbox usually has **no browser and no internet**, so you cannot press the
button yourself. Deliver the `.html` file and tell the user: *open it in Chrome
while online → "Download PSD"*. That is the expected path, not a failure.

---

## Step 1 — Brand inputs (ask once if missing, never invent)
Colours (hex), heading + body fonts (Google Fonts if possible), logo files (SVG
preferred, light/dark versions), any brand element, and the exact text for the
design. Never add or reword the user's text.

## Step 2 — Write the design
One frame per `<section>`; everything inside absolutely positioned in **px**.

```html
<style>
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;
       background:#F4F4F6;color:#111;font-family:'Inter',sans-serif}
.slide>*{position:absolute}
/* your classes, e.g. .p1 .headline{left:80px;top:220px;font:700 72px/1.1 'Inter'} */
</style>

<div class="grid" id="grid">
  <section class="slide p1" data-name="brand-post-01">
    <img  class="logo"     data-layer="Logo"     src="data:image/svg+xml;base64,…">
    <div  class="headline" data-group="Headline"><div>Line one</div><div>Line two</div></div>
    <div  class="cards"    data-group="Cards">
      <div class="card" data-group="Card 1"><div class="k">LABEL</div><div class="v">Text</div></div>
    </div>
    <div  class="cta"      data-group="CTA"><span>Button text</span></div>
  </section>
  <!-- more <section class="slide …"> = more frames (carousel) -->
</div>
```

### Markup rules (they decide how clean the PSD is)
1. Every meaningful block gets `data-group` (folder) or `data-layer` (layer name), in plain words.
2. Text stays **real text** — never baked into an image or an SVG path.
3. **One style per text element.** A line with two colours = two spans/divs.
4. A box behind text = a parent element with `background` / `border-radius` / `border` → vector shape under the Type layer.
5. No CSS `transform`, `filter`, `mix-blend-mode` or `background-clip:text` on text (they export as pixels).
   `box-shadow`, `text-shadow`, `opacity` and a single `linear-gradient(...)` background are fine: they stay editable.
   Radial / multiple gradients and inset shadows are flattened into the pixels of the shape.
6. Arabic / RTL: put `dir="rtl"` on the text block and use a font that has Arabic (Cairo, Tajawal, IBM Plex Sans Arabic, Amiri…).
7. Icons, logos and photos as inline `<svg>` or `<img>` (they become Smart Objects inside their folder).
8. Use Google Fonts and load them in `<head>`; Photoshop matches by PostScript name. The export page lists
   every font the design uses under **Fonts to install**, each linked to its Google Fonts page.
9. All images as **data URIs** so the file is self-contained.
10. Don't use class names `bar dock grid cell meta hint btn photo zoom opt sec` for design parts if the export page uses them for its own UI.

## Step 3 — Wrap it in the export page
- **If an export template is attached** (`psd-engine-template.html`) and `wrap_design.py` is too, use it:
  `python wrap_design.py --css design.css --body design-body.html --out page.html --w 1080 --h 1350 --title "Post title" --subtitle "3 frames · 1080 × 1350 px" --name file-name --asset LOGO=logo.svg`
  (`design-body.html` starts with `<div class="grid" id="grid">` and holds your sections; `--asset KEY=icon.svg(#ffffff)` recolours an SVG;
  `{{KEY}}` in the markup becomes the data URI.) It only swaps the slide CSS, the frames, the title and the three
  size markers (`@FRAME-CSS`, `@FRAME-PAGE`, `@FRAME-JS`); the page UI and engine stay as they are.
  **Always start from the attached template file itself.** Never rebuild, restyle or recolour the export page UI
  (the dark side panel on the right, with "Download PSD"): only the design frames change.
- **Template but no script**: replace the slide CSS (from `/* ---------- slide base` to `</style>`) with yours,
  replace `<div class="grid" id="grid"> … </div>` with your sections, and change W/H only on the three lines marked
  `@FRAME-CSS`, `@FRAME-PAGE`, `@FRAME-JS`.
- **If no template is attached**, build the export page yourself:
  - load `ag-psd` (`https://unpkg.com/ag-psd@34.2.4/dist/bundle.js` — keep the version pinned), `html-to-image` and `jspdf` from a CDN;
  - for each `.slide`: create a Background layer; walk the DOM in paint order;
    for elements with a visible background/border create a layer with
    `vectorMask` (rounded-rect path from `getBoundingClientRect` + `border-radius`) and
    `vectorFill` (solid colour), plus `vectorStroke` for borders;
    for text nodes create a layer with `text: { text, transform:[1,0,0,1,x,baselineY],
    style:{ font:{name: PostScriptName}, fontSize, fillColor:{r,g,b} },
    paragraphStyle:{ justification } }`; for images/SVG render the element alone to a
    canvas (html-to-image, transparent) and add it as a pixel layer;
    nest layers in `children` under folders built from `data-group`;
  - also attach a flattened `canvas` (composite) for previews;
  - `agPsd.writePsd(psd, { invalidateTextLayers: true })` → download `name.psd`;
  - add **Download PNG** (html-to-image, pixelRatio 2) and **Download PDF** (jsPDF, one page per frame).
  Test the page in a browser if you can; otherwise say it is untested.

## Step 4 — Check before delivering
- Nothing overlaps or is clipped; every block has `data-group`/`data-layer`.
- No placeholder like `{{…}}` left; all images embedded.
- Text equals the user's text exactly.

## Step 5 — Deliver
Send the `.html` file and say (in the user's language):
> Open it in Chrome (online) → **Download PSD** for the layered, editable file (or PNG/PDF).
> Install the fonts listed under **Fonts to install** first.
> In Photoshop, click each text layer once if it shows a yellow warning — it redraws with your installed font.
> Arabic text: Photoshop › Preferences › Type › choose **Middle Eastern and South Asian**, then in the Paragraph panel menu pick **World-Ready Layout** so the letters join.

## Fallback (only if the user can't use the HTML page)
Build a raster PSD in Python: render each element to a full-size transparent PNG,
then write a PSD with one named layer per PNG and folders (lsct section dividers).
Folders and names are kept, but **text and shapes are pixels** — tell the user.

---

## Creator credit
`psd-engine-template.html` already shows the creator credit (Ibrahim Mahmoud + Facebook, Instagram, TikTok, YouTube)
inside the side panel, under its header. Keep it as it is and **don't add another credit bar** to the page.
If you build the export page without the template, put this block at the top of your own controls panel
(page UI only — never inside the design frames or the exports):

```html
<div class="credit" dir="ltr">
  <div class="cr-top"><span class="cr-name">Ibrahim Mahmoud</span><span class="cr-note" dir="rtl">تابع الإضافات والتحديثات</span></div>
  <div class="cr-links"><a href="https://www.facebook.com/ibrahim.mahmoud.965580/" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-1.6 19.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.4v7A10 10 0 0 0 12 2z"/></svg></a><a href="https://www.instagram.com/ibrahim.eg35/" target="_blank" rel="noopener" aria-label="Instagram"><svg class="ol" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg></a><a href="https://www.tiktok.com/@ibrahimmahmoud2894" target="_blank" rel="noopener" aria-label="TikTok"><svg viewBox="0 0 24 24"><path d="M16.6 3c.3 2.1 1.6 3.6 3.9 3.8v3c-1.4.1-2.7-.3-3.9-1.1v6.2c0 3.6-2.6 6.1-6 6.1-3.3 0-5.9-2.6-5.9-5.8 0-3.6 3.1-6.3 6.9-5.7v3.2c-1.6-.4-3.7.5-3.7 2.5 0 1.5 1.2 2.7 2.8 2.7 1.7 0 2.8-1.1 2.8-3.1V3h3.1z"/></svg></a><a href="https://www.youtube.com/@ibrahimmahmoud250" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24"><path d="M21.6 7.2a2.6 2.6 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.6 2.6 0 0 0 2.4 7.2C2 8.8 2 12 2 12s0 3.2.4 4.8a2.6 2.6 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.6 2.6 0 0 0 1.8-1.8c.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8zM10 15V9l5.2 3L10 15z"/></svg></a></div>
</div>
```
