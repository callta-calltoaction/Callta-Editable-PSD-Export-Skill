# Callta Editable PSD Export Skill

**Turn any AI-made design into a real, editable Photoshop file.**
**حوّل أي ديزاين معمول بالذكاء الاصطناعي لملف فوتوشوب PSD حقيقي وقابل للتعديل.**

[![Download ZIP](https://img.shields.io/badge/⬇_Download-Skill_ZIP-2ea44f?style=for-the-badge)](https://github.com/callta-calltoaction/editable-psd-export-skill/raw/main/Callta%20Editable%20PSD%20Export%20Skill.zip)

Created by **Ibrahim Mahmoud** · [Facebook](https://www.facebook.com/ibrahim.mahmoud.965580/) · [Instagram](https://www.instagram.com/ibrahim.eg35/) · [TikTok](https://www.tiktok.com/@ibrahimmahmoud2894) · [YouTube](https://www.youtube.com/@ibrahimmahmoud250)

---

<div dir="rtl">

## بالعربي

الـ Skill دي بتخلّي Claude أو ChatGPT أو Gemini، لما تطلب منه بوست أو كاروسيل أو ثامبنيل أو بانر أو كفر، يسلّمك صفحة HTML فيها زرار بينزّل الديزاين كملف **PSD منظّم وقابل للتعديل**:

- **نصوص حقيقية** (Type layers) تقدر تكتب عليها وتغيّر الخط والحجم واللون.
- **أشكال فيكتور** (Live Shapes) للكروت والزراير، تغيّر الـ radius واللون والـ stroke.
- **فولدرات وأسماء طبقات** واضحة (Header, Headline, Cards, CTA…).
- **Smart Objects** للصور واللوجوهات والأيقونات.
- ظلال وشفافية وتدرّجات لونية قابلة للتعديل.
- دعم **العربي** واتجاه الكتابة من اليمين للشمال.
- كمان بتصدّر **PNG** و **PDF**، و PDF فيكتور يتفتح في Illustrator.

### طريقة التحميل والاستخدام

1. نزّل الملف المضغوط من زرار **Download** اللي فوق (أو من صفحة [Releases](https://github.com/callta-calltoaction/editable-psd-export-skill/releases)).
2. **في Claude:** ادخل **Settings › Capabilities › Skills** وارفع ملف الـ ZIP زي ما هو.
3. **في ChatGPT:** فك الضغط، واعمل Project أو Custom GPT، وارفع `SKILL.md` و `psd-engine-template.html` و `wrap_design.py`، وقوله: *"Follow SKILL.md for every design."*
4. **في Gemini:** فك الضغط، واعمل Gem وارفع نفس الـ 3 ملفات، وقوله يمشي على `SKILL.md`.
5. اطلب ديزاين، مثلاً: *"اعملي كاروسيل إنستجرام 3 سلايدات عن … بألوان البراند بتاعي، مع ملف PSD قابل للتعديل."*
6. افتح صفحة الـ HTML اللي هتطلعلك في **Chrome وانت متصل بالإنترنت**، ودوس **Download PSD**.

> ملحوظة: ثبّت الخطوط اللي ظاهرة تحت *Fonts to install* قبل ما تفتح الملف في فوتوشوب. وللنص العربي: من *Preferences › Type* اختار **Middle Eastern and South Asian**.

</div>

---

## What you get in Photoshop

| Feature | What it means |
|---|---|
| **Editable Type layers** | Real text with font, size, colour, alignment and position. Retype it directly. |
| **Live Shapes** | Cards, buttons, pills, circles and boxes are vector shapes. Change corner radius, fill and stroke from the Properties panel. |
| **Per-corner radius** | Different radius on each corner (for example `0 40px 0 40px`) is kept. |
| **Strokes** | CSS borders become shape strokes with the exact width. |
| **Gradient fills** | A CSS `linear-gradient` (2 or more stops, any angle) becomes an editable gradient fill. |
| **Real opacity** | CSS `opacity` and `rgba()` colours become layer opacity, not baked-in colours. |
| **Drop shadows** | CSS `box-shadow` and `text-shadow` become editable Drop Shadow layer effects. |
| **Smart Objects** | Photos, logos, icons and illustrations are Smart Objects: double-click to replace or edit. |
| **Folders and names** | Layers are grouped into folders named by content (Header, Headline, Cards › Card 1, CTA, Footer…). |
| **Background** | Each frame has a locked Background layer at the exact canvas size. |
| **Carousels** | All frames can be exported into one PSD, each frame in its own folder. |
| **Arabic / RTL** | Right-to-left text exports as a Type layer with right alignment and correct logical order. |

---

## Download and install

Download **[Callta Editable PSD Export Skill.zip](https://github.com/callta-calltoaction/editable-psd-export-skill/raw/main/Callta%20Editable%20PSD%20Export%20Skill.zip)**.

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

## What's in this repository

| File | Purpose |
|---|---|
| `Callta Editable PSD Export Skill.zip` | The ready-to-install skill (upload this to Claude). |
| `SKILL.md` | Instructions the model follows: markup rules, wrapping, checks, and what to tell you on delivery. |
| `psd-engine-template.html` | The export page: UI + the HTML → PSD engine, built on [ag-psd](https://github.com/Agamnentzar/ag-psd) (pinned to 34.2.4), html-to-image, JSZip and jsPDF. |
| `wrap_design.py` | Puts a design's CSS and HTML into the export page in one command. |
| `raster_psd.py` | Fallback: a layered PSD with pixel layers only (keeps folders and names). |

`wrap_design.py` usage:

```
python wrap_design.py --css design.css --body design-body.html --out page.html \
  --w 1080 --h 1350 --title "Post title" --subtitle "3 frames · 1080 × 1350 px" \
  --name file-name --asset LOGO=logo.svg
```

- `--w` / `--h`: frame size in px (any size: 1080×1350, 1080×1080, 1920×1080…).
- `--asset KEY=path`: embeds an image as a data URI wherever `{{KEY}}` appears in the markup.
- `--asset KEY=icon.svg(#ffffff)`: embeds an SVG and recolours it.

---

## The export page

Open the HTML file in **Chrome while online**. The dark side panel on the right has:

| Control | What it does |
|---|---|
| **Download PSD** / **Download Carousel PSD** | One PSD with every frame. |
| **PNG (.zip)** | All frames as PNG images in one ZIP. |
| **PDF** | All frames in one PDF, one page per frame. |
| **Frames ‹ ›** | Scroll to the previous / next frame. |
| **View slides** | Full-screen preview of the frames. |
| **Preview size** | Zoom the preview in or out. |
| **2× resolution** | Exports at double resolution. |
| **Images as Smart Objects** | On by default. Turn it off to export images as normal pixel layers. |
| **Fonts to install** | Every font the design uses, with weights and a Google Fonts link. |

Under **each frame**: **PNG**, **PSD**, **PDF** and **Illustrator** (print dialog → *Save as PDF* gives a vector PDF you can edit in Illustrator).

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
- **Arabic letters joining**: *Preferences › Type* → **Middle Eastern and South Asian**, then pick **World-Ready Layout** from the Paragraph panel menu for the Arabic layers.
- **Editing shapes**: use the Properties panel for radius, fill and stroke, and the Direct Selection tool to edit points.

## Known limits

- The page must be opened in a browser (Chrome recommended) while online, because it loads its libraries from a CDN.
- Radial / multiple gradients, inset shadows, CSS transforms, filters and blend modes export as pixels.
- Text with mixed styles inside one element takes the first style; split it into separate elements.

---

Made for **Callta Feedak**.
