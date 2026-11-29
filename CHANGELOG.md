# Changelog

All notable changes to **Jellyfin Obsidian Pride** are documented in this file.

## [2.2.0] — 2026-11-29

### Fixed & Improved
- **End-to-end preset coherence**: Tokenized all remaining hardcoded purple chrome (`--surface-r/g/b`, `--surface-rgb`, `--header-gradient`, `--header-glass-gradient`, `--classic-header-gradient`, `--drawer-gradient`, `--dialog-gradient`, `--skip-gradient`, `--badge-count-gradient`, `--toast-bg`, `--cta-glow`) and updated all 5 presets (`trans`, `bi`, `lesbian`, `nonbinary`, `oled-pure`) so headers, drawers, dialogs, toasts, panels, borders, and glows fully match each preset — including true neutral OLED chrome in `oled-pure.css`.
- **Extended Jellyfin 12 UI polish**:
  - Styled Search bar & suggestions (`.searchfields-txtSearch`, `.searchSuggestionsList`).
  - Styled Action Sheet menus (`.actionSheetMenuItem`) for playback audio/subtitle/quality menus and context sheets, plus `.osdTitle` and `.osdPoster-img`.
  - Styled modern Jellyfin 12 MUI React components: `.MuiSkeleton-root`, `.MuiChip-root`, `.MuiSwitch-root`, `.MuiTabs-indicator`, `.MuiLinearProgress-root`, `.MuiCircularProgress-root`, and `.MuiAlert-root`.
  - Added portrait-aware top framing (`center 20%`) on cast cards (`.personCard`, `#castCollapsible`), rounded episode thumbnails (`#childrenContent .listItemImage-large`), avatar ring (`.headerUserButtonRound`), and themed `::selection`.
- **Cross-device ergonomics**:
  - Added compact mobile landscape video OSD rules (`@media (max-height: 500px) and (orientation: landscape)`).
  - Increased desktop `#itemDetailPage .itemName` clamp from 2 to 3 lines to prevent cutting long movie/episode titles.
  - Added `min-width: 180px` safeguard on `CollectionFolder` cards so setting `--library-columns: 4` or `5` never crushes cards on portrait tablets.
  - Added subtle dark top hairline on `.itemProgressBar` to maintain visibility over bright-bottomed thumbnails.
- **Stricter automated audit & leaner repo**:
  - Extended `scripts/build_and_audit.py` to enforce WCAG AA contrast on gradient stops (`--badge-count-gradient`, `--pride-cta`) across the main theme and every preset, and to block hardcoded purple chrome leaks outside `:root`.
  - Removed redundant 1.99 MB `assets/preview.png` (replaced by 254 KB `assets/preview.webp`) and added the CI status badge to `README.md`.

## [2.1.0] — 2026-11-28

### Fixed (Cross-Device Jellyfin App & Smart TV WebView Compatibility)
- **Smart TV `:focus-visible` bug**: Isolated all `:focus-visible` rules from comma-separated selector lists (`.mdl-slider`, `.skip-button`, `.card.show-focus:focus`) so older Chromium WebViews on LG webOS and Samsung Tizen (< Chromium 86) no longer drop the entire focus/hover rule.
- **Legacy TV fallbacks**: Replaced bare `inset: 0` on `#itemDetailPage .itemBackdrop::after` with `top/right/bottom/left: 0`, added physical fallbacks before `max(..., env(safe-area-inset-*))`, and replaced `padding-inline/block` / `margin-inline/block` with standard directional properties.
- **Working color overrides**: Connected `--accent-main`, `--accent-strong`, `--accent-rose`, `--accent-cyan`, `--accent-emerald`, `--bg-*`, `--focus-ring`, `--focus-glow`, and TV-safe RGB channels (`--primary-r/g/b`) across all native `--jf-palette-*` tokens and UI surfaces (zero `color-mix()`, 100% Smart TV safe).
- **WCAG AA+ contrast**: Updated `--jf-palette-primary-contrastText` and `--jf-palette-error-contrastText` to `#0b0914` (6.90:1 AA+ on `#b77cff`, replacing the failing 2.86:1 `#ffffff` pairing) and brightened `--text-muted` to `#9da8cb` (AAA on void & elevated surfaces).
- **Item Detail fixes (`#itemDetailPage`)**:
  - Fixed dead mobile `@media (max-width: 511.98px)` overrides on `.trackSelections` and added compact label widths for narrow phones.
  - Protected `.hide` state on `.detailLogo:not(.hide)` and `.selectArrowContainer:not(.hide)`, and hid dropdown chevrons on disabled single-track selects (`select[disabled]`).
  - Internationalized the external links label via `--label-external-links` (`"Links:"` by default, automatic `"Fiches & Liens :"` on `:lang(fr)`, plus `:lang(es)` and `:lang(it)`).
- **Performance**: Removed universal `*` selectors (`scrollbar-width`, `html.layout-tv *`, and `prefers-reduced-motion` spinner freeze), standardized non-standard `font-weight` values (`550`/`650`/`750` → `500`/`600`/`700`), and reduced redundant `!important` declarations.

### Added
- **Configurable Home library columns**: Expose `--library-columns` (default `3`) on `CollectionFolder` cards so servers with 4–6+ libraries can adjust layout in 1 line of Custom CSS.
- **Extended Jellyfin 12 UI coverage**: Added themed styles for **Live TV & EPG Guide** (`#guidePage`, `.programCell`, `.guide-currentTimeIndicatorDot`), **Music / Now Playing & Synchronized Lyrics** (`.nowPlayingBar`, `.lyricsLine`), **SyncPlay** indicator, and **HTML video subtitles** legibility.
- **Community Presets & Add-ons**:
  - `presets/trans.css`, `presets/bi.css`, `presets/lesbian.css`, `presets/nonbinary.css`, `presets/oled-pure.css`
  - `addons/hide-library-labels.css` (hides duplicate labels under custom library cover art)
- **Minified build & Automated Audit CI**:
  - Generated `theme.min.css` (~21% smaller for CDN & offline `branding.xml` paste).
  - Added zero-dependency `scripts/build_and_audit.py` and `.github/workflows/ci.yml` checking WebView/TV safety, zero unused tokens, and WCAG contrast.
- **Optimized WebP preview**: Added `assets/preview.webp` (~90% smaller than `preview.png`).

## [2.0.0] — 2026-10-27
- Initial public release of Jellyfin Obsidian Pride theme v2.0 for Jellyfin 12.
