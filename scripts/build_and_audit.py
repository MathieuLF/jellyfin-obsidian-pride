#!/usr/bin/env python3
"""
Jellyfin Obsidian Pride - CSS audit, WCAG contrast check, and minifier.
Zero external dependencies (Python 3.9+ stdlib only).

Usage:
  python scripts/build_and_audit.py           # Audit all CSS + generate theme.min.css
  python scripts/build_and_audit.py --check   # Audit all CSS + verify theme.min.css is up to date
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEME_CSS = ROOT / "theme.css"
THEME_MIN_CSS = ROOT / "theme.min.css"
CHANGELOG_MD = ROOT / "CHANGELOG.md"
METADATA_TOKENS = {"--obsidian-pride-version"}


def extract_theme_version(css: str) -> str | None:
    m = re.search(r"^\s*Version:\s*([0-9]+\.[0-9]+\.[0-9]+)\s*$", css, re.MULTILINE)
    return m.group(1) if m else None


def min_header(version: str) -> str:
    return f"/* Jellyfin Obsidian Pride v{version} (MIT) - https://github.com/MathieuLF/jellyfin-obsidian-pride */\n"


def strip_comments(css: str) -> str:
    """Remove CSS /* ... */ comments while preserving quoted strings."""
    out: list[str] = []
    i = 0
    n = len(css)
    in_quote: str | None = None
    while i < n:
        ch = css[i]
        if in_quote:
            out.append(ch)
            if ch == "\\" and i + 1 < n:
                out.append(css[i + 1])
                i += 2
                continue
            if ch == in_quote:
                in_quote = None
            i += 1
        elif ch in ('"', "'"):
            in_quote = ch
            out.append(ch)
            i += 1
        elif ch == "/" and i + 1 < n and css[i + 1] == "*":
            end = css.find("*/", i + 2)
            if end == -1:
                break
            i = end + 2
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def minify_css(css: str, version: str) -> str:
    """Safe, string-aware CSS minifier preserving calc() operators and var() spacing."""
    no_comments = strip_comments(css)
    tokens: list[tuple[str, str]] = []
    i = 0
    n = len(no_comments)
    buf: list[str] = []

    def flush_code() -> None:
        if buf:
            tokens.append(("code", "".join(buf)))
            buf.clear()

    while i < n:
        ch = no_comments[i]
        if ch in ('"', "'"):
            flush_code()
            q = ch
            s = [ch]
            i += 1
            while i < n:
                c = no_comments[i]
                s.append(c)
                if c == "\\" and i + 1 < n:
                    s.append(no_comments[i + 1])
                    i += 2
                    continue
                if c == q:
                    i += 1
                    break
                i += 1
            tokens.append(("str", "".join(s)))
        else:
            buf.append(ch)
            i += 1
    flush_code()

    out: list[str] = []
    for kind, val in tokens:
        if kind == "str":
            out.append(val)
            continue
        # Collapse whitespace runs to a single space
        s = re.sub(r"\s+", " ", val)
        # Tighten around safe structural delimiters (NOT + or - to preserve calc())
        s = re.sub(r"\s*([{}:;,>~])\s*", r"\1", s)
        # Preserve space after `and` / `or` / `not` before `(` in @media / @supports
        # Never insert a space inside pseudo-class `:not(...)`!
        s = re.sub(r"(?<!:)\b(and|or|not)\(", r"\1 (", s)
        # Remove space right after ( or before )
        s = re.sub(r"\(\s+", "(", s)
        s = re.sub(r"\s+\)", ")", s)
        # Remove trailing semicolon before closing brace
        s = s.replace(";}", "}")
        # Remove space before !important
        s = s.replace(" !important", "!important")
        out.append(s)

    result = "".join(out).strip()
    return min_header(version) + result + "\n"


def rel_luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))

    def channel(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = sorted((rel_luminance(fg), rel_luminance(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def check_brace_balance(css: str, label: str, errors: list[str]) -> None:
    clean = strip_comments(css)
    depth = 0
    in_quote: str | None = None
    i = 0
    while i < len(clean):
        ch = clean[i]
        if in_quote:
            if ch == "\\":
                i += 2
                continue
            if ch == in_quote:
                in_quote = None
        elif ch in ('"', "'"):
            in_quote = ch
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                errors.append(f"{label}: unmatched closing brace '}}'")
                return
        i += 1
    if in_quote:
        errors.append(f"{label}: unclosed string literal ({in_quote})")
    if depth != 0:
        errors.append(f"{label}: unbalanced braces (net depth {depth})")


def audit_file(path: pathlib.Path, is_main: bool, errors: list[str]) -> dict[str, int]:
    css = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT).as_posix()
    check_brace_balance(css, rel, errors)
    clean = strip_comments(css)
    lines = clean.splitlines()

    # 1. Forbidden performance / compatibility patterns for Jellyfin apps (WebView / TV)
    if re.search(r":has\s*\(", clean):
        errors.append(f"{rel}: forbidden :has() selector detected")
    if re.search(r"@import\b", clean):
        errors.append(f"{rel}: external @import detected (theme must be 100% offline-safe)")
    if re.search(r"color-mix\s*\(", clean):
        errors.append(f"{rel}: color-mix() detected (unsupported on LG webOS / Samsung Tizen TVs)")
    if re.search(r"(?<![a-zA-Z0-9_-])inset\s*:", clean):
        errors.append(f"{rel}: bare inset: shorthand detected (fails on legacy webOS / Tizen TVs)")
    if re.search(r"font-weight\s*:\s*(550|650|750)\b", clean):
        errors.append(f"{rel}: non-standard font-weight (550/650/750) detected")

    # 2. Check :focus-visible is never comma-grouped with another selector
    #    (legacy Chromium <86 TV engines drop the ENTIRE comma-separated rule!)
    for match in re.finditer(r"([^{};]+)\{", clean):
        sel_block = match.group(1).strip()
        if sel_block.startswith("@"):
            continue
        if ":focus-visible" in sel_block and "," in sel_block:
            parts = [p.strip() for p in sel_block.split(",")]
            if any(":focus-visible" not in p for p in parts):
                snippet = re.sub(r"\s+", " ", sel_block)[:90]
                errors.append(f"{rel}: :focus-visible comma-grouped with non-:focus-visible selector: {snippet}")

    # 3. Check universal * selector isn't used in main theme
    if is_main:
        for match in re.finditer(r"([^{};]+)\{", clean):
            sel = match.group(1).strip()
            if sel.startswith("@"):
                continue
            if re.search(r"(^|[\s,>+~])\*($|[\s,>+~:{])", sel):
                snippet = re.sub(r"\s+", " ", sel)[:90]
                errors.append(f"{rel}: universal '*' selector detected (hurts large library / TV perf): {snippet}")

    stats = {
        "bytes": len(css.encode("utf-8")),
        "lines": len(css.splitlines()),
        "important": len(re.findall(r"!important", clean)),
    }

    if not is_main:
        # Check preset WCAG contrast when accent & badge/CTA gradient tokens are overridden
        preset_tokens = dict(re.findall(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;]+);", clean))
        acc_main = preset_tokens.get("--accent-main", "").strip()
        if re.fullmatch(r"#[0-9a-fA-F]{6}", acc_main):
            ratio = contrast_ratio("#0b0914", acc_main)
            if ratio < 4.5:
                errors.append(f"{rel}: WCAG fail for dark text on --accent-main ({acc_main}): {ratio:.2f}:1 < 4.5:1")
        acc_strong = preset_tokens.get("--accent-strong", "").strip()
        if re.fullmatch(r"#[0-9a-fA-F]{6}", acc_strong):
            ratio = contrast_ratio("#ffffff", acc_strong)
            if ratio < 4.5:
                errors.append(f"{rel}: WCAG fail for white text on --accent-strong ({acc_strong}): {ratio:.2f}:1 < 4.5:1")
        for grad_tok in ("--badge-count-gradient", "--pride-cta", "--pride-cta-hover"):
            grad_val = preset_tokens.get(grad_tok, "")
            for hx in re.findall(r"#[0-9a-fA-F]{6}", grad_val):
                ratio = contrast_ratio("#ffffff", hx)
                if ratio < 4.5:
                    errors.append(
                        f"{rel}: WCAG fail for white text on {grad_tok} stop {hx}: {ratio:.2f}:1 < 4.5:1"
                    )
        return stats

    # 4. Main theme: zero unused custom properties in :root
    root_match = re.search(r":root\s*,\s*:root\[data-theme\]\s*\{([^}]+)\}", clean)
    if not root_match:
        errors.append(f"{rel}: missing primary :root, :root[data-theme] token block")
        return stats

    root_body = root_match.group(1)
    token_values = dict(re.findall(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;]+);", root_body))
    custom_tokens = [k for k in token_values if not k.startswith("--jf-")]
    unused = [
        k
        for k in custom_tokens
        if k not in METADATA_TOKENS and not re.search(r"var\(\s*" + re.escape(k) + r"[\s,\)]", clean)
    ]
    if unused:
        errors.append(f"{rel}: unused custom properties in :root: {', '.join(unused)}")

    # 4b. Verify header Version matches --obsidian-pride-version
    header_version = extract_theme_version(css)
    token_version = token_values.get("--obsidian-pride-version", "").strip().strip('"').strip("'")
    if not header_version:
        errors.append(f"{rel}: missing 'Version: X.Y.Z' line in header comment")
    elif token_version != header_version:
        errors.append(
            f"{rel}: --obsidian-pride-version ({token_version!r}) does not match header Version ({header_version!r})"
        )

    # 5. Verify key Jellyfin native tokens are linked via var()
    expected_links = {
        "--jf-palette-primary-main": "--accent-main",
        "--jf-palette-secondary-main": "--accent-rose",
        "--jf-palette-background-default": "--bg-void",
        "--jf-palette-background-paper": "--bg-elevated",
    }
    for jf_tok, src_tok in expected_links.items():
        val = token_values.get(jf_tok, "")
        if f"var({src_tok})" not in val:
            errors.append(f"{rel}: {jf_tok} should reference var({src_tok}), found '{val}'")

    # 6. WCAG AA contrast validation on core color pairs
    def resolve_hex(token_or_hex: str) -> str | None:
        v = token_or_hex.strip()
        seen: set[str] = set()
        while (v.startswith("--") or v.startswith("var(")) and v not in seen:
            seen.add(v)
            if v.startswith("--"):
                if v not in token_values:
                    return None
                v = token_values[v].strip()
            else:
                m = re.match(r"var\(\s*(--[a-zA-Z0-9_-]+)", v)
                if not m or m.group(1) not in token_values:
                    return None
                v = token_values[m.group(1)].strip()
        return v if re.fullmatch(r"#[0-9a-fA-F]{6}", v) else None

    wcag_pairs = [
        ("--text-primary", "--bg-void", 7.0, "text-primary on bg-void (AAA)"),
        ("--text-primary", "--bg-elevated", 7.0, "text-primary on bg-elevated (AAA)"),
        ("--text-secondary", "--bg-void", 7.0, "text-secondary on bg-void (AAA)"),
        ("--text-secondary", "--bg-elevated", 7.0, "text-secondary on bg-elevated (AAA)"),
        ("--text-muted", "--bg-void", 4.5, "text-muted on bg-void (AA)"),
        ("--text-muted", "--bg-elevated", 4.5, "text-muted on bg-elevated (AA)"),
        ("--jf-palette-primary-contrastText", "--jf-palette-primary-main", 4.5, "MUI primary contrastText (AA)"),
        ("--jf-palette-secondary-contrastText", "--jf-palette-secondary-main", 4.5, "MUI secondary contrastText (AA)"),
        ("--jf-palette-error-contrastText", "--jf-palette-error-main", 4.5, "MUI error contrastText (AA)"),
        ("#ffffff", "--accent-strong", 4.5, "white on accent-strong (AA)"),
    ]
    for fg_key, bg_key, min_ratio, desc in wcag_pairs:
        fg = resolve_hex(fg_key)
        bg = resolve_hex(bg_key)
        if not fg or not bg:
            errors.append(f"{rel}: could not resolve hex colors for WCAG check '{desc}'")
            continue
        ratio = contrast_ratio(fg, bg)
        if ratio < min_ratio:
            errors.append(f"{rel}: WCAG fail for {desc}: {ratio:.2f}:1 < {min_ratio:.1f}:1 ({fg} on {bg})")

    # 7. Check white-text gradient stops (--badge-count-gradient, --pride-cta, --pride-cta-hover) meet WCAG AA
    for grad_tok in ("--badge-count-gradient", "--pride-cta", "--pride-cta-hover"):
        grad_val = token_values.get(grad_tok, "")
        for hx in re.findall(r"#[0-9a-fA-F]{6}", grad_val):
            ratio = contrast_ratio("#ffffff", hx)
            if ratio < 4.5:
                errors.append(
                    f"{rel}: WCAG fail for white text on {grad_tok} stop {hx}: {ratio:.2f}:1 < 4.5:1"
                )

    # 8. Ensure no hardcoded purple chrome leaks outside :root (breaks OLED/Trans/Lesbian presets)
    after_root = clean[root_match.end() :]
    leaked_chrome = re.findall(
        r"(?:#(?:1b1734|1d1c3a|24193f|231a40|db2777)\b|rgba\(\s*(?:46,\s*25|42,\s*22|38,\s*24|214,\s*184|226,\s*188|206,\s*174|196,\s*168|182,\s*48|186,\s*48|206,\s*58))",
        after_root,
        re.IGNORECASE,
    )
    if leaked_chrome:
        errors.append(f"{rel}: hardcoded purple chrome colors leaked outside :root: {', '.join(sorted(set(leaked_chrome)))}")

    # 9. Guard against display: !important on #itemDetailPage containers without :not(.hide)
    for match in re.finditer(r"([^{};]+)\{([^}]+)\}", clean):
        sel_block = match.group(1).strip()
        body_block = match.group(2)
        if "#itemDetailPage" not in sel_block:
            continue
        if re.search(r"display\s*:\s*(?!none\b)[^\s;][^;]*!important", body_block):
            for part in sel_block.split(","):
                p = part.strip()
                if re.search(r"\.(trackSelections|selectContainer|detailLogo|itemExternalLinks|itemGenres|itemTags|overview-controls)\b", p):
                    if ":not(.hide)" not in p and " a" not in p:
                        errors.append(f"{rel}: display:!important without :not(.hide) would override Jellyfin .hide: {p}")

    stats["custom_tokens"] = len(custom_tokens)
    stats["jf_tokens"] = len(token_values) - len(custom_tokens)
    return stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit and minify Jellyfin Obsidian Pride CSS.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify theme.min.css matches freshly minified theme.css without overwriting.",
    )
    args = parser.parse_args()

    errors: list[str] = []
    theme_raw = THEME_CSS.read_text(encoding="utf-8")
    version = extract_theme_version(theme_raw) or "0.0.0"
    main_stats = audit_file(THEME_CSS, is_main=True, errors=errors)

    extra_files = sorted(
        list((ROOT / "presets").glob("*.css")) + list((ROOT / "addons").glob("*.css"))
    )
    for f in extra_files:
        audit_file(f, is_main=False, errors=errors)
        first_lines = "\n".join(f.read_text(encoding="utf-8").splitlines()[:5])
        if f"v{version}" not in first_lines:
            errors.append(f"{f.relative_to(ROOT).as_posix()}: header missing matching version v{version}")

    if CHANGELOG_MD.exists():
        ch_match = re.search(r"^##\s*\[([0-9]+\.[0-9]+\.[0-9]+)\]", CHANGELOG_MD.read_text(encoding="utf-8"), re.MULTILINE)
        if not ch_match or ch_match.group(1) != version:
            found = ch_match.group(1) if ch_match else "none"
            errors.append(f"CHANGELOG.md: latest version [{found}] does not match theme.css Version {version}")

    minified = minify_css(theme_raw, version)
    check_brace_balance(minified, "theme.min.css (generated)", errors)
    if ":not (" in minified:
        errors.append("theme.min.css: invalid ':not (' pseudo-class spacing detected")
    if "calc(100% / var(--library-columns,3))" not in minified:
        errors.append("theme.min.css: calc() spacing corrupted during minification")

    if args.check:
        if not THEME_MIN_CSS.exists():
            errors.append("theme.min.css is missing (run python scripts/build_and_audit.py)")
        elif THEME_MIN_CSS.read_text(encoding="utf-8") != minified:
            errors.append("theme.min.css is out of date (run python scripts/build_and_audit.py)")
    else:
        THEME_MIN_CSS.write_text(minified, encoding="utf-8")

    min_bytes = len(minified.encode("utf-8"))
    reduction = (1 - min_bytes / main_stats["bytes"]) * 100

    print(f"=== Jellyfin Obsidian Pride v{version} Audit ===")
    print(f"theme.css     : {main_stats['bytes']:,} bytes ({main_stats['lines']} lines, {main_stats['important']} !important)")
    print(f"theme.min.css : {min_bytes:,} bytes (-{reduction:.1f}%)")
    print(f"Tokens        : {main_stats.get('custom_tokens', 0)} custom + {main_stats.get('jf_tokens', 0)} native --jf-* (0 unused)")
    print(f"Presets/Addons: {len(extra_files)} files checked")

    if errors:
        print("\nFAILED with errors:")
        for err in errors:
            print(f"  [ERROR] {err}")
        return 1

    print("\nPASSED: All WebView/TV compatibility, token, and WCAG checks succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
