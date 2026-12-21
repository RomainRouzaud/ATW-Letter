#!/usr/bin/env python3
"""
Harmonizes the formatting of all past weekly newsletters in data/newsletters/
(repairing truncated editions 2026-11-16 & 2026-11-29 with real raw sources)
and translates the entire weekly history into all 10 supported languages
using the configured Mistral API key (MISTRAL_API_KEY).
"""
import os
import re
import sys
import json
import glob
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv
load_dotenv()

from agents.llm_client import LLMClient
from scripts.build_multilingual_page import (
    LANGUAGES,
    NEWSLETTER_DIR,
    clean_translated_text,
    chunk_markdown_by_sections,
    generate_multilingual_publication,
)


def normalize_markdown_headings(md_text: str) -> str:
    """Deterministic cleanup for duplicated hashes / wrapped bold headings."""
    lines = md_text.splitlines()
    out = []
    prev_hr = False
    for idx, line in enumerate(lines):
        s = line.strip()
        # Fix line 0 if missing '# '
        if idx == 0 and s and not s.startswith("#"):
            s = "# " + re.sub(r"^\*\*(.*)\*\*$", r"\1", s)
        # Fix '## **## 1. ...**' or '### **### ...**'
        m_dup = re.match(r"^(#{1,4})\s+\*\*(#{1,4})\s+(.*?)\*\*$", s)
        if m_dup:
            s = f"{m_dup.group(2)} {m_dup.group(3).strip()}"
        else:
            m_dup2 = re.match(r"^(#{1,4})\s+(#{1,4})\s+(.*)$", s)
            if m_dup2:
                s = f"{m_dup2.group(2)} {m_dup2.group(3).strip()}"
            else:
                # Fix '## **Title**' -> '## Title'
                m_bold_h = re.match(r"^(#{1,4})\s+\*\*(.+?)\*\*$", s)
                if m_bold_h:
                    s = f"{m_bold_h.group(1)} {m_bold_h.group(2).strip()}"

        # Collapse consecutive horizontal rules
        if re.match(r"^---+$", s):
            if prev_hr:
                continue
            prev_hr = True
            out.append("---")
        else:
            if s:
                prev_hr = False
            out.append(s if s != line.strip() else line)

    return "\n".join(out).strip() + "\n"


def load_raw_context_for_date(date_str: str) -> str:
    """Load supplementary real article links and visual URLs for truncated editions."""
    raw_dir = PROJECT_ROOT / "data" / "raw"
    target_files = []
    for offset_date in [date_str, "2026-11-15" if date_str == "2026-11-16" else ""]:
        if offset_date:
            p = raw_dir / f"articles_{offset_date}.json"
            if p.exists():
                target_files.append(p)
    if not target_files:
        return ""

    articles = []
    for p in target_files:
        try:
            articles.extend(json.loads(p.read_text(encoding="utf-8")))
        except Exception:
            pass

    if not articles:
        return ""

    # Pick dev-agent, wardley, and IBM/GCP visual articles first
    prioritized = []
    for a in articles:
        if a.get("has_wardley") or a.get("is_dev_agent") or a.get("is_gcp") or a.get("is_ibm") or a.get("images"):
            prioritized.append(a)
    if len(prioritized) < 20:
        for a in articles:
            if a not in prioritized:
                prioritized.append(a)
            if len(prioritized) >= 25:
                break

    lines = []
    for a in prioritized[:25]:
        imgs = [
            (img.get("url") if isinstance(img, dict) else img)
            for img in a.get("images", [])[:2]
        ]
        imgs = [u for u in imgs if u and "stat" not in u.lower()]
        img_str = f" | Images: {', '.join(imgs)}" if imgs else ""
        lines.append(f"- {a.get('title')} ({a.get('source')}): {a.get('link')}{img_str}")
    return "\n".join(lines)


