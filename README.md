<div align="center">

# Jellyfin Obsidian Pride

Dark OLED theme with Progress Pride accents for Jellyfin 12.

[![Jellyfin 12](https://img.shields.io/badge/Jellyfin-12.x-00a4dc?style=for-the-badge&logo=jellyfin&logoColor=white)](https://jellyfin.org)
[![CI](https://img.shields.io/github/actions/workflow/status/MathieuLF/jellyfin-obsidian-pride/ci.yml?branch=main&label=Audit%20CI&style=for-the-badge)](https://github.com/MathieuLF/jellyfin-obsidian-pride/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)](LICENSE)

<br/>

![Jellyfin Obsidian Pride Preview](assets/preview.webp)

</div>

---

## Features

- **OLED dark palette** (`#070811` to `#161a30`) with WCAG AA+/AAA contrast on text, buttons, and badges.
- **Progress Pride accents & presets**: purple/rose/cyan spectrum accents by default, plus optional 1-line presets for Trans, Bi, Lesbian, Non-Binary, and Pure OLED (`#000000`).
- **Lightweight & offline**: pure CSS with zero external fonts, scripts, or `@import` calls; avoids `:has()`, `color-mix()`, and universal `*` selectors so large libraries stay smooth.
- **Cross-device support**:
  - **Mobile (iOS / Android WebView)**: notch & `safe-area-inset` handling, ≥ 44px touch targets, compact landscape video OSD, responsive track picker.
  - **Desktop & Jellyfin Media Player**: configurable home library columns (`--library-columns`), subtle hover states, clean `32.45vw` detail page alignment.
  - **Smart TV (LG webOS, Samsung Tizen, Android TV)**: high-contrast D-pad focus rings and fallbacks for older Chromium WebViews.
- **Full Jellyfin 12 UI coverage**: Home, Item Detail (`#itemDetailPage`), Video OSD (scrubber, Trickplay, Skip Intro, Up Next, audio/subtitle sheets, subtitles), Search, Cast & Episodes, Live TV / EPG, Music / Lyrics, SyncPlay, and MUI 12 components.

---

## Install

1. Open **Admin → Dashboard → General → Branding**.
2. Paste this line into **Custom CSS code**:

```css
@import url("https://cdn.jsdelivr.net/gh/MathieuLF/jellyfin-obsidian-pride@main/theme.min.css");
```

*(Use `theme.css` instead of `theme.min.css` if you prefer the unminified source. Once releases are tagged, you can pin `@v2`.)*

3. Click **Save** and hard-refresh (`Ctrl + F5` / `Cmd + Shift + R`) or restart your Jellyfin app.

> [!TIP]
> **Offline / self-hosted**: copy the contents of [`theme.min.css`](theme.min.css) directly into the **Custom CSS code** box instead of using jsDelivr.

---

## Presets & Add-ons

Add any preset or add-on **below** the main `@import`:

```css
@import url("https://cdn.jsdelivr.net/gh/MathieuLF/jellyfin-obsidian-pride@main/theme.min.css");
@import url("https://cdn.jsdelivr.net/gh/MathieuLF/jellyfin-obsidian-pride@main/presets/trans.css");
```

| File | Description |
| :--- | :--- |
| [`presets/trans.css`](presets/trans.css) | Trans Pride palette |
| [`presets/bi.css`](presets/bi.css) | Bi Pride palette |
| [`presets/lesbian.css`](presets/lesbian.css) | Lesbian Pride palette |
| [`presets/nonbinary.css`](presets/nonbinary.css) | Non-Binary Pride palette |
| [`presets/oled-pure.css`](presets/oled-pure.css) | True `#000000` OLED background and neutral dark panels (can be combined with any color preset) |
| [`addons/hide-library-labels.css`](addons/hide-library-labels.css) | Hides text labels under home screen library covers |

---

## Customization

### CSS variables

Override variables in `:root` below your `@import`. Keep `--primary-r/g/b` in sync with `--accent-main` so translucent tints also update on Smart TVs:

```css
:root {
  --primary-r: 183;
  --primary-g: 124;
  --primary-b: 255;
  --accent-main: #b77cff;
  --accent-strong: #8b47e6;
  --accent-rose: #ff63a8;
  --focus-ring: #f5c2ff;
  --library-columns: 3;            /* Home library columns on tablet/desktop */
  --rounded-cards: 14px;
  --label-external-links: "Links:"; /* Auto-switches for FR/ES/IT, or "" to hide */
}
```

### Custom library folder covers

Open a library in Jellyfin Web, copy its `topParentId` from the URL, and append:

```css
.card[data-id="YOUR_ITEM_ID"] .cardImageContainer {
  background-image: url("/Items/YOUR_ITEM_ID/Images/Primary") !important;
  background-size: cover !important;
  background-position: center !important;
}

.card[data-id="YOUR_ITEM_ID"] .cardImageIcon {
  display: none !important;
}
```

If your cover image already contains the library name, combine this with `addons/hide-library-labels.css`.

---

## Client Compatibility

| Client | Support | Notes |
| :--- | :---: | :--- |
| **Web browsers** (Chrome, Firefox, Safari, Edge) | Yes | Desktop, tablet, and mobile. |
| **Jellyfin Mobile** (iOS / Android) | Yes | WebView client inherits Custom CSS and safe areas. |
| **Jellyfin Media Player** (Windows, macOS, Linux) | Yes | Full support. |
| **Smart TV Web Apps** (LG webOS, Samsung Tizen) | Yes | D-pad focus rings and older Chromium WebView fallbacks. |
| *Swiftfin (Apple TV)* / *Roku* / *Android TV Native* | No | Native clients do not load web Custom CSS. |

---

## Development

No Node/npm tooling required. After editing `theme.css`, regenerate `theme.min.css` and run the checks with Python 3:

```bash
python scripts/build_and_audit.py          # Audit CSS and rebuild theme.min.css
python scripts/build_and_audit.py --check  # Verify checks and minification (CI)
```

---

## License

MIT. See [`LICENSE`](LICENSE).
