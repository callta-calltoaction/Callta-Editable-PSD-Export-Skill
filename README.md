# Callta Editable PSD Export Skill

**Version 1.0.0**

**Turn any AI-made design into a real, editable Photoshop file.**

Ask Claude, ChatGPT or Gemini for a post, carousel, thumbnail, banner or cover. With this skill, the model delivers an HTML page that downloads your design as an **organised, layered PSD**: real text you can retype, shapes you can reshape, folders, named layers. You also get PNG and PDF exports, plus an editable vector file for Illustrator.

Created by **Ibrahim Mahmoud** · [Facebook](https://www.facebook.com/ibrahim.mahmoud.965580/) · [Instagram](https://www.instagram.com/ibrahim.eg35/) · [TikTok](https://www.tiktok.com/@ibrahimmahmoud2894) · [YouTube](https://www.youtube.com/@ibrahimmahmoud250)


![Export page preview](assets/preview.png)

**Download:** [Callta Editable PSD Export Skill.zip](Callta%20Editable%20PSD%20Export%20Skill.zip)

---

## What you get in Photoshop

| Feature | What it means |
|---|---|
| **Editable Type layers** | Real text with font, size, colour, alignment and position. Retype it directly. |
| **Live Shapes** | Cards, buttons, pills, circles and boxes are vector shapes. Change corner radius, fill and stroke from the Properties panel, and edit points with the Direct Selection tool. |
| **Per-corner radius** | Different radius on each corner (for example `0 40px 0 40px`) is kept. |
| **Strokes** | CSS borders become shape strokes with the exact width. |
| **Gradient fills** | A CSS `linear-gradient` (2 or more stops, any angle) becomes an editable gradient fill. |
| **Real opacity** | CSS `opacity` and `rgba()` colours become layer opacity, not baked-in colours. |
| **Drop shadows** | CSS `box-shadow` and `text-shadow` become editable Drop Shadow layer effects. |
| **Smart Objects** | Photos, logos, icons and illustrations are Smart Objects: double-click to replace or edit, and scale without losing quality. |
| **Folders and names** | Layers are grouped into folders named by content (Header, Headline, Cards › Card 1, CTA, Footer…). |
| **Background** | Each frame has a locked Background layer at the exact canvas size. |
| **Carousels** | All frames can be exported into one PSD, each frame in its own folder. |
| **Arabic / RTL** | Right-to-left text exports as a Type layer with right alignment and correct logical order. |

---

## What's inside the ZIP

```
editable-psd-export/
├── SKILL.md                    Instructions the model follows
├── psd-engine-template.html    The export page: UI + the HTML → PSD engine
├── wrap_design.py              Puts a design into the export page in one command
└── raster_psd.py               Fallback: a layered PSD with pixel layers only
```

- **SKILL.md**: tells the model how to build the design (markup rules), how to wrap it in the export page, how to check it, and what to tell you when it delivers.
- **psd-engine-template.html**: the export page. It renders the design and writes the PSD in your browser with the open-source library [ag-psd](https://github.com/Agamnentzar/ag-psd) (pinned to version 34.2.4), plus html-to-image, JSZip and jsPDF.
- **wrap_design.py**: a helper script. It takes the design CSS and HTML and outputs a ready export page. It only changes the design frames, the title and the frame size, so the page and engine stay intact.
  ```
  python wrap_design.py --css design.css --body design-body.html --out page.html \
    --w 1080 --h 1350 --title "Post title" --subtitle "3 frames · 1080 × 1350 px" \
    --name file-name --asset LOGO=logo.svg
  ```
  - `--w` / `--h`: frame size in px (any size: 1080×1350, 1080×1080, 1920×1080…).
  - `--asset KEY=path`: embeds an image as a data URI wherever `{{KEY}}` appears in the markup.
  - `--asset KEY=icon.svg(#ffffff)`: embeds an SVG and recolours it.
- **raster_psd.py**: used only if the HTML page can't be used. It keeps folders and names, but text and shapes become pixels.

---

## The export page

Open the HTML file in **Chrome while online**. The page has a dark side panel on the right with:

| Control | What it does |
|---|---|
| **Download PSD** / **Download Carousel PSD** | Downloads one PSD with every frame. The label says "Carousel" when there is more than one frame. |
| **PNG (.zip)** | All frames as PNG images in one ZIP. |
| **PDF** | All frames in one PDF, one page per frame. |
| **Frames ‹ ›** | Scroll to the previous / next frame. |
| **View slides** | Full-screen preview of the frames, one by one. |
| **Preview size** | Zoom the preview in or out. |
| **2× resolution** | Exports PNG / PDF / PSD pixels at double resolution. |
| **Images as Smart Objects** | On by default. Turn it off to export images as normal pixel layers. |
| **Fonts to install** | Lists every font the design uses, with its weights and a link to its Google Fonts page. |
| **Collapse ⌃** | Hides the panel options and keeps only the main buttons. |

Under **each frame** there are four buttons to export that frame alone:

| Button | Output |
|---|---|
| **PNG** | One image of this frame. |
| **PSD** | A layered PSD of this frame only. |
| **PDF** | A PDF of this frame. |
| **Illustrator** | Downloads an SVG of this frame. Open it in Illustrator: shapes stay editable vectors (with their corner radius), text stays live text, and layers keep their names, with gradients, opacity and shadows. |

The page has a light and a dark look that follows your system setting.

---

## How to install and use

### Claude
1. Go to **Settings › Capabilities › Skills** and upload the ZIP as it is.
2. Ask for a design, for example: *"Make a 3-slide Instagram carousel about … in my brand colours, with an editable PSD."*

### ChatGPT
1. Unzip the file.
2. Create a **Project** or a **Custom GPT** and upload `SKILL.md`, `psd-engine-template.html` and `wrap_design.py`.
3. Tell it: *"Follow SKILL.md for every design."*

### Gemini
1. Unzip the file.
2. Create a **Gem** and upload the same three files.
3. Tell it to follow `SKILL.md`.

> Tip: start a new chat after uploading, and remove any older version of the files first. The correct export page has a dark side panel on the right and no top bar.

---

## Rules the model follows (for clean PSDs)

1. Every block gets `data-group` (folder) or `data-layer` (layer name) in plain words.
2. Text stays real text, never an image.
3. One style per text element. Two colours on one line = two elements.
4. A box behind text is a parent element with background / radius / border, so it becomes a shape under the text.
5. `box-shadow`, `text-shadow`, `opacity` and a single `linear-gradient` stay editable. Radial gradients, multiple gradients, inset shadows, `transform`, `filter` and `mix-blend-mode` become pixels.
6. Arabic text uses `dir="rtl"` and a font with Arabic letters (Cairo, Tajawal, IBM Plex Sans Arabic, Amiri…).
7. Icons, logos and photos are inline SVG or images (they become Smart Objects).
8. Fonts come from Google Fonts so you can install the same ones.
9. All images are embedded, so the file works on its own.

---

## In Photoshop

- **Install the fonts** listed under *Fonts to install* first. Photoshop matches fonts by name (for example `Inter-Bold`, `Cairo-ExtraBold`).
- If a text layer shows a **yellow warning**, click it once: it redraws with your installed font.
- **Arabic letters joining**: go to *Preferences › Type* and choose **Middle Eastern and South Asian**. Then select the Arabic text layers and pick **World-Ready Layout** from the Paragraph panel menu.
- **Editing shapes**: select the shape layer and use the Properties panel for radius, fill and stroke. Use the Direct Selection tool on the shape's edge to edit its points.

## Known limits

- The page must be opened in a browser (Chrome recommended) while online, because it loads its libraries from a CDN.
- Radial / multiple gradients, inset shadows, CSS transforms, filters and blend modes export as pixels.
- Text with mixed styles inside one element takes the first style; split it into separate elements.

---

Made for **Callta Feedak**, also available on the extension's *Skill.md* page.
