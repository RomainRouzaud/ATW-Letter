#!/usr/bin/env python3
"""
ITGA Enterprise TechWatch — Multilingual Newsletter Publisher
Generates an interactive, responsive HTML page with a language selector
(FR, EN, DE, ES, PT, NL, PL, IT, TR, UK) and browser-language auto-detection.

Can be run standalone or imported into main.py (run_weekly).
"""
import os
import sys
import re
import glob
import json
import time
import yaml
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Add project root to path for imports
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from agents.llm_client import LLMClient

NEWSLETTER_DIR = PROJECT_ROOT / "data" / "newsletters"
SOURCES_CONFIG_PATH = PROJECT_ROOT / "config" / "sources.yaml"
ARTIFACT_DIR = Path("/Users/romainrouzaud/.gemini/antigravity/brain/60fa75f4-8d8d-4b7d-8070-173e42aa4a10")

LANGUAGES = [
    {"code": "fr", "name": "Français", "flag": "🇫🇷"},
    {"code": "en", "name": "English", "flag": "🇬🇧"},
    {"code": "de", "name": "Deutsch", "flag": "🇩🇪"},
    {"code": "es", "name": "Español", "flag": "🇪🇸"},
    {"code": "pt", "name": "Português", "flag": "🇵🇹"},
    {"code": "nl", "name": "Nederlands", "flag": "🇳🇱"},
    {"code": "pl", "name": "Polski", "flag": "🇵🇱"},
    {"code": "it", "name": "Italiano", "flag": "🇮🇹"},
    {"code": "tr", "name": "Türkçe", "flag": "🇹🇷"},
    {"code": "uk", "name": "Українська", "flag": "🇺🇦"},
]