def harmonize_edition_markdown(date_str: str, raw_md: str, client: LLMClient) -> str:
    """Harmonize an edition's markdown to the unified Enterprise TechWatch structure."""
    extra_ctx = ""
    is_truncated = date_str in ("2026-11-16", "2026-11-29")
    if is_truncated:
        extra_ctx = load_raw_context_for_date(date_str)

    extra_block = ""
    if extra_ctx:
        extra_block = f"""
IMPORTANT — Cette édition avait été tronquée lors de sa génération initiale. Voici des articles et URLs d'images RÉELS collectés à cette date pour compléter proprement les sections manquantes (n'invente aucune URL) :
{extra_ctx}
"""

    prompt = f"""Tu es un Architecte d'Entreprise Senior. Harmonise la mise en forme et la structure Markdown de cette édition passée de la newsletter hebdomadaire ({date_str}) pour qu'elle respecte exactement notre gabarit éditorial unifié, tout en conservant fidèlement le fond, les analyses, les retours d'expérience et TOUS les liens/images d'origine.

Règles strictes d'harmonisation :
1. Titre principal sur la ligne 1 au format exact : `# 🚀 [Titre professionnel accrocheur]` (sans `**` autour du titre, jamais de `## **##`).
2. Un court paragraphe d'introduction de contexte immédiatement après le titre (pas de sous-titre `## Contexte`).
3. Organise le corps autour des axes stratégiques suivants (titres H2 propres, sans gras dans le titre H2) :
   - `## 1. 🔄 Rationalisation & Simplification du SI`
   - `## 2. 🏗️ Architecture Évolutive & Ingénierie Logicielle`
   - `## 3. 🧠 Data & Agentic AI`
   - `## 4. 💻 Agent Développeur & Développeur Augmenté` (regroupe ici les sujets d'ingénierie logicielle augmentée, revue de code IA, IDE/agents développeurs présents dans l'édition ou dans le contexte réel fourni)
   - `## 5. 🏦 IA & Métiers Bancaires` (uniquement si l'édition ou le contexte contient des sujets métiers bancaires / FinTech / secteur réglementé)
4. Si l'édition originale (ou le contexte réel fourni) contient une infographie d'architecture ou un Wardley Map avec une URL réelle, conserve-les dans des sections dédiées :
   - `## 📊 L'Infographie Technique de la Semaine`
   - `## 🗺️ La Carte Stratégique (Wardley Map) de la Semaine`
   ⚠️ N'invente JAMAIS d'URL d'image. Si aucune image réelle n'est disponible dans le texte ou le contexte, omets simplement la section visuelle correspondante.
5. Section Projets Pilotes :
   - `## 🚀 Projets Pilotes à Lancer sous 3 Mois`
   - Utilise des sous-titres `### Projet 1 : ...`, `### Projet 2 : ...` avec des puces homogènes (`- **Objectif** :`, `- **Périmètre équipe** :`, `- **Durée & Jalons** :`, `- **Critères de succès** :`, `- **Risques** :`). Si les projets pilotes existaient déjà dans l'édition, reformate-les proprement ; s'ils manquaient (édition tronquée), propose 3 projets pilotes concrets issus des articles de l'édition.
6. Si des cas réels passés à l'échelle sont présents (ou pour compléter une édition tronquée), structure-les sous `## 🏢 Projets Réels Passés à l'Échelle`.
7. Termine par `---` suivi d'une question d'ouverture : `**💬 Question pour engager la discussion :** ...`
8. Conserve TOUS les liens `[texte](URL)` d'origine (et répare toute URL coupée en fin d'édition tronquée grâce au contexte réel).
9. Réponds UNIQUEMENT avec le Markdown harmonisé final, sans commentaire avant ni après.
{extra_block}
Contenu original à harmoniser :
{raw_md}
"""
    out = client.generate(prompt, json_mode=False, reasoning_effort="low")
    if not out:
        return normalize_markdown_headings(raw_md)
    cleaned = clean_translated_text(out)
    return normalize_markdown_headings(cleaned)


def translate_edition_language(
    date_str: str,
    fr_md: str,
    lang: dict,
    model_name: str,
) -> tuple[str, str, int]:
    """Translate a single edition into one target language using Mistral."""
    code = lang["code"]
    name = lang["name"]
    client = LLMClient()
    client.provider = "mistral"
    client.model = model_name

    chunks = chunk_markdown_by_sections(fr_md, max_chunk_lines=100, max_chunk_chars=4500)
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
            translated_chunks.append(clean_translated_text(translated))
        else:
            print(f"    ⚠️ [{date_str} -> {code}] échec chunk {idx}/{len(chunks)}, fallback FR")
            translated_chunks.append(chunk)

    final_md = "\n\n".join(translated_chunks).strip() + "\n"
    out_path = NEWSLETTER_DIR / f"newsletter_{date_str}_{code}.md"
    out_path.write_text(final_md, encoding="utf-8")
    return date_str, code, len(final_md)


