# Image Catalog — Misbah Inc. Website

Add a row here whenever you add a new image. Helps avoid duplicates and makes
it easy to find which image belongs where as the library grows.

| File | Dimensions | Size | Subject / Description | Used In |
|------|-----------|------|-----------------------|---------|
| `lady-khadijah-article.jpg` | 1200 × 760 | 280 KB | AI-generated illustration: Lady Khadijah al-Kubra with Arabic calligraphy "خَدِيجَةُ الْكُبْرَى، أُمُّ الْمُؤْمِنِين". Warm gold/cream tones, heavenly setting. | `index.html` → Featured Article card (right column image) |
| `og-default.jpg` | 1200 × 630 | 28 KB | Misbah logo on dark green with a gold frame; no text so it serves all four languages. | Default `og:image`/`twitter:image` for homepages and About (en/ar/fa/ur). Replaces the never-committed `mosque-madinah-hero.jpg`. |
| `months/01.jpg` … `12.jpg` | 480 × 640 | 22–61 KB | Home "Through the Year" thumbnails, cropped from `month-*.png` | `index.html` and `ar|fa|ur/index.html` |
| `kawthar/part{1,2}-{en,ar,fa,ur}.jpg` | 1400 × 483 / 467 | 138–211 KB | Banners from the Wix Al-Kawthar posts (titles are baked into each language's image) | `articles/al-kawthar/…`, home series card |
| `kawthar/og-part{1,2}-{lang}.jpg` | 1200 × 630 | 135–193 KB | Social-share crops of the banners | OG/Twitter tags on the Al-Kawthar pages |
| `articles/<slug>-<lang>.jpg` | ≤ 1400 w | 50–400 KB | Cover image of each imported Wix article (per language; falls back to the English cover) | `articles/<slug>/` pages |
| `articles/og-<slug>-<lang>.jpg` | 1200 × 630 | ~100–200 KB | Social-share crop of the cover | OG/Twitter tags |
| `articles/thumb-<slug>-<lang>.jpg` | 480 × 270 | ~15–30 KB | Card thumbnail for the articles indexes | `articles/index.html`, `/ar|fa|ur/articles/` |
| `articles/khutbat-al-muttaqin-{1..14}-en.jpg`, `og-…`, `thumb-…`, `khutbat-al-muttaqin-cover-en.jpg` | 1200 × 630 / 480 × 270 | ~50–90 KB | Sermon of Muttaqin covers: series cover and parts 1–13 are the supplied posters (parts: 720 × 1280 portrait banner; og/thumb = letterboxed on a blurred copy); part 14 is a generated card (Pillow) | `articles/khutbat-al-muttaqin/…`, homepage "Latest series" card, articles index |
| `articles/{muharram-safar,ghadir}-booklets-<n>-en.jpg`, `og-…`, `thumb-…`, `articles/<series>/<n>/*.jpg` | banner 720 w / OG 1200 × 630 / thumb 480 × 270 / body ≤ 960 w | 15–120 KB each | Booklet covers and the illustrations and Arabic-line crops extracted from the PDF booklets (build_booklets.py) | `articles/muharram-safar-booklets/…`, `articles/ghadir-booklets/…` |

---

## Naming conventions

- All lowercase, words separated by hyphens: `subject-description.jpg`
- Include a hint of the subject and its role: `lady-khadijah-article`, `mosque-madinah-hero`
- JPEG for photos, PNG only if transparency is needed
- Target: ≤ 150 KB for article cards, ≤ 200 KB for hero/full-width images
- Recommended dimensions: 1200 × 760 px for article cards (matches the 600 × 380 card box at 2×), 1200 × 675 px for 16:9 hero banners

## images/topics/ (homepage Topics cards, 640×360, made from existing images)
| File | Source | Used in |
|---|---|---|
| al-kawthar.jpg | kawthar/part1-en.jpg (letterboxed) | homepage Topics |
| lady-khadijah.jpg | lady-khadijah-article.jpg (crop) | homepage Topics |
| imam-hussain.jpg | articles/morning-and-evening-mourning-1-en.jpg | homepage Topics |
| holy-prophet.jpg | articles/virtues-of-the-messenger-of-allah-en.jpg | homepage Topics (fa/ur fallback) |
| khutbat-al-muttaqin.jpg | articles/khutbat-al-muttaqin-cover-en.jpg (centre crop) | homepage Topics (EN only) |
| recognition-of-arbaeen.jpg, morning-and-evening-mourning.jpg | articles/recognition-of-arbaeen-1-en.jpg, articles/morning-and-evening-mourning-2-en.jpg (centre crop) | homepage Topics (EN) |
| muharram-safar-booklets.jpg, ghadir-booklets.jpg, ramadan-booklets.jpg | articles/og-<series>-1-en.jpg (crop) | homepage Topics (EN) |

## images/home/ (homepage section backgrounds)
| File | Size | Source | Used in |
|---|---|---|---|
| muttaqin-section.jpg | 1920 × 900, ~115 KB | text-free strip of the Sermon of Muttaqin poster (city + crowd), sky extended and darkened | `index.html` → "Latest series" section background |
| muttaqin-section-mobile.jpg | 720 × 600, ~36 KB | crop of the same | same, ≤ 700 px wide |
| feat-khadijah-{biography,poems,ziyarat}-v4.jpg | 800 × 800 | square; ziyarat = full poster, others = whole lady-khadijah-article.jpg on a blurred fill (same image ×3; no cut-off calligraphy) | homepage Featured section, Lady Khadijah series cards (all languages) |

| lady-khadijah-ziyarat-poster.jpg | 1200 × 1200 | user-supplied poster | Ziyarat series; source for feat-khadijah-ziyarat-v3.jpg and the ziyarat covers |
| lady-khadijah-poems-poster.jpg | 1200 × 1200 | user-supplied poster | Poems series; source for feat-khadijah-poems-v5.jpg and the poems covers |
| lady-khadijah-biography-poster.jpg | 1000 × 1250 | user-supplied poster | Biography series; source for feat-khadijah-biography-v5.jpg and the biography covers |
| occasions-of-jumada-al-ula-{en,ar,fa,ur}.jpg, og-, thumb-, -mobile.jpg | 1600×900 / 1200×630 / 480×252 / 1000×1000 | user-supplied (wide + square) | Jumada al-Ula occasions article |
| kawthar-part-{8,9}.jpg (+ articles/al-kawthar-part-{8,9}-{lang}, og-, thumb-) | 450 × 800 (enlarged to 720 × 1280) | the English channel's picture for the part (en #24024, #24075) | Kawthar Parts 8–9, all languages |
| mother-of-the-pure-imams-in-the-quran.jpg | 640 × 800 | the English channel's series picture (en #23855) | "The Mother of the Pure Imams in the Qur'an": source of articles/*-cover-{lang} |
| peace-be-upon-baqiyyatullah.jpg | 800 × 800 | the English channel's series picture (en #23678) | "Peace Be upon Baqiyyatullah": source of articles/*-cover-{lang} |
| articles/{she-was-a-light-named-fatimah,fatimi-supplications,lady-khadijah-in-the-fatimiyya-days}-cover-{lang}.jpg, og-, thumb- | 1200 × 630 / 480 × 270 | og-default.jpg on a blurred fill, until each series has a picture of its own | those series (build_tg_series.py) |
| tg-series/seerah-fatimi-{1..8}.jpg, tg-series/baqiyyatullah-is-best-for-you-{2,4}.jpg | 800 × 800 | the English channel's picture posted with each part (the photo message just before the text) | those parts' banners / og / thumbs; part 1 of Seerah and part 4 (Name 66) of the titles series are also the series covers |
| martyrdom-of-imam-al-hadi.jpg, tg-series/martyrdom-of-imam-al-hadi-{1..4}.jpg | 800 × 800 | the English channel's pictures (en #24232, 24235, 24238, 24246, 24248) | "The Martyrdom of Imam al-Hadi": series cover and the four parts, source of articles/*-{lang} |
