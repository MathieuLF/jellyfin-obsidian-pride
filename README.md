<div align="center">

# 🏳️‍🌈 Jellyfin Obsidian Pride

**A sleek, high-performance OLED dark theme with Progress Pride cinema accents for Jellyfin 12.**

[![Jellyfin 12 Compatible](https://img.shields.io/badge/Jellyfin-12.x%20Ready-00a4dc?style=for-the-badge&logo=jellyfin&logoColor=white)](https://jellyfin.org)
[![CSS Audit CI](https://img.shields.io/github/actions/workflow/status/MathieuLF/jellyfin-obsidian-pride/ci.yml?branch=main&label=CSS%20%26%20WCAG%20CI&style=for-the-badge)](https://github.com/MathieuLF/jellyfin-obsidian-pride/actions/workflows/ci.yml)
[![Performance 60fps](https://img.shields.io/badge/Performance-60%20fps%20No--Jank-success?style=for-the-badge)](https://github.com/MathieuLF/jellyfin-obsidian-pride)
[![License: MIT](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)](LICENSE)
[![Zero External Dependencies](https://img.shields.io/badge/Privacy-100%25%20Offline%20Safe-blueviolet?style=for-the-badge)](#features)

<br/>

![Jellyfin Obsidian Pride Preview](assets/preview.webp)

</div>

---

## ✨ Features

- **🖤 Obsidian Velvet Canvas (`#070811` → `#161a30`)**: Deep blacks tuned for OLED displays and cinema HDR contrast, with verified WCAG AA+/AAA typography (`#f7f4ff` primary, `#bcc3df` secondary, `#9da8cb` muted).
- **🏳️‍🌈 Progress Pride Palette & Community Presets**: Sophisticated, queer-cinema editorial accents — plus 1-line optional presets (**Trans**, **Bi**, **Lesbian**, **Non-Binary**, and **Pure OLED `#000000`**).
- **⚡ 60 FPS Butter-Smooth Scrolling**:
  - **Zero `:has()` & zero universal `*` selectors**: Eliminates expensive DOM style recalculations over massive libraries (20,000+ items) and low-power TVs.
  - **Zero GPU jank**: No `backdrop-filter` or blur on scrolling cards, progress bars, or Smart TV UI.
  - **100% Offline & Private**: Zero external font calls (`@import`), zero remote tracking scripts, pure local CSS.
- **📱 True Cross-Device Jellyfin App Matrix**:
  - **Mobile Apps (`< 640px`, iOS / Android WebView)**: Full notch & safe-area inset support (`env(safe-area-inset-*)`), thumb-friendly ≥ 44px touch targets, responsive episode & track selection panels.
  - **Tablet (iPads 768–1024px)**: Fixes title clipping and layout overflow bugs.
  - **Desktop & Jellyfin Media Player**: Configurable library showcase (`--library-columns`), subtle fine-pointer hover lifts, and clean alignment.
  - **Smart TV Apps (LG webOS, Samsung Tizen, Android TV, HTPC)**: High-visibility D-pad focus rings (`3.5px` + glowing halo) and strict legacy-WebView compatibility (isolated `:focus-visible`, physical fallbacks for `max()`/layout, RGB channel tokens with zero `color-mix()`).
- **🎬 Full Jellyfin 12 UI Coverage**:
  - **Cinema Detail View (`#itemDetailPage`)**: Clean `32.45vw` desktop alignment, `.hide`-safe ClearLogo & disabled-track handling, 3-line desktop title wrapping, portrait-friendly cast framing, uniform `36px` tech specs panel, localized external link pill badges (**TMDB**, **IMDb**, **Trakt**, **TheTVDB**).
  - **Video Player OSD & Landscape Mobile**: Transparent shell protection, tactile Pride scrubber, Trickplay thumbnails, Skip Intro / Media Segments, Up Next, themed audio/subtitle action sheets, compact landscape phone OSD, and crisp subtitle legibility.
  - **Search, Live TV / EPG, Music, SyncPlay & MUI 12**: Styled search bar & suggestions, EPG guide with current-time indicator, Now Playing bar, synchronized lyrics highlights, SyncPlay status, and dark obsidian MUI Skeletons, Chips, Switches, Tabs & Progress bars.

---

## 🚀 Quick Install (1 Click)

1. Open your **Jellyfin Dashboard** (`Admin` → `Dashboard`).
2. Navigate to **General** → **Branding**.
3. In the **Custom CSS code** textarea, add the minified build (recommended for fastest startup):

```css
@import url("https://cdn.jsdelivr.net/gh/MathieuLF/jellyfin-obsidian-pride@main/theme.min.css");
```

*(Prefer the readable source? Use `theme.css` instead of `theme.min.css`. Once tagged releases are published, pin `@v2` for automatic non-breaking updates.)*

4. Click **Save**, then hard-refresh your browser (`Ctrl + F5` or `Cmd + Shift + R`) or restart your Jellyfin app.

> [!TIP]
> **Alternative (100% Offline / Self-Hosted without CDN)**:
> Copy the contents of [`theme.min.css`](theme.min.css) (or [`theme.css`](theme.css)) and paste it directly into the **Custom CSS code** box.

---

## 🎨 Presets, Add-ons & Customizations

### Optional Pride & OLED Presets
Import any preset **directly below** the main `@import` line:

```css
@import url("https://cdn.jsdelivr.net/gh/MathieuLF/jellyfin-obsidian-pride@main/theme.min.css");
@import url("https://cdn.jsdelivr.net/gh/MathieuLF/jellyfin-obsidian-pride@main/presets/trans.css");
```

| File | Description |
| :--- | :--- |
| [`presets/trans.css`](presets/trans.css) | Trans Pride sky blue, soft pink & white accents |
| [`presets/bi.css`](presets/bi.css) | Bi Pride magenta, lavender & royal blue accents |
| [`presets/lesbian.css`](presets/lesbian.css) | Lesbian Pride sunset coral, rose & plum accents |
| [`presets/nonbinary.css`](presets/nonbinary.css) | Non-Binary Pride gold, white & amethyst accents |
| [`presets/oled-pure.css`](presets/oled-pure.css) | True `#000000` OLED black canvas (disables ambient aurora) |
| [`addons/hide-library-labels.css`](addons/hide-library-labels.css) | Hides duplicate text labels under custom library folder covers |

### CSS Variable Overrides
Override any design token in `:root` below your `@import`. Update `--primary-r`, `--primary-g`, `--primary-b` alongside `--accent-main` so translucent tints also adapt on Smart TVs:

```css
:root {
  --primary-r: 183;               /* Primary RGB channels (TV-safe tints) */
  --primary-g: 124;
  --primary-b: 255;
  --accent-main: #b77cff;         /* Main orchid purple accent */
  --accent-strong: #8b47e6;       /* Darker accent for active pills & checks */
  --accent-rose: #ff63a8;         /* Secondary rose-magenta / favorites */
  --focus-ring: #f5c2ff;          /* Keyboard & Smart TV D-pad focus outline */
  --library-columns: 3;           /* Home library columns on tablet/desktop (e.g. 3, 4, 5) */
  --rounded-cards: 14px;          /* Poster & card corner radius */
  --label-external-links: "Links:"; /* Auto-localized for FR/ES/IT, or set "" to hide */
}
```

### Custom Library Folder Covers
To display custom full-bleed cover art on your Home screen library folders (*Films*, *Séries*, etc.), open the library in Jellyfin Web, copy its `topParentId` from the browser URL, and append this below `@import`:

```css
/* Replace YOUR_ITEM_ID with the topParentId from your library URL */
.card[data-id="YOUR_ITEM_ID"] .cardImageContainer {
  background-image: url("/Items/YOUR_ITEM_ID/Images/Primary") !important;
  background-size: cover !important;
  background-position: center !important;
}

.card[data-id="YOUR_ITEM_ID"] .cardImageIcon {
  display: none !important;
}
```

*(Tip: Combine with `addons/hide-library-labels.css` if your artwork already displays the library title.)*

---

## 📺 Client Compatibility

| Client | Supported | Notes |
| :--- | :---: | :--- |
| **Web Browsers** (Chrome, Firefox, Safari, Edge) | ✅ **100%** | Full support across desktop, tablet, and mobile. |
| **Jellyfin Mobile App** (iOS / Android) | ✅ **100%** | Native WebView client automatically inherits custom CSS & safe areas. |
| **Jellyfin Media Player** (Windows, macOS, Linux) | ✅ **100%** | Full support. |
| **Smart TV Web Apps** (LG webOS, Samsung Tizen) | ✅ **100%** | Tested for legacy Chromium WebView safety, D-pad focus & 10-foot UI. |
| *Swiftfin (Apple TV)* / *Roku* / *Android TV Native* | ❌ | Native OS clients do not render web Custom CSS. |

---

## 🛠️ Development & Verification

This repository requires **zero Node/npm dependencies**. After editing `theme.css`, run the built-in Python validator & minifier:

```bash
python scripts/build_and_audit.py          # Audit CSS + rebuild theme.min.css
python scripts/build_and_audit.py --check  # Verify all checks & minification (used by CI)
```

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for details.

Developed with 💜 by [MathieuLF](https://github.com/MathieuLF).