def main():
    if not os.environ.get("MISTRAL_API_KEY"):
        print("❌ MISTRAL_API_KEY manquante dans .env.")
        sys.exit(1)

    base_files = sorted(
        NEWSLETTER_DIR.glob("newsletter_[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md"),
        key=lambda p: p.name,
    )
    print(f"=== Harmonisation & Traduction de {len(base_files)} éditions (Mistral) ===")

    harmonizer = LLMClient()
    harmonizer.provider = "mistral"
    harmonizer.model = "mistral-large-latest"

    # Track which editions need full translation vs partial missing languages
    editions_to_translate: list[tuple[str, str, list[dict]]] = []

    for base_path in base_files:
        m = re.match(r"^newsletter_(\d{4}-\d{2}-\d{2})\.md$", base_path.name)
        if not m:
            continue
        date_str = m.group(1)
        raw_md = base_path.read_text(encoding="utf-8")

        if date_str == "2026-12-12":
            # Already in reference format; normalize line 1 H1 cleanly across all 10 files
            fixed = normalize_markdown_headings(raw_md)
            if fixed != raw_md:
                base_path.write_text(fixed, encoding="utf-8")
            fr_path = NEWSLETTER_DIR / f"newsletter_{date_str}_fr.md"
            fr_path.write_text(fixed, encoding="utf-8")
            for lang in LANGUAGES:
                if lang["code"] == "fr":
                    continue
                lp = NEWSLETTER_DIR / f"newsletter_{date_str}_{lang['code']}.md"
                if lp.exists():
                    ltxt = lp.read_text(encoding="utf-8")
                    lfixed = normalize_markdown_headings(ltxt)
                    if lfixed != ltxt:
                        lp.write_text(lfixed, encoding="utf-8")
            print(f"  ✓ {date_str} : déjà au format de référence (titre H1 normalisé)")
            continue

        if date_str == "2026-11-08":
            # Already full 40KB edition; normalize headings across existing languages & translate missing de/es/pt
            fixed = normalize_markdown_headings(raw_md)
            base_path.write_text(fixed, encoding="utf-8")
            (NEWSLETTER_DIR / f"newsletter_{date_str}_fr.md").write_text(fixed, encoding="utf-8")
            missing = []
            for lang in LANGUAGES:
                if lang["code"] == "fr":
                    continue
                lp = NEWSLETTER_DIR / f"newsletter_{date_str}_{lang['code']}.md"
                if lp.exists():
                    lfixed = normalize_markdown_headings(lp.read_text(encoding="utf-8"))
                    lp.write_text(lfixed, encoding="utf-8")
                else:
                    missing.append(lang)
            if missing:
                editions_to_translate.append((date_str, fixed, missing))
            print(f"  ✓ {date_str} : titres harmonisés ({len(missing)} langues à traduire)")
            continue

        # Harmonize past editions with Mistral Large
        print(f"  🔧 Harmonisation de {base_path.name}...")
        harmonized = harmonize_edition_markdown(date_str, raw_md, harmonizer)
        base_path.write_text(harmonized, encoding="utf-8")
        (NEWSLETTER_DIR / f"newsletter_{date_str}_fr.md").write_text(harmonized, encoding="utf-8")
        print(f"  ✓ {base_path.name} harmonisé ({len(harmonized):,} octets)")

        # Re-translate all 9 target languages so translations match harmonized FR
        target_langs = [l for l in LANGUAGES if l["code"] != "fr"]
        editions_to_translate.append((date_str, harmonized, target_langs))

    # Build translation job list
    jobs = []
    for date_str, fr_md, langs in editions_to_translate:
        for lang in langs:
            jobs.append((date_str, fr_md, lang))

    print(f"\n=== Traduction parallèle ({len(jobs)} fichiers avec mistral-medium-latest) ===")
    t0 = time.time()
    completed = 0
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [
            pool.submit(translate_edition_language, d, md, lang, "mistral-medium-latest")
            for (d, md, lang) in jobs
        ]
        for fut in as_completed(futures):
            d, code, nbytes = fut.result()
            completed += 1
            print(f"  [{completed}/{len(jobs)}] ✓ {d}_{code}.md ({nbytes:,} octets)")

    print(f"\n=== Reconstruction de la page HTML multilingue (13 éditions x 10 langues) ===")
    latest_path = NEWSLETTER_DIR / "newsletter_2026-12-12.md"
    paths = generate_multilingual_publication(base_filepath=latest_path, translate=False)
    print(f"Terminé en {time.time() - t0:.1f}s -> {paths.get('project_html')}")


if __name__ == "__main__":
    main()
