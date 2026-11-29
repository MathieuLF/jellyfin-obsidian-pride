# Changelog

All notable changes to Jellyfin Obsidian Pride are listed here.

## [2.2.1] - 2026-11-29

### Fixed
- Guarded `#itemDetailPage` containers (`.trackSelections`, `.selectContainer`, `.itemExternalLinks`, `.itemGenres`, `.itemTags`) with `:not(.hide)` and added a `#itemDetailPage .hide` failsafe so hidden empty track pickers no longer appear on Series, People, or single-version Movie pages.
- Forced `opacity: 1` and full `--text-primary` contrast on disabled video spec selects (`select.detailTrackSelect[disabled]`).
- Aligned `.overview-controls` / `.overview-expand` ("Show more") to the `74ch` synopsis column instead of the far right edge of wide screens.
- Replaced flex `gap` on `.itemTags`, `.itemGenres`, and `.itemExternalLinks` with direct pill margins and added localized `--label-tags` (`Tags:` / `Tags :` / `Etiquetas:` / `Tag:`) so Jellyfin's 0px text separators no longer shift pills right or double spacing.
- Positioned `.detailLogo` below the floating app bar (`top: max(76px, 8vh)`) with `background-size: contain` to prevent top clipping.
- Fixed asymmetric row dividers inside `.trackSelections` (`gap: 0` + equal `6px` padding + sibling `border-top` so dividers are centered 6px/6px and never leave a trailing line when Subtitles is `.hide`).
- Scoped `.card:focus-within .cardOverlayContainer` to fine-pointer desktop devices to prevent sticky overlays on touch WebViews, and added RTL alignment for `.detailLogo`.
- Added an automated CI check in `scripts/build_and_audit.py` preventing `display: !important` rules on `#itemDetailPage` containers without `:not(.hide)`.

## [2.2.0] - 2026-11-29

### Changed
- Moved remaining hardcoded header, drawer, dialog, toast, skip-button, badge, and CTA glow colors into CSS custom properties (`--surface-r/g/b`, `--surface-rgb`, `--header-gradient`, `--header-glass-gradient`, `--classic-header-gradient`, `--drawer-gradient`, `--dialog-gradient`, `--skip-gradient`, `--badge-count-gradient`, `--toast-bg`, `--cta-glow`).
- Updated all five presets (`trans`, `bi`, `lesbian`, `nonbinary`, `oled-pure`) to override surface and chrome tokens consistently, including neutral black chrome in `oled-pure.css`.
- Increased desktop `#itemDetailPage .itemName` clamp from 2 to 3 lines so longer titles are not cut off early.
- Added `min-width: 180px` on home `CollectionFolder` cards so higher `--library-columns` values do not crush cards on portrait tablets.
- Added a subtle dark top hairline on `.itemProgressBar` for contrast over light-bottomed posters.
- Removed the redundant 1.99 MB `assets/preview.png` file (replaced by `assets/preview.webp`) and added the CI badge to `README.md`.

### Added
- Styled the Search input and suggestions (`.searchfields-txtSearch`, `.searchSuggestionsList`).
- Styled playback and context Action Sheet items (`.actionSheetMenuItem`, `.actionSheetScroller`), `.osdTitle`, and `.osdPoster-img`.
- Styled Jellyfin 12 MUI components (`.MuiSkeleton-root`, `.MuiChip-filled.MuiChip-colorDefault`, `.MuiSwitch-switchBase`, `.MuiTabs-indicator`, `.MuiLinearProgress-root`, `.MuiCircularProgress-root`, `.MuiAlert-root`).
- Added top-weighted portrait framing (`center 20%`) for cast cards (`.personCard`, `#castCollapsible`), rounded episode thumbnails (`#childrenContent .listItemImage-large`), avatar ring (`.headerUserButtonRound`), and `::selection` highlight with legacy fallback.
- Added compact landscape phone rules for the video OSD (`@media (max-height: 500px) and (orientation: landscape)`).
- Added synced `v2.2.0` version headers across `theme.css`, `theme.min.css`, `presets/*.css`, and `addons/*.css`, plus `--obsidian-pride-version: "2.2.0"` in `:root` (verified in CI against `CHANGELOG.md`).
- Extended `scripts/build_and_audit.py` to check WCAG AA contrast on `--badge-count-gradient`, `--pride-cta`, and `--pride-cta-hover` stops across `theme.css` and all presets, and to catch hardcoded purple chrome values outside `:root`.

## [2.1.0] - 2026-11-28

### Fixed
- Split `:focus-visible` selectors out of comma-separated rule lists (`.mdl-slider`, `.skip-button`, `.card.show-focus:focus`) so older Chromium WebViews on LG webOS and Samsung Tizen do not drop the entire rule.
- Replaced bare `inset: 0` on `#itemDetailPage .itemBackdrop::after` with `top/right/bottom/left: 0`, added fallbacks before `max(..., env(safe-area-inset-*))`, and replaced `-inline`/`-block` properties with standard directional equivalents.
- Wired `:root` color tokens (`--accent-*`, `--primary-r/g/b`, `--bg-*`, `--focus-ring`, `--focus-glow`) into native `--jf-palette-*` tokens and UI surfaces without `color-mix()`.
- Fixed `--jf-palette-primary-contrastText` and `--jf-palette-error-contrastText` to `#0b0914` (6.90:1 AA+ on `#b77cff` instead of 2.86:1 with white) and raised `--text-muted` to `#9da8cb`.
- Fixed overridden mobile rules (`max-width: 511.98px`) on `#itemDetailPage .trackSelections`, protected `.hide` on `.detailLogo` and `.selectArrowContainer`, hid chevrons on `select[disabled]`, and localized the external links prefix via `--label-external-links` (`"Links:"` default, plus `:lang(fr)`, `:lang(es)`, `:lang(it)`).
- Removed universal `*` selectors (`scrollbar-width`, `html.layout-tv *`, and `prefers-reduced-motion` spinner freeze), standardized `font-weight` values (`500`/`600`/`700`), and trimmed redundant `!important` flags.

### Added
- Configurable `--library-columns` variable (default `3`) for home `CollectionFolder` cards.
- Styling for Live TV / EPG Guide, Music / Now Playing, synchronized lyrics, SyncPlay status, and plain-text video subtitles.
- Presets (`presets/trans.css`, `bi.css`, `lesbian.css`, `nonbinary.css`, `oled-pure.css`) and add-on (`addons/hide-library-labels.css`).
- Minified `theme.min.css`, Python audit/minify script (`scripts/build_and_audit.py`), GitHub Actions CI workflow (`.github/workflows/ci.yml`), and `assets/preview.webp` (-87% vs `preview.png`).

## [2.0.0] - 2026-10-27

### Added
- Initial release of Jellyfin Obsidian Pride for Jellyfin 12.