# ─────────────────────────────────────────────
# Markdown to HTML Parser
# ─────────────────────────────────────────────
def inline_format(text: str) -> str:
    """Format inline markdown elements: bold, italic, code, links."""
    text = re.sub(r"\*\*\*(.*?)\*\*\*", r"<strong><em>\1</em></strong>", text)
    text = re.sub(r"\*\*(.*?)\*\*", r'<strong class="font-bold text-[var(--foreground,#0f172a)]">\1</strong>', text)
    text = re.sub(r"\*(.*?)\*", r'<em class="italic text-[var(--muted-foreground,#475569)]">\1</em>', text)
    text = re.sub(r"`(.*?)`", r'<code class="px-1.5 py-0.5 rounded text-xs font-mono bg-[var(--muted,#f1f5f9)] text-blue-600 dark:text-blue-400 font-semibold">\1</code>', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" target="_blank" rel="noopener noreferrer" class="text-blue-600 dark:text-blue-400 font-medium hover:underline inline-flex items-center gap-0.5">\1 <span class="text-xs opacity-70">↗</span></a>', text)
    return text


def parse_markdown(md_text: str) -> str:
    """Parses markdown text into clean, modern Tailwind-styled HTML."""
    lines = md_text.split("\n")
    html_lines = []
    in_ul = False
    in_table = False

    for line in lines:
        sline = line.strip()

        # Close list if non-list line
        is_list_item = sline.startswith("* ") or sline.startswith("- ")
        if in_ul and not is_list_item:
            html_lines.append("</ul>")
            in_ul = False

        # Table handling
        if sline.startswith("|") and sline.endswith("|"):
            # Table separator row (|---|---|)
            if re.match(r"^\|(\s*:?-+:?\s*\|)+$", sline):
                continue
            cells = [c.strip() for c in sline.split("|")[1:-1]]
            if not in_table:
                in_table = True
                html_lines.append('<div class="my-6 overflow-x-auto rounded-xl border border-[var(--border,#e2e8f0)] shadow-xs"><table class="w-full text-left border-collapse text-sm">')
                html_lines.append('<thead class="bg-[var(--muted,#f1f5f9)] border-b border-[var(--border,#e2e8f0)]"><tr>')
                for c in cells:
                    html_lines.append(f'<th class="px-4 py-3 font-semibold text-[var(--foreground,#0f172a)]">{inline_format(c)}</th>')
                html_lines.append('</tr></thead><tbody class="divide-y divide-[var(--border,#e2e8f0)]">')
            else:
                html_lines.append('<tr class="hover:bg-[var(--accent,#f8fafc)] transition-colors">')
                for c in cells:
                    html_lines.append(f'<td class="px-4 py-3 text-[var(--foreground,#334155)]">{inline_format(c)}</td>')
                html_lines.append('</tr>')
            continue
        elif in_table:
            html_lines.append('</tbody></table></div>')
            in_table = False

        # Horizontal Rule
        if re.match(r"^---+$", sline):
            html_lines.append('<hr class="my-8 border-t border-[var(--border,#e2e8f0)]">')
            continue

        # Blockquote
        if sline.startswith("> "):
            html_lines.append(f'<blockquote class="my-4 pl-4 border-l-4 border-blue-500 bg-blue-50/50 dark:bg-blue-950/20 py-2 rounded-r-lg text-sm text-[var(--foreground,#334155)] italic">{inline_format(sline[2:])}</blockquote>')
            continue

        # H1
        if sline.startswith("# "):
            html_lines.append(f'<div class="mb-6 pb-4 border-b border-[var(--border,#e2e8f0)]"><h1 class="text-2xl sm:text-3xl font-extrabold text-[var(--foreground,#0f172a)] tracking-tight">{inline_format(sline[2:])}</h1></div>')
            continue

        # H2
        if sline.startswith("## "):
            html_lines.append(f'<div class="mt-10 mb-4 pt-4 border-t border-[var(--border,#e2e8f0)] first:border-t-0"><h2 class="text-xl sm:text-2xl font-bold text-[var(--foreground,#0f172a)] flex items-center gap-2">{inline_format(sline[3:])}</h2></div>')
            continue

        # H3
        if sline.startswith("### "):
            html_lines.append(f'<h3 class="text-base sm:text-lg font-bold text-[var(--foreground,#0f172a)] mt-6 mb-2 pl-3 border-l-4 border-blue-600 dark:border-blue-500">{inline_format(sline[4:])}</h3>')
            continue

        # H4
        if sline.startswith("#### "):
            html_lines.append(f'<h4 class="text-sm sm:text-base font-semibold text-[var(--foreground,#0f172a)] mt-4 mb-1">{inline_format(sline[5:])}</h4>')
            continue

        # Images
        if sline.startswith("![") and "](" in sline and sline.endswith(")"):
            m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", sline)
            if m:
                alt, src = m.group(1), m.group(2)
                html_lines.append(f'''
                <div class="my-6 p-4 rounded-xl bg-[var(--card,#ffffff)] border border-[var(--border,#e2e8f0)] shadow-sm text-center">
                    <img src="{src}" alt="{alt}" loading="lazy" class="max-w-full h-auto mx-auto rounded-lg border border-[var(--border,#e2e8f0)] shadow-sm hover:scale-[1.01] transition-transform">
                    <p class="mt-3 text-xs text-[var(--muted-foreground,#64748b)] italic font-medium">{alt}</p>
                </div>
                ''')
            continue

        # Unordered list items
        if is_list_item:
            if not in_ul:
                html_lines.append('<ul class="space-y-2 my-4 pl-5 list-disc text-[var(--foreground,#334155)]">')
                in_ul = True
            html_lines.append(f'<li class="leading-relaxed text-sm sm:text-base">{inline_format(sline[2:])}</li>')
            continue

        # Numbered items (e.g. 1. Pilot...)
        m_num = re.match(r"^(\d+)\.\s+(.*)$", sline)
        if m_num:
            num, rest = m_num.group(1), m_num.group(2)
            html_lines.append(f'''
            <div class="mt-4 mb-2 flex items-start gap-3">
                <span class="inline-flex items-center justify-center w-6 h-6 rounded-full bg-blue-100 text-blue-700 dark:bg-blue-900/60 dark:text-blue-300 font-bold text-xs shrink-0 mt-0.5">{num}</span>
                <div class="text-sm sm:text-base text-[var(--foreground,#334155)] font-medium leading-relaxed">{inline_format(rest)}</div>
            </div>
            ''')
            continue

        # Empty lines
        if not sline:
            continue

        # Paragraph
        html_lines.append(f'<p class="my-3 leading-relaxed text-sm sm:text-base text-[var(--foreground,#334155)] opacity-95">{inline_format(sline)}</p>')

    if in_ul:
        html_lines.append("</ul>")
    if in_table:
        html_lines.append('</tbody></table></div>')

    return "\n".join(html_lines)


# ─────────────────────────────────────────────
# Translation Engine
# ─────────────────────────────────────────────
def clean_translated_text(text: str) -> str:
    """Cleans up raw LLM output, removing any introductory chatter or code fences."""
    if not text:
        return ""
    if isinstance(text, list):
        text = "".join(
            b.get("text", "") if isinstance(b, dict) else str(b)
            for b in text
            if not (isinstance(b, dict) and b.get("type") == "thinking")
        )
    cleaned = str(text).strip()
    if cleaned.startswith("```markdown"):
        cleaned = cleaned[11:]
    elif cleaned.startswith("```"):
        cleaned = cleaned[3:]
    if cleaned.endswith("```"):
        cleaned = cleaned[:-3]
    cleaned = cleaned.strip()

    # Strip conversational lead-in if model added one
    lines = cleaned.split("\n")
    if len(lines) > 2 and lines[0].lower().startswith(("here is", "here's", "voici", "below is")):
        # Skip until first header or rule
        start_idx = 1
        while start_idx < len(lines) and not (lines[start_idx].startswith("#") or lines[start_idx].startswith("---")):
            start_idx += 1
        cleaned = "\n".join(lines[start_idx:]).strip()

    return cleaned


def chunk_markdown_by_sections(
    md_text: str,
    max_chunk_lines: int = 100,
    max_chunk_chars: int = 4500,
) -> list[str]:
    """Splits markdown into logical chunks on major headers to avoid LLM token truncation."""
    sections = re.split(r"\n(?=## )", md_text)
    chunks = []
    current_chunk = []
    current_lines = 0
    current_chars = 0

    for sec in sections:
        sec_lines = sec.count("\n") + 1
        sec_chars = len(sec)
        if current_chunk and (
            current_lines + sec_lines > max_chunk_lines
            or current_chars + sec_chars > max_chunk_chars
        ):
            chunks.append("\n".join(current_chunk))
            current_chunk = [sec]
            current_lines = sec_lines
            current_chars = sec_chars
        else:
            current_chunk.append(sec)
            current_lines += sec_lines
            current_chars += sec_chars

    if current_chunk:
        chunks.append("\n".join(current_chunk))

    return chunks


def translate_newsletter_content(md_content: str, target_lang: dict, client: LLMClient) -> str:
    """Translates newsletter markdown chunk-by-chunk using LLMClient."""
    code = target_lang["code"]
    name = target_lang["name"]
    print(f"  [Multilingual] Traduction en {name} ({code})...")

    chunks = chunk_markdown_by_sections(md_content, max_chunk_lines=100, max_chunk_chars=4500)
    translated_chunks = []

    for idx, chunk in enumerate(chunks, 1):
        prompt = f"""Tu es un traducteur technique bilingue expert en Architecture d'Entreprise, Cloud, Banques, Systèmes Distribués et IA.
Traduis fidèlement le passage Markdown suivant en {name} ({code}).

Règles impératives :
1. Conserve STRICTEMENT toute la syntaxe Markdown (titres #, ##, ###, listes, tableaux, balises, sauts de ligne).
2. Conserve STRICTEMENT toutes les URLs d'images ![alt](URL) et les liens [texte](URL) sans altérer les adresses URLs.
3. Conserve les termes techniques IT et bancaires usuels en anglais (ex: Serverless, Zero Trust, GraphRAG, SRE, FinOps, Event-Driven, Covenants, Due Diligence, Next Best Action, Deep XVA).
4. Fournis une traduction fluide, percutante et de très haut niveau pour des dirigeants IT / Architectes d'Entreprise.
5. Ne donne AUCUN texte d'introduction ni de conclusion. Réponds STRICTEMENT et UNIQUEMENT avec le contenu Markdown traduit.

Texte à traduire :
{chunk}
"""
        translated = client.generate(prompt, reasoning_effort="low")
        if translated:
            cleaned = clean_translated_text(translated)
            translated_chunks.append(cleaned)
        else:
            print(f"    ⚠️ Avertissement : échec traduction chunk {idx}/{len(chunks)}, conservation de la version d'origine.")
            translated_chunks.append(chunk)
        time.sleep(0.2)

    return "\n\n".join(translated_chunks)


def ensure_language_versions(base_file: Path, client: LLMClient | None = None, translate: bool = True) -> dict[str, str]:
    """
    Ensures markdown files exist for each of the 10 languages for the given newsletter.
    If a language file is missing and translate=True, it is generated via LLM.
    Returns: dict mapping lang_code -> markdown content string.
    """
    with open(base_file, "r", encoding="utf-8") as f:
        french_content = f.read()

    # Extract date from filename (e.g. newsletter_2026-11-08.md -> 2026-11-08)
    m = re.search(r"newsletter_(\d{4}-\d{2}-\d{2})", base_file.name)
    date_str = m.group(1) if m else "latest"

    # Always ensure _fr.md exists
    fr_file = NEWSLETTER_DIR / f"newsletter_{date_str}_fr.md"
    if not fr_file.exists():
        with open(fr_file, "w", encoding="utf-8") as f:
            f.write(french_content)

    results = {"fr": french_content}

    # Process other languages
    for lang in LANGUAGES:
        code = lang["code"]
        if code == "fr":
            continue

        target_file = NEWSLETTER_DIR / f"newsletter_{date_str}_{code}.md"
        if target_file.exists():
            with open(target_file, "r", encoding="utf-8") as f:
                results[code] = f.read()
        elif translate:
            if client is None:
                client = LLMClient()
            translated = translate_newsletter_content(french_content, lang, client)
            with open(target_file, "w", encoding="utf-8") as f:
                f.write(translated)
            results[code] = translated
            print(f"  ✓ Sauvegardé : {target_file.name}")
        else:
            # Fallback when translation is disabled: check previous translated versions or use base content
            prev_candidates = sorted(NEWSLETTER_DIR.glob(f"newsletter_*_{code}.md"), reverse=True)
            if prev_candidates:
                with open(prev_candidates[0], "r", encoding="utf-8") as f:
                    results[code] = f.read()
            else:
                results[code] = french_content

    return results


# ─────────────────────────────────────────────
# Editions & HTML Builder
# ─────────────────────────────────────────────
def format_french_date(date_str: str) -> str:
    """Format YYYY-MM-DD into '12 Décembre 2026'."""
    if re.match(r"^\d{4}-\d{2}-\d{2}$", date_str):
        parts = date_str.split("-")
        months = [
            "Janvier", "Février", "Mars", "Avril", "Mai", "Juin",
            "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre",
        ]
        m_idx = int(parts[1]) - 1
        if 0 <= m_idx < 12:
            return f"{parts[2]} {months[m_idx]} {parts[0]}"
    return date_str


def extract_edition_title(md_text: str) -> str:
    """Extract a clean short title from the first Markdown H1 heading."""
    for line in md_text.splitlines():
        s = line.strip()
        if s.startswith("# "):
            title = s[2:].strip()
            title = re.sub(r"\*\*|\*|`|_", "", title).strip()
            return title[:80] + ("…" if len(title) > 80 else "")
    return "Veille Technologique"


def collect_sources_catalog() -> list[dict]:
    """Load enabled RSS/Atom sources grouped by category from config/sources.yaml."""
    if not SOURCES_CONFIG_PATH.exists():
        return []
    try:
        with open(SOURCES_CONFIG_PATH, "r", encoding="utf-8") as f:
            cfg = yaml.safe_load(f) or {}
    except Exception:
        return []

    groups = []
    for grp in cfg.get("source_groups", []):
        cat = grp.get("category", "General")
        enabled_sources = []
        for s in grp.get("sources", []):
            if not s.get("enabled", True):
                continue
            enabled_sources.append({
                "id": s.get("id", ""),
                "name": s.get("name", ""),
                "url": s.get("url", ""),
                "website": s.get("website") or s.get("url", ""),
                "description": s.get("description", ""),
                "tags": s.get("tags", []),
            })
        if enabled_sources:
            groups.append({"category": cat, "sources": enabled_sources})
    return groups


def get_author_contact() -> dict[str, str]:
    """Return non-secret author contact info for RSS feed proposals."""
    email = os.environ.get("EMAIL_SENDER", "").strip()
    if not email:
        email_cfg_path = PROJECT_ROOT / "config" / "email_config.yaml"
        if email_cfg_path.exists():
            try:
                with open(email_cfg_path, "r", encoding="utf-8") as f:
                    ecfg = yaml.safe_load(f) or {}
                email = str(ecfg.get("sender", "")).strip()
            except Exception:
                pass
    return {
        "email": email,
        "github_issues_url": "https://github.com/RomainRouzaud/ATW-Letter/issues/new",
    }


def collect_all_editions(current_date_str: str, current_lang_contents: dict[str, str]) -> list[dict]:
    """
    Collects the current edition and all past weekly editions found in NEWSLETTER_DIR.
    Returns a list of edition dicts sorted newest-first.
    """
    editions_map: dict[str, dict[str, str]] = {}

    if current_date_str:
        editions_map[current_date_str] = dict(current_lang_contents)

    base_files = sorted(
        NEWSLETTER_DIR.glob("newsletter_[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md"),
        key=lambda p: p.name,
        reverse=True,
    )

    for base_path in base_files:
        m = re.match(r"^newsletter_(\d{4}-\d{2}-\d{2})\.md$", base_path.name)
        if not m:
            continue
        d = m.group(1)
        if d in editions_map:
            continue

        lang_map: dict[str, str] = {}
        for lang in LANGUAGES:
            code = lang["code"]
            lang_file = NEWSLETTER_DIR / f"newsletter_{d}_{code}.md"
            if lang_file.exists():
                try:
                    content = lang_file.read_text(encoding="utf-8")
                    if content.strip():
                        lang_map[code] = content
                except Exception:
                    pass

        if "fr" not in lang_map:
            try:
                base_content = base_path.read_text(encoding="utf-8")
                if base_content.strip():
                    lang_map["fr"] = base_content
            except Exception:
                pass

        if lang_map:
            editions_map[d] = lang_map

    editions = []
    for d in sorted(editions_map.keys(), reverse=True):
        lang_md = editions_map[d]
        html_by_lang = {}
        for lang in LANGUAGES:
            code = lang["code"]
            if code in lang_md:
                html_by_lang[code] = parse_markdown(lang_md[code])

        default_md = lang_md.get("fr") or next(iter(lang_md.values()), "")
        editions.append({
            "date": d,
            "display_date": format_french_date(d),
            "title": extract_edition_title(default_md),
            "available_langs": [l["code"] for l in LANGUAGES if l["code"] in html_by_lang],
            "html_by_lang": html_by_lang,
        })

    return editions


def build_html_document(
    lang_contents: dict[str, str],
    date_str: str = "",
    editions: list[dict] | None = None,
) -> str:
    """Builds the comprehensive, interactive HTML document from language contents and editions."""
    select_options_html = []
    pill_buttons_html = []
    edition_options_html = []

    display_date = format_french_date(date_str)

    if editions is None:
        editions = collect_all_editions(date_str, lang_contents)
    if not editions:
        html_by_lang = {
            lang["code"]: parse_markdown(lang_contents.get(lang["code"], f"# Document non trouvé pour {lang['name']}"))
            for lang in LANGUAGES
        }
        editions = [{
            "date": date_str or "latest",
            "display_date": display_date or "Dernière édition",
            "title": extract_edition_title(lang_contents.get("fr", "")),
            "available_langs": list(html_by_lang.keys()),
            "html_by_lang": html_by_lang,
        }]

    default_edition = editions[0]["date"]
    for ed in editions:
        if ed["date"] == date_str:
            default_edition = ed["date"]
            break

    for idx, ed in enumerate(editions):
        ed_date = ed["date"]
        ed_display = ed["display_date"]
        n_langs = len(ed["available_langs"])
        suffix = " (Actuelle)" if ed_date == default_edition else f" ({n_langs} lang.)"
        selected_attr = ' selected' if ed_date == default_edition else ''
        edition_options_html.append(
            f'<option value="{ed_date}"{selected_attr}>{ed_display}{suffix}</option>'
        )

    for i, lang in enumerate(LANGUAGES):
        code = lang["code"]
        name = lang["name"]
        flag = lang["flag"]

        is_first = (i == 0)
        pill_active_class = (
            "bg-blue-600 text-white font-semibold shadow-xs"
            if is_first
            else "text-[var(--muted-foreground,#64748b)] hover:bg-[var(--accent,#f1f5f9)] hover:text-[var(--foreground,#0f172a)]"
        )

        # Select option
        select_options_html.append(f'<option value="{code}">{flag} {name}</option>')

        # Quick Pill button
        pill_buttons_html.append(f'''
        <button onclick="switchTab('{code}')" id="pill-{code}" data-lang="{code}" class="tab-btn px-2.5 py-1 rounded-lg text-xs transition-all duration-150 flex items-center gap-1.5 cursor-pointer {pill_active_class}">
            <span>{flag}</span>
            <span class="font-medium">{code.upper()}</span>
        </button>
        ''')

    # Initial SSR HTML for current edition in French
    default_ed_obj = next((e for e in editions if e["date"] == default_edition), editions[0])
    initial_html = default_ed_obj["html_by_lang"].get("fr") or next(iter(default_ed_obj["html_by_lang"].values()), "")

    supported_langs_json = json.dumps([l["code"] for l in LANGUAGES])
    lang_metadata_json = json.dumps(
        {l["code"]: {"name": l["name"], "flag": l["flag"]} for l in LANGUAGES},
        ensure_ascii=False,
    )
    editions_payload = {
        ed["date"]: {
            "date": ed["date"],
            "display_date": ed["display_date"],
            "title": ed["title"],
            "available_langs": ed["available_langs"],
            "html": ed["html_by_lang"],
        }
        for ed in editions
    }
    editions_json = json.dumps(editions_payload, ensure_ascii=False).replace("</", "<\\/")
    footer_langs_label = f"{len(LANGUAGES)} versions : " + " • ".join(l["code"].upper() for l in LANGUAGES)

    sources_groups = collect_sources_catalog()
    total_sources_count = sum(len(g["sources"]) for g in sources_groups)
    sources_json = json.dumps(sources_groups, ensure_ascii=False).replace("</", "<\\/")
    author_contact_json = json.dumps(get_author_contact(), ensure_ascii=False).replace("</", "<\\/")

    return f'''<!DOCTYPE html>
<html lang="fr" class="h-full">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enterprise TechWatch — Multilingual Edition ({display_date})</title>
    <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
    <style>
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(4px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        .animate-fadeIn {{
            animation: fadeIn 0.2s ease-out forwards;
        }}
    </style>
</head>
<body class="bg-[var(--background,#f8fafc)] text-[var(--foreground,#0f172a)] antialiased min-h-full flex flex-col font-sans">

    <!-- Top Sticky Header -->
    <header class="sticky top-0 z-50 bg-[var(--card,#ffffff)]/95 backdrop-blur-md border-b border-[var(--border,#e2e8f0)] shadow-xs print:hidden">
        <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-wrap items-center justify-between min-h-16 py-2.5 gap-3">
                
                <!-- Brand / Metadata -->
                <div class="flex items-center gap-3 shrink-0">
                    <span class="text-2xl">🏛️</span>
                    <div>
                        <div class="flex items-center gap-2">
                            <h1 class="font-bold text-sm sm:text-base text-[var(--foreground,#0f172a)] leading-tight">Enterprise TechWatch</h1>
                            <span class="px-2 py-0.5 rounded-full text-[11px] font-semibold bg-blue-100 text-blue-700 dark:bg-blue-900/60 dark:text-blue-300">Edition Hebdo</span>
                        </div>
                        <p class="text-xs text-[var(--muted-foreground,#64748b)] hidden sm:block">Architecture d'Entreprise SI • <span id="header-edition-date">{display_date}</span></p>
                    </div>
                </div>

                <!-- Central Control: Edition Dropdown + Language Dropdown + Auto-detect Badge -->
                <div class="flex flex-wrap items-center gap-2.5">
                    <!-- Past Editions Dropdown -->
                    <div class="relative inline-flex items-center bg-[var(--muted,#f1f5f9)] p-1 rounded-xl border border-[var(--border,#e2e8f0)]">
                        <span class="absolute left-3.5 text-sm pointer-events-none">📅</span>
                        <select id="edition-select" onchange="switchEdition(this.value)" aria-label="Choisir une édition hebdomadaire"
                            class="appearance-none pl-9 pr-8 py-1.5 text-xs sm:text-sm font-semibold rounded-lg bg-[var(--card,#ffffff)] border border-[var(--border,#cbd5e1)] text-[var(--foreground,#0f172a)] shadow-xs hover:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all cursor-pointer">
                            {''.join(edition_options_html)}
                        </select>
                        <svg class="w-3.5 h-3.5 right-3 absolute pointer-events-none text-[var(--muted-foreground,#64748b)]" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
                        </svg>
                    </div>

                    <!-- Language Dropdown Selector -->
                    <div class="flex items-center gap-2 bg-[var(--muted,#f1f5f9)] p-1 rounded-xl border border-[var(--border,#e2e8f0)]">
                        <div class="relative inline-flex items-center">
                            <span class="absolute left-3 text-sm pointer-events-none" id="selected-flag">🇫🇷</span>
                            <select id="lang-select" onchange="switchTab(this.value)" aria-label="Choisir la langue de la newsletter"
                                class="appearance-none pl-8 pr-8 py-1.5 text-xs sm:text-sm font-semibold rounded-lg bg-[var(--card,#ffffff)] border border-[var(--border,#cbd5e1)] text-[var(--foreground,#0f172a)] shadow-xs hover:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all cursor-pointer">
                                {''.join(select_options_html)}
                            </select>
                            <svg class="w-3.5 h-3.5 absolute right-2.5 pointer-events-none text-[var(--muted-foreground,#64748b)]" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
                            </svg>
                        </div>
                    </div>

                    <!-- Auto-detection badge -->
                    <div id="browser-detected-badge" class="hidden sm:inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg text-[11px] font-medium bg-emerald-50 text-emerald-700 dark:bg-emerald-950/60 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-800" title="Langue présélectionnée automatiquement d'après votre navigateur">
                        <span class="inline-block w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse"></span>
                        <span id="detected-lang-label">Auto-détecté</span>
                    </div>
                </div>

                <!-- Actions: Sources & Print / PDF -->
                <div class="flex items-center gap-2">
                    <button onclick="openSourcesModal()" id="sources-btn" class="px-3 py-1.5 rounded-lg text-xs font-semibold border border-blue-200 dark:border-blue-800 bg-blue-50/80 dark:bg-blue-950/50 text-blue-700 dark:text-blue-300 hover:bg-blue-100 dark:hover:bg-blue-900/60 transition-colors flex items-center gap-1.5 shadow-2xs cursor-pointer">
                        <span>📡</span>
                        <span>Sources ({total_sources_count})</span>
                    </button>
                    <button onclick="window.print()" class="px-3 py-1.5 rounded-lg text-xs font-medium border border-[var(--border,#e2e8f0)] bg-[var(--card,#ffffff)] text-[var(--foreground,#0f172a)] hover:bg-[var(--accent,#f1f5f9)] transition-colors hidden sm:flex items-center gap-1.5 shadow-2xs cursor-pointer">
                        <span>🖨️</span>
                        <span>Imprimer</span>
                    </button>
                </div>
            </div>

            <!-- Quick Language Pills Sub-bar -->
            <div class="hidden md:flex items-center justify-between gap-2 py-2 border-t border-[var(--border,#e2e8f0)]/70">
                <div class="flex flex-wrap items-center gap-1">
                    {''.join(pill_buttons_html)}
                </div>
                <span id="edition-lang-count" class="text-[11px] text-[var(--muted-foreground,#64748b)] font-medium"></span>
            </div>
        </div>
    </header>

    <!-- Main Content Container -->
    <main class="grow max-w-5xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-12">
        <div id="fallback-lang-notice" class="hidden mb-4 px-4 py-3 rounded-xl border border-amber-200 bg-amber-50 text-amber-800 dark:bg-amber-950/40 dark:border-amber-800 dark:text-amber-200 text-xs sm:text-sm flex items-center gap-2">
            <span>ℹ️</span>
            <span id="fallback-lang-text"></span>
        </div>
        <div class="bg-[var(--card,#ffffff)] border border-[var(--border,#e2e8f0)] rounded-2xl p-6 sm:p-10 shadow-sm">
            <div id="newsletter-viewer" class="newsletter-body max-w-4xl mx-auto animate-fadeIn">
                {initial_html}
            </div>
        </div>

        <!-- Inline RSS Proposal Card -->
        <section class="mt-8 bg-[var(--card,#ffffff)] border border-[var(--border,#e2e8f0)] rounded-2xl p-6 shadow-sm print:hidden" aria-labelledby="propose-rss-heading">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-4">
                <div>
                    <h2 id="propose-rss-heading" class="text-base sm:text-lg font-bold text-[var(--foreground,#0f172a)] flex items-center gap-2">
                        <span>➕</span>
                        <span>Proposer un nouveau flux RSS à l'auteur</span>
                    </h2>
                    <p class="text-xs sm:text-sm text-[var(--muted-foreground,#64748b)]">Suggérez un blog technique, une publication d'ingénierie ou un flux Atom/RSS pour enrichir les prochaines éditions.</p>
                </div>
                <button onclick="openSourcesModal()" class="self-start sm:self-center shrink-0 px-3 py-1.5 rounded-lg text-xs font-medium border border-[var(--border,#e2e8f0)] hover:bg-[var(--accent,#f1f5f9)] text-[var(--foreground,#0f172a)] cursor-pointer">
                    Voir les {total_sources_count} sources actuelles →
                </button>
            </div>
            <form onsubmit="handleRssProposalSubmit(event, 'inline')" class="grid grid-cols-1 md:grid-cols-12 gap-3">
                <input id="inline-rss-url" type="url" required placeholder="https://exemple.com/feed.xml"
                    class="md:col-span-5 px-3 py-2 text-xs sm:text-sm rounded-lg bg-[var(--background,#f8fafc)] border border-[var(--border,#cbd5e1)] text-[var(--foreground,#0f172a)] focus:outline-none focus:ring-2 focus:ring-blue-500" />
                <input id="inline-rss-name" type="text" placeholder="Nom de la source (optionnel)"
                    class="md:col-span-3 px-3 py-2 text-xs sm:text-sm rounded-lg bg-[var(--background,#f8fafc)] border border-[var(--border,#cbd5e1)] text-[var(--foreground,#0f172a)] focus:outline-none focus:ring-2 focus:ring-blue-500" />
                <input id="inline-rss-note" type="text" placeholder="Catégorie / remarque (optionnel)"
                    class="md:col-span-2 px-3 py-2 text-xs sm:text-sm rounded-lg bg-[var(--background,#f8fafc)] border border-[var(--border,#cbd5e1)] text-[var(--foreground,#0f172a)] focus:outline-none focus:ring-2 focus:ring-blue-500" />
                <button type="submit" class="md:col-span-2 px-4 py-2 rounded-lg text-xs sm:text-sm font-semibold bg-blue-600 hover:bg-blue-700 text-white shadow-xs transition-colors cursor-pointer">
                    Proposer
                </button>
            </form>
            <div id="inline-rss-feedback" class="hidden mt-3"></div>
        </section>
    </main>

    <!-- Sources & Propose RSS Modal -->
    <div id="sources-modal" class="hidden fixed inset-0 z-50 overflow-y-auto bg-slate-900/60 backdrop-blur-xs p-4 sm:p-6 print:hidden" onclick="if (event.target === this) closeSourcesModal()">
        <div class="max-w-4xl mx-auto my-4 bg-[var(--card,#ffffff)] border border-[var(--border,#e2e8f0)] rounded-2xl shadow-xl overflow-hidden flex flex-col max-h-[90vh]">
            <!-- Modal Header -->
            <div class="px-6 py-4 border-b border-[var(--border,#e2e8f0)] flex items-center justify-between gap-4 bg-[var(--muted,#f8fafc)]">
                <div>
                    <h2 class="text-lg font-bold text-[var(--foreground,#0f172a)] flex items-center gap-2">
                        <span>📡</span>
                        <span>Catalogue des Sources de Veille ({total_sources_count})</span>
                    </h2>
                    <p class="text-xs text-[var(--muted-foreground,#64748b)]">Flux RSS/Atom configurés dans <code class="px-1 py-0.5 rounded bg-[var(--background,#ffffff)] border border-[var(--border,#e2e8f0)]">config/sources.yaml</code></p>
                </div>
                <button onclick="closeSourcesModal()" aria-label="Fermer" class="w-8 h-8 rounded-lg flex items-center justify-center text-[var(--muted-foreground,#64748b)] hover:bg-[var(--accent,#e2e8f0)] hover:text-[var(--foreground,#0f172a)] font-bold cursor-pointer">
                    ✕
                </button>
            </div>

            <!-- Modal Body -->
            <div class="p-6 overflow-y-auto space-y-6">
                <!-- Propose new RSS inside modal -->
                <div class="p-4 rounded-xl border border-blue-200 dark:border-blue-800 bg-blue-50/50 dark:bg-blue-950/20">
                    <h3 class="text-sm font-bold text-[var(--foreground,#0f172a)] mb-2 flex items-center gap-1.5">
                        <span>➕</span>
                        <span>Proposer un nouveau flux RSS à l'auteur</span>
                    </h3>
                    <form onsubmit="handleRssProposalSubmit(event, 'modal')" class="grid grid-cols-1 sm:grid-cols-12 gap-2.5">
                        <input id="modal-rss-url" type="url" required placeholder="https://exemple.com/rss.xml"
                            class="sm:col-span-5 px-3 py-2 text-xs rounded-lg bg-[var(--card,#ffffff)] border border-[var(--border,#cbd5e1)] text-[var(--foreground,#0f172a)] focus:outline-none focus:ring-2 focus:ring-blue-500" />
                        <input id="modal-rss-name" type="text" placeholder="Nom de la source"
                            class="sm:col-span-3 px-3 py-2 text-xs rounded-lg bg-[var(--card,#ffffff)] border border-[var(--border,#cbd5e1)] text-[var(--foreground,#0f172a)] focus:outline-none focus:ring-2 focus:ring-blue-500" />
                        <input id="modal-rss-note" type="text" placeholder="Catégorie / note"
                            class="sm:col-span-2 px-3 py-2 text-xs rounded-lg bg-[var(--card,#ffffff)] border border-[var(--border,#cbd5e1)] text-[var(--foreground,#0f172a)] focus:outline-none focus:ring-2 focus:ring-blue-500" />
                        <button type="submit" class="sm:col-span-2 px-3 py-2 rounded-lg text-xs font-semibold bg-blue-600 hover:bg-blue-700 text-white cursor-pointer">
                            Proposer
                        </button>
                    </form>
                    <div id="modal-rss-feedback" class="hidden mt-3"></div>
                </div>

                <!-- Search & Category Filter -->
                <div class="flex flex-col sm:flex-row gap-3">
                    <input id="sources-search" type="search" oninput="renderSourcesList()" placeholder="Filtrer par nom, URL, tag ou description..."
                        class="grow px-3 py-2 text-xs sm:text-sm rounded-lg bg-[var(--background,#f8fafc)] border border-[var(--border,#cbd5e1)] text-[var(--foreground,#0f172a)] focus:outline-none focus:ring-2 focus:ring-blue-500" />
                    <select id="sources-category-filter" onchange="renderSourcesList()"
                        class="px-3 py-2 text-xs sm:text-sm rounded-lg bg-[var(--background,#f8fafc)] border border-[var(--border,#cbd5e1)] text-[var(--foreground,#0f172a)] focus:outline-none focus:ring-2 focus:ring-blue-500 cursor-pointer">
                        <option value="">Toutes les catégories</option>
                    </select>
                </div>

                <!-- Sources List Container -->
                <div id="sources-list-container" class="space-y-5"></div>
            </div>
        </div>
    </div>

    <!-- Footer -->
    <footer class="mt-auto py-6 border-t border-[var(--border,#e2e8f0)] bg-[var(--card,#ffffff)]/50 text-center text-xs text-[var(--muted-foreground,#64748b)]">
        <div class="max-w-6xl mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-2">
            <p>Système multi-agents autonome de veille stratégique SI • Banques, Assurance, Énergie & Systèmes Critiques</p>
            <p class="font-medium">{footer_langs_label}</p>
        </div>
    </footer>

    <!-- Embedded Editions & Sources Payload -->
    <script id="editions-data" type="application/json">{editions_json}</script>
    <script id="sources-data" type="application/json">{sources_json}</script>

    <!-- Interactive Dropdown, Editions & Auto-detection Script -->
    <script>
        const SUPPORTED_LANGS = {supported_langs_json};
        const LANG_METADATA = {lang_metadata_json};
        const DEFAULT_EDITION = {json.dumps(default_edition)};
        const EDITIONS_DATA = JSON.parse(document.getElementById('editions-data').textContent);
        const SOURCES_DATA = JSON.parse(document.getElementById('sources-data').textContent);
        const AUTHOR_CONTACT = {author_contact_json};

        let currentLang = 'fr';
        let currentEdition = DEFAULT_EDITION;

        function detectBrowserLanguage() {{
            const browserLangs = navigator.languages || [navigator.language || navigator.userLanguage || ''];
            for (let i = 0; i < browserLangs.length; i++) {{
                const raw = browserLangs[i];
                if (!raw) continue;
                const code = raw.toLowerCase().split('-')[0];
                if (SUPPORTED_LANGS.includes(code)) {{
                    return code;
                }}
            }}
            return 'fr';
        }}

        function renderCurrentView(isAuto = false) {{
            const edition = EDITIONS_DATA[currentEdition] || EDITIONS_DATA[DEFAULT_EDITION];
            if (!edition) return;

            const viewer = document.getElementById('newsletter-viewer');
            const notice = document.getElementById('fallback-lang-notice');
            const noticeText = document.getElementById('fallback-lang-text');

            let html = edition.html[currentLang];
            let usedFallback = false;
            if (!html) {{
                html = edition.html['fr'] || Object.values(edition.html)[0] || '';
                usedFallback = (currentLang !== 'fr');
            }}

            if (viewer) {{
                viewer.classList.remove('animate-fadeIn');
                void viewer.offsetWidth;
                viewer.innerHTML = html;
                viewer.classList.add('animate-fadeIn');
            }}

            if (notice && noticeText) {{
                if (usedFallback && LANG_METADATA[currentLang]) {{
                    noticeText.textContent = "L'édition du " + edition.display_date + " n'a pas été traduite en " + LANG_METADATA[currentLang].name + " — affichage de la version française disponible.";
                    notice.classList.remove('hidden');
                }} else {{
                    notice.classList.add('hidden');
                }}
            }}

            // Sync edition UI
            const edSelect = document.getElementById('edition-select');
            if (edSelect && edSelect.value !== edition.date) {{
                edSelect.value = edition.date;
            }}
            const headerDate = document.getElementById('header-edition-date');
            if (headerDate) {{
                headerDate.textContent = edition.display_date;
            }}
            const langCountEl = document.getElementById('edition-lang-count');
            if (langCountEl) {{
                langCountEl.textContent = edition.available_langs.length + " langue(s) disponible(s) pour cette édition";
            }}
            document.title = "Enterprise TechWatch — " + edition.display_date + " (" + currentLang.toUpperCase() + ")";

            // Sync language dropdown & flag
            const selectEl = document.getElementById('lang-select');
            if (selectEl && selectEl.value !== currentLang) {{
                selectEl.value = currentLang;
            }}
            const flagEl = document.getElementById('selected-flag');
            if (flagEl && LANG_METADATA[currentLang]) {{
                flagEl.textContent = LANG_METADATA[currentLang].flag;
            }}

            // Sync quick pill buttons (highlight active, dim unavailable for selected past edition)
            document.querySelectorAll('.tab-btn').forEach(function(btn) {{
                const bCode = btn.getAttribute('data-lang');
                const isAvailable = edition.available_langs.includes(bCode);
                if (bCode === currentLang) {{
                    btn.className = 'tab-btn px-2.5 py-1 rounded-lg text-xs font-semibold bg-blue-600 text-white shadow-xs flex items-center gap-1.5 cursor-pointer';
                }} else if (isAvailable) {{
                    btn.className = 'tab-btn px-2.5 py-1 rounded-lg text-xs font-medium text-[var(--muted-foreground,#64748b)] hover:bg-[var(--accent,#f1f5f9)] hover:text-[var(--foreground,#0f172a)] transition-colors flex items-center gap-1.5 cursor-pointer';
                }} else {{
                    btn.className = 'tab-btn px-2.5 py-1 rounded-lg text-xs font-medium text-[var(--muted-foreground,#64748b)] opacity-45 hover:opacity-80 hover:bg-[var(--accent,#f1f5f9)] transition-colors flex items-center gap-1.5 cursor-pointer';
                }}
            }});

            document.documentElement.lang = usedFallback ? 'fr' : currentLang;

            if (!isAuto) {{
                try {{
                    localStorage.setItem('techwatch_lang', currentLang);
                    localStorage.setItem('techwatch_edition', edition.date);
                    window.location.hash = (edition.date === DEFAULT_EDITION)
                        ? currentLang
                        : (edition.date + '/' + currentLang);
                }} catch(e) {{}}
            }}
        }}

        function switchTab(langCode, isAuto = false) {{
            if (!SUPPORTED_LANGS.includes(langCode)) {{
                langCode = 'fr';
            }}
            currentLang = langCode;
            renderCurrentView(isAuto);
        }}

        function switchEdition(editionDate) {{
            if (!EDITIONS_DATA[editionDate]) {{
                editionDate = DEFAULT_EDITION;
            }}
            currentEdition = editionDate;
            renderCurrentView(false);
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        function escapeHtml(str) {{
            return String(str || '').replace(/[&<>"']/g, function(ch) {{
                return {{ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }}[ch];
            }});
        }}

        function openSourcesModal() {{
            const modal = document.getElementById('sources-modal');
            if (!modal) return;
            const catSelect = document.getElementById('sources-category-filter');
            if (catSelect && catSelect.options.length <= 1) {{
                SOURCES_DATA.forEach(function(g) {{
                    const opt = document.createElement('option');
                    opt.value = g.category;
                    opt.textContent = g.category + ' (' + g.sources.length + ')';
                    catSelect.appendChild(opt);
                }});
            }}
            renderSourcesList();
            modal.classList.remove('hidden');
            document.body.style.overflow = 'hidden';
        }}

        function closeSourcesModal() {{
            const modal = document.getElementById('sources-modal');
            if (!modal) return;
            modal.classList.add('hidden');
            document.body.style.overflow = '';
        }}

        function renderSourcesList() {{
            const container = document.getElementById('sources-list-container');
            if (!container) return;
            const query = (document.getElementById('sources-search')?.value || '').trim().toLowerCase();
            const catFilter = document.getElementById('sources-category-filter')?.value || '';

            const htmlParts = [];
            SOURCES_DATA.forEach(function(grp) {{
                if (catFilter && grp.category !== catFilter) return;
                const matches = grp.sources.filter(function(s) {{
                    if (!query) return true;
                    const hay = [s.name, s.url, s.description, (s.tags || []).join(' '), grp.category].join(' ').toLowerCase();
                    return hay.includes(query);
                }});
                if (!matches.length) return;

                htmlParts.push('<div class="space-y-2.5">');
                htmlParts.push('<h3 class="text-sm font-bold text-[var(--foreground,#0f172a)] border-b border-[var(--border,#e2e8f0)] pb-1.5 flex items-center justify-between"><span>' + escapeHtml(grp.category) + '</span><span class="text-xs font-medium text-[var(--muted-foreground,#64748b)]">' + matches.length + '</span></h3>');
                htmlParts.push('<div class="grid grid-cols-1 sm:grid-cols-2 gap-3">');
                matches.forEach(function(s) {{
                    const tagsHtml = (s.tags || []).slice(0, 4).map(function(t) {{
                        return '<span class="px-1.5 py-0.5 rounded bg-[var(--muted,#f1f5f9)] text-[10px] font-medium text-[var(--muted-foreground,#64748b)]">#' + escapeHtml(t) + '</span>';
                    }}).join('');
                    htmlParts.push(
                        '<div class="p-3 rounded-xl border border-[var(--border,#e2e8f0)] bg-[var(--background,#f8fafc)] hover:border-blue-400 transition-colors flex flex-col justify-between gap-2">' +
                            '<div>' +
                                '<div class="flex items-start justify-between gap-2">' +
                                    '<a href="' + escapeHtml(s.website || s.url) + '" target="_blank" rel="noopener noreferrer" class="text-xs sm:text-sm font-bold text-blue-600 dark:text-blue-400 hover:underline">' + escapeHtml(s.name) + ' ↗</a>' +
                                    '<a href="' + escapeHtml(s.url) + '" target="_blank" rel="noopener noreferrer" class="shrink-0 px-1.5 py-0.5 rounded bg-orange-100 text-orange-700 dark:bg-orange-950/60 dark:text-orange-300 text-[10px] font-semibold" title="Flux RSS / Atom">RSS</a>' +
                                '</div>' +
                                '<p class="mt-1 text-xs text-[var(--muted-foreground,#64748b)] leading-relaxed">' + escapeHtml(s.description) + '</p>' +
                            '</div>' +
                            '<div class="flex flex-wrap gap-1 pt-1">' + tagsHtml + '</div>' +
                        '</div>'
                    );
                }});
                htmlParts.push('</div></div>');
            }});

            container.innerHTML = htmlParts.length
                ? htmlParts.join('')
                : '<p class="text-sm text-[var(--muted-foreground,#64748b)] text-center py-8">Aucune source ne correspond à votre recherche.</p>';
        }}

        function buildYamlSnippet(url, name, note) {{
            const slug = (name || url.replace(new RegExp('^https?://'), '').split('/')[0] || 'nouvelle-source')
                .toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 32) || 'nouvelle-source';
            const cleanName = name || url;
            const cleanDesc = note || 'Flux RSS proposé par un lecteur.';
            return '      - id: "' + slug + '"\n' +
                   '        name: "' + cleanName.replace(/"/g, '\\"') + '"\n' +
                   '        url: "' + url.replace(/"/g, '\\"') + '"\n' +
                   '        description: "' + cleanDesc.replace(/"/g, '\\"') + '"\n' +
                   '        tags: ["community-suggested"]\n' +
                   '        enabled: true';
        }}

        function handleRssProposalSubmit(event, prefix) {{
            event.preventDefault();
            const urlEl = document.getElementById(prefix + '-rss-url');
            const nameEl = document.getElementById(prefix + '-rss-name');
            const noteEl = document.getElementById(prefix + '-rss-note');
            const fbEl = document.getElementById(prefix + '-rss-feedback');
            if (!urlEl || !fbEl) return;

            const url = urlEl.value.trim();
            const name = (nameEl?.value || '').trim();
            const note = (noteEl?.value || '').trim();
            if (!url) return;

            const yamlSnippet = buildYamlSnippet(url, name, note);
            try {{
                const prev = JSON.parse(localStorage.getItem('techwatch_rss_proposals') || '[]');
                prev.unshift({{ url, name, note, date: new Date().toISOString() }});
                localStorage.setItem('techwatch_rss_proposals', JSON.stringify(prev.slice(0, 20)));
            }} catch(e) {{}}

            const subject = encodeURIComponent('[TechWatch] Proposition de nouveau flux RSS : ' + (name || url));
            const bodyText = 'Bonjour,\n\nJe souhaite proposer ce nouveau flux RSS pour la veille TechWatch :\n' +
                '- URL : ' + url + '\n' +
                (name ? '- Nom : ' + name + '\n' : '') +
                (note ? '- Catégorie / Note : ' + note + '\n' : '') +
                '\nBloc prêt pour config/sources.yaml :\n\n' + yamlSnippet + '\n';
            const mailtoHref = 'mailto:' + encodeURIComponent(AUTHOR_CONTACT.email || '') + '?subject=' + subject + '&body=' + encodeURIComponent(bodyText);
            const issueHref = AUTHOR_CONTACT.github_issues_url + '?title=' + subject + '&body=' + encodeURIComponent(bodyText);

            fbEl.innerHTML =
                '<div class="p-3 rounded-xl border border-emerald-200 dark:border-emerald-800 bg-emerald-50/70 dark:bg-emerald-950/30 text-xs space-y-2">' +
                    '<div class="font-semibold text-emerald-800 dark:text-emerald-200">✓ Proposition enregistrée : <span class="underline break-all">' + escapeHtml(url) + '</span></div>' +
                    '<pre class="p-2 rounded bg-[var(--card,#ffffff)] border border-[var(--border,#e2e8f0)] text-[11px] overflow-x-auto text-[var(--foreground,#0f172a)]">' + escapeHtml(yamlSnippet) + '</pre>' +
                    '<div class="flex flex-wrap gap-2">' +
                        '<a href="' + mailtoHref + '" class="px-3 py-1.5 rounded-lg bg-blue-600 hover:bg-blue-700 text-white font-semibold inline-flex items-center gap-1">✉️ Envoyer par email à l\'auteur</a>' +
                        '<a href="' + issueHref + '" target="_blank" rel="noopener noreferrer" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-900 text-white font-semibold inline-flex items-center gap-1">🐙 Proposer via GitHub Issue ↗</a>' +
                        '<button type="button" onclick="copyRssYaml(this)" data-yaml="' + escapeHtml(yamlSnippet) + '" class="px-3 py-1.5 rounded-lg border border-[var(--border,#cbd5e1)] bg-[var(--card,#ffffff)] text-[var(--foreground,#0f172a)] font-medium cursor-pointer">📋 Copier YAML</button>' +
                    '</div>' +
                '</div>';
            fbEl.classList.remove('hidden');

            urlEl.value = '';
            if (nameEl) nameEl.value = '';
            if (noteEl) noteEl.value = '';
        }}

        function copyRssYaml(btn) {{
            const yaml = btn.getAttribute('data-yaml') || '';
            if (navigator.clipboard && navigator.clipboard.writeText) {{
                navigator.clipboard.writeText(yaml).then(function() {{
                    const orig = btn.textContent;
                    btn.textContent = '✓ Copié !';
                    setTimeout(function() {{ btn.textContent = orig; }}, 2000);
                }});
            }}
        }}

        document.addEventListener('keydown', function(e) {{
            if (e.key === 'Escape') closeSourcesModal();
        }});

        window.addEventListener('DOMContentLoaded', function() {{
            const rawHash = window.location.hash.replace('#', '').trim();
            let hashEdition = null;
            let hashLang = '';

            if (rawHash.includes('/')) {{
                const parts = rawHash.split('/');
                if (EDITIONS_DATA[parts[0]]) hashEdition = parts[0];
                if (parts[1]) hashLang = parts[1].toLowerCase();
            }} else {{
                hashLang = rawHash.toLowerCase();
            }}

            let storedLang = null;
            let storedEdition = null;
            try {{
                storedLang = localStorage.getItem('techwatch_lang');
                storedEdition = localStorage.getItem('techwatch_edition');
            }} catch(e) {{}}

            if (hashEdition && EDITIONS_DATA[hashEdition]) {{
                currentEdition = hashEdition;
            }} else if (storedEdition && EDITIONS_DATA[storedEdition]) {{
                currentEdition = storedEdition;
            }} else {{
                currentEdition = DEFAULT_EDITION;
            }}

            let selectedLang = 'fr';
            let wasAutoDetected = false;

            if (SUPPORTED_LANGS.includes(hashLang)) {{
                selectedLang = hashLang;
            }} else if (SUPPORTED_LANGS.includes(storedLang)) {{
                selectedLang = storedLang;
            }} else {{
                selectedLang = detectBrowserLanguage();
                wasAutoDetected = true;
            }}

            currentLang = selectedLang;
            renderCurrentView(wasAutoDetected);

            if (wasAutoDetected) {{
                const badge = document.getElementById('browser-detected-badge');
                const label = document.getElementById('detected-lang-label');
                if (badge && label && LANG_METADATA[selectedLang]) {{
                    label.textContent = 'Navigateur : ' + LANG_METADATA[selectedLang].flag + ' ' + LANG_METADATA[selectedLang].name;
                    badge.classList.remove('hidden');
                }}
            }}
        }});
    </script>
</body>
</html>
'''


# ─────────────────────────────────────────────
# Main Publication Pipeline Function
# ─────────────────────────────────────────────
def generate_multilingual_publication(base_filepath: str | Path | None = None, translate: bool = True) -> dict[str, str]:
    """
    Main entry point for publishing the multilingual newsletter.
    - Resolves base newsletter markdown file (defaults to latest in data/newsletters/)
    - Translates or loads versions for the 10 supported languages
    - Generates interactive HTML document
    - Saves to project data/newsletters/ and artifact directory
    Returns: dict of generated paths {'project_html': ..., 'artifact_html': ..., 'dated_html': ...}
    """
    if base_filepath:
        target_file = Path(base_filepath)
    else:
        # Find latest base newsletter (excluding language-specific files)
        candidates = sorted(
            [Path(p) for p in glob.glob(str(NEWSLETTER_DIR / "newsletter_[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md"))],
            key=lambda p: (p.name, p.stat().st_mtime),
            reverse=True
        )
        if not candidates:
            print("Aucune newsletter trouvée dans data/newsletters/.")
            return {}
        target_file = candidates[0]

    print(f"[Multilingual] Traitement de la newsletter : {target_file.name}")

    m = re.search(r"newsletter_(\d{4}-\d{2}-\d{2})", target_file.name)
    date_str = m.group(1) if m else time.strftime("%Y-%m-%d")

    # Step 1: Ensure language versions
    client = LLMClient() if translate else None
    lang_contents = ensure_language_versions(target_file, client=client, translate=translate)

    # Step 2: Build HTML
    html_content = build_html_document(lang_contents, date_str=date_str)

    # Step 3: Save outputs
    # 3a. Main project entrypoint
    proj_out = NEWSLETTER_DIR / "multilingual_newsletter.html"
    with open(proj_out, "w", encoding="utf-8") as f:
        f.write(html_content)

    # 3b. Dated archive HTML
    dated_out = NEWSLETTER_DIR / f"newsletter_{date_str}_multilingual.html"
    with open(dated_out, "w", encoding="utf-8") as f:
        f.write(html_content)

    # 3c. Artifact directory for Antigravity UI
    artifact_out = ARTIFACT_DIR / "multilingual_newsletter.html"
    try:
        ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
        with open(artifact_out, "w", encoding="utf-8") as f:
            f.write(html_content)
    except Exception as e:
        print(f"  (Note: sauvegarde artifact omise : {e})")

    print(f"  ✓ Page multilingue enregistrée : {proj_out} ({len(html_content):,} octets)")
    return {
        "project_html": str(proj_out),
        "dated_html": str(dated_out),
        "artifact_html": str(artifact_out),
    }


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Générateur de Page Multilingue ITGA TechWatch")
    parser.add_argument("--file", "-f", help="Chemin vers le fichier newsletter .md", default=None)
    parser.add_argument("--no-translate", action="store_true", help="Ne pas traduire les langues manquantes via LLM")
    args = parser.parse_args()

    generate_multilingual_publication(base_filepath=args.file, translate=not args.no_translate)
