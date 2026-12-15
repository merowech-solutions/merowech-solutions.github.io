#!/usr/bin/env python3
"""Zero-dependency static Insights, RSS, and Sitemap generator for Merowech Solutions.

Uses only the Python 3 standard library (compatible with Python 3.9+).
Reads Markdown files in `content/insights/{en,de}/*.md` and generates:
  - /en/insights/<slug>/index.html & /de/insights/<slug>/index.html
  - /en/insights/index.html & /de/insights/index.html
  - /en/insights/rss.xml & /de/insights/rss.xml
  - /sitemap.xml
"""

from __future__ import annotations

import datetime as dt
import email.utils
import html
import json
import re
import shutil
from pathlib import Path
from typing import Dict, List, Tuple
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = "https://merowech-solutions.de"
BRAND_NAME = "Merowech Solutions"
EMAIL = "contact@merowech-solutions.de"
LINKEDIN_URL = "https://www.linkedin.com/in/udo-schlegel/"
LINKEDIN_LABEL = "linkedin.com/in/udo-schlegel"


def slugify(text: str) -> str:
    s = text.lower()
    s = (
        s.replace("ä", "ae")
        .replace("ö", "oe")
        .replace("ü", "ue")
        .replace("ß", "ss")
    )
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "section"


def parse_frontmatter(raw: str) -> Tuple[Dict[str, str], str]:
    if not raw.startswith("---\n"):
        raise ValueError("Markdown file must begin with YAML-style '---' frontmatter.")
    end = raw.find("\n---\n", 4)
    if end == -1:
        raise ValueError("Unclosed frontmatter block.")
    fm_block = raw[4:end]
    body = raw[end + 5 :].strip()
    meta: Dict[str, str] = {}
    for line in fm_block.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, body


def _format_link(match: re.Match[str]) -> str:
    label = match.group(1)
    href_raw = html.unescape(match.group(2))
    href = html.escape(href_raw, quote=True)
    if href_raw.startswith(("http://", "https://")) and not href_raw.startswith(ORIGIN):
        return f'<a href="{href}" target="_blank" rel="noopener noreferrer">{label}</a>'
    return f'<a href="{href}">{label}</a>'


def render_inline(text: str) -> str:
    escaped = html.escape(text, quote=False)
    # Inline code
    escaped = re.sub(r"`([^`]+)`", lambda m: f"<code>{m.group(1)}</code>", escaped)
    # Links [label](href)
    escaped = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _format_link, escaped)
    # Bold + italic, bold, italic
    escaped = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
    return escaped


def render_markdown(md: str) -> Tuple[str, List[Tuple[str, str]]]:
    lines = md.splitlines()
    out: List[str] = []
    toc: List[Tuple[str, str]] = []
    i = 0
    n = len(lines)

    while i < n:
        stripped = lines[i].strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            i += 1
            code_lines: List[str] = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            code_escaped = html.escape("\n".join(code_lines))
            out.append(f"<pre><code>{code_escaped}</code></pre>")
            continue

        # Callout block :::callout Title
        if stripped.startswith(":::callout"):
            title = stripped[len(":::callout") :].strip()
            i += 1
            c_lines: List[str] = []
            while i < n and lines[i].strip() != ":::":
                c_lines.append(lines[i].strip())
                i += 1
            i += 1
            c_body = render_inline(" ".join(x for x in c_lines if x))
            title_html = (
                f'<span class="callout-title">{html.escape(title)}</span>' if title else ""
            )
            out.append(f'<aside class="callout">{title_html}<p>{c_body}</p></aside>')
            continue

        # Blockquote > ...
        if stripped.startswith(">"):
            q_lines: List[str] = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            q_body = render_inline(" ".join(x for x in q_lines if x))
            out.append(f"<blockquote><p>{q_body}</p></blockquote>")
            continue

        # Headings
        if stripped.startswith("## "):
            h_text = stripped[3:].strip()
            h_id = slugify(h_text)
            toc.append((h_id, h_text))
            out.append(f'<h2 id="{h_id}">{render_inline(h_text)}</h2>')
            i += 1
            continue

        if stripped.startswith("### "):
            h_text = stripped[4:].strip()
            h_id = slugify(h_text)
            out.append(f'<h3 id="{h_id}">{render_inline(h_text)}</h3>')
            i += 1
            continue

        # Markdown Table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\s*\|[\s\-:|]+\|\s*$", lines[i + 1]):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows: List[List[str]] = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            th_html = "".join(f"<th>{render_inline(h)}</th>" for h in headers)
            trs_html = "".join(
                "<tr>" + "".join(f"<td>{render_inline(c)}</td>" for c in r) + "</tr>"
                for r in rows
            )
            out.append(
                f'<div class="table-wrap"><table><thead><tr>{th_html}</tr></thead><tbody>{trs_html}</tbody></table></div>'
            )
            continue

        # Unordered list
        if stripped.startswith("- "):
            items: List[str] = []
            while i < n and lines[i].strip().startswith("- "):
                items.append(f"<li>{render_inline(lines[i].strip()[2:].strip())}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                item_txt = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                items.append(f"<li>{render_inline(item_txt)}</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue

        # Standalone figure ![alt](src "caption")
        fig_match = re.match(
            r'^!\[([^\]]*)\]\(([^\s)"]+)(?:\s+"([^"]*)")?\)$',
            stripped,
        )
        if fig_match:
            alt_txt = html.escape(fig_match.group(1), quote=True)
            src_txt = html.escape(fig_match.group(2), quote=True)
            cap_raw = fig_match.group(3)
            cap_html = (
                f"<figcaption>{render_inline(cap_raw)}</figcaption>"
                if cap_raw
                else ""
            )
            out.append(
                f'<figure class="prose-figure"><div class="prose-figure-frame"><img src="{src_txt}" alt="{alt_txt}" loading="lazy" decoding="async" /></div>{cap_html}</figure>'
            )
            i += 1
            continue

        # Paragraph
        p_lines: List[str] = []
        while (
            i < n
            and lines[i].strip()
            and not lines[i].strip().startswith(("```", ":::callout", ">", "## ", "### ", "- ", "|", "!["))
            and not re.match(r"^\d+\.\s+", lines[i].strip())
        ):
            p_lines.append(lines[i].strip())
            i += 1
        out.append(f"<p>{render_inline(' '.join(p_lines))}</p>")

    return "\n".join(out), toc


def render_page_shell(
    *,
    lang: str,
    title: str,
    description: str,
    canonical: str,
    en_url: str,
    de_url: str,
    og_type: str,
    main_html: str,
    extra_head: str = "",
) -> str:
    title_esc = html.escape(title)
    desc_esc = html.escape(description)
    extra_block = f"\n{extra_head}" if extra_head else ""

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title_esc}</title>
  <meta name="description" content="{desc_esc}" />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="canonical" href="{canonical}" />
  <link rel="alternate" hreflang="en" href="{en_url}" />
  <link rel="alternate" hreflang="de" href="{de_url}" />
  <link rel="alternate" hreflang="x-default" href="{en_url}" />{extra_block}

  <meta property="og:type" content="{og_type}" />
  <meta property="og:site_name" content="{BRAND_NAME}" />
  <meta property="og:title" content="{title_esc}" />
  <meta property="og:description" content="{desc_esc}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{ORIGIN}/assets/img/og-card.svg" />

  <script src="/assets/js/theme-init.js"></script>
  <link rel="stylesheet" href="/assets/css/tokens.css" />
  <link rel="stylesheet" href="/assets/css/base.css" />
  <link rel="stylesheet" href="/assets/css/layout.css" />
  <link rel="stylesheet" href="/assets/css/components.css" />
</head>
<body>
  <site-header></site-header>

  <main id="main-content" class="container">
{main_html}
  </main>

  <site-footer></site-footer>
  <script type="module" src="/assets/js/main.js"></script>
</body>
</html>
"""


def render_article_page(lang: str, meta: Dict[str, str], body_html: str, toc: List[Tuple[str, str]]) -> str:
    is_de = lang == "de"
    slug = meta["slug"]
    alt_slug = meta["alt_slug"]

    en_url = f"{ORIGIN}/en/insights/{slug if not is_de else alt_slug}/"
    de_url = f"{ORIGIN}/de/insights/{slug if is_de else alt_slug}/"
    canonical = de_url if is_de else en_url

    back_href = "/de/insights/" if is_de else "/en/insights/"
    back_label = "← Alle Insights" if is_de else "← All Insights"
    toc_title = "INHALT" if is_de else "ON THIS PAGE"
    cta_kicker = "FACHLICHER AUSTAUSCH" if is_de else "TECHNICAL EXCHANGE"
    cta_title = (
        "Sie arbeiten an einer ähnlichen Fragestellung?"
        if is_de
        else "Working on a related machine learning or XAI challenge?"
    )
    cta_body = (
        "Schreiben Sie mir direkt per E-Mail oder vernetzen Sie sich auf LinkedIn für ein unverbindliches Fachgespräch."
        if is_de
        else "Reach out to me directly via email or connect on LinkedIn for a straightforward technical discussion."
    )
    copy_label = "E-Mail kopieren" if is_de else "Copy email"

    toc_items = "\n".join(
        f'              <li><a href="#{h_id}"' + (' class="is-active"' if idx == 0 else "") + f">{html.escape(h_txt)}</a></li>"
        for idx, (h_id, h_txt) in enumerate(toc)
    )

    ld_json = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": meta["title"],
            "description": meta["subtitle"],
            "datePublished": meta["date"],
            "inLanguage": lang,
            "author": {
                "@type": "Person",
                "name": "Udo Schlegel",
                "url": f"{ORIGIN}/en/about/",
                "sameAs": [LINKEDIN_URL],
            },
            "publisher": {
                "@type": "Organization",
                "name": BRAND_NAME,
                "url": ORIGIN,
            },
            "mainEntityOfPage": canonical,
        },
        ensure_ascii=False,
        indent=2,
    )

    extra_head = f'  <script type="application/ld+json">\n{ld_json}\n  </script>'
    meta_line = f'{html.escape(meta["date_label"])}  ·  {html.escape(meta["read_time"])}  ·  {html.escape(meta["topic"])}'
    title_esc = html.escape(meta["title"])
    sub_esc = html.escape(meta["subtitle"])

    main_html = f"""    <section class="page-header">
      <div class="mb-6">
        <a href="{back_href}" class="card-cta mt-0">{back_label}</a>
      </div>
      <div class="kicker">{meta_line}</div>
      <h1 class="page-title page-title-wide">{title_esc}</h1>
      <p class="lead">{sub_esc}</p>
    </section>

    <section class="section">
      <div class="article-layout">
        <article class="prose">
{body_html}
        </article>

        <aside class="sticky-rail">
          <div class="toc-box">
            <div class="toc-title">{toc_title}</div>
            <ul class="toc-list">
{toc_items}
            </ul>
          </div>
        </aside>
      </div>
    </section>

    <section class="section-last">
      <div class="cta-panel">
        <div class="cta-copy">
          <div class="kicker kicker-tight">{cta_kicker}</div>
          <h2 class="section-title mb-2">{cta_title}</h2>
          <p class="card-body">{cta_body}</p>
        </div>
        <div class="cta-actions">
          <div class="cta-email-group">
            <a href="mailto:{EMAIL}" class="btn btn-primary btn-mono">{EMAIL}</a>
            <button type="button" class="btn btn-secondary btn-mono" data-copy-email>{copy_label}</button>
          </div>
          <a href="{LINKEDIN_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-mono">{LINKEDIN_LABEL} ↗</a>
        </div>
      </div>
    </section>"""

    return render_page_shell(
        lang=lang,
        title=f"{meta['title']} — {BRAND_NAME}",
        description=meta["subtitle"],
        canonical=canonical,
        en_url=en_url,
        de_url=de_url,
        og_type="article",
        main_html=main_html,
        extra_head=extra_head,
    )


def render_insights_index(lang: str, posts: List[Dict[str, str]]) -> str:
    is_de = lang == "de"
    en_url = f"{ORIGIN}/en/insights/"
    de_url = f"{ORIGIN}/de/insights/"
    canonical = de_url if is_de else en_url
    rss_href = f"/{lang}/insights/rss.xml"

    title = (
        f"Insights — Dr. Udo Schlegel | {BRAND_NAME}"
        if is_de
        else f"Insights — Dr. Udo Schlegel | {BRAND_NAME}"
    )
    desc = (
        "Meine Insights zu Data Science, Machine Learning, Explainable AI (XAI), Zeitreihen und vertrauenswürdiger KI – mit Code, Vorträgen und Erfahrungen aus Forschung und freiberuflicher Beratung."
        if is_de
        else "My insights on Data Science, Machine Learning, Explainable AI (XAI), Time Series, and trustworthy AI—sharing code, talks, and lessons from research and freelance consulting."
    )
    kicker = "INSIGHTS & NOTIZEN" if is_de else "INSIGHTS & NOTES"
    h1 = (
        "Persönliche Notizen, Forschungseinblicke & Praxisbeiträge zu ML & XAI."
        if is_de
        else "Personal notes, research deep-dives & practical ML essays."
    )
    toolbar_label = "Themenfilter" if is_de else "Topic filter"
    rss_label = "RSS-Feed abonnieren ↗" if is_de else "Subscribe via RSS ↗"

    # Build topic filter toolbar only when multiple essays exist
    filter_html = ""
    if len(posts) > 1:
        tag_labels = {
            "Time Series": "Zeitreihen" if is_de else "Time Series",
            "GenAI": "GenAI & Evals",
        }
        seen_tags: List[str] = []
        for p in posts:
            for raw_tag in p.get("tags", "").split(","):
                t = raw_tag.strip()
                if t and t not in seen_tags:
                    seen_tags.append(t)

        filters = [("all", "Alle" if is_de else "All")] + [
            (t, tag_labels.get(t, t)) for t in seen_tags
        ]
        pills_html = "\n".join(
            f'          <button type="button" class="pill{" is-active" if idx == 0 else ""}" data-filter-tag="{html.escape(tag)}" aria-pressed="{"true" if idx == 0 else "false"}">{html.escape(label)}</button>'
            for idx, (tag, label) in enumerate(filters)
        )
        filter_html = f"""        <div class="filter-bar mb-0" role="toolbar" aria-label="{toolbar_label}">
{pills_html}
        </div>
"""

    rows_html = "\n".join(
        f"""        <a href="/{lang}/insights/{p['slug']}/" class="insight-row" data-post-tags="{html.escape(p['tags'])}">
          <div>
            <span class="insight-row-topic">{html.escape(p['topic'])}</span>
            <h2 class="insight-row-title">{html.escape(p['title'])}</h2>
            <p class="insight-row-summary">{html.escape(p['subtitle'])}</p>
          </div>
          <span class="insight-row-meta">{html.escape(p['date_label'])} · {html.escape(p['read_time'])}</span>
        </a>"""
        for p in posts
    )

    main_html = f"""    <section class="page-header">
      <div class="kicker">{kicker}</div>
      <h1 class="page-title">{html.escape(h1)}</h1>
      <p class="lead">{html.escape(desc)}</p>
    </section>

    <section class="section-last">
      <div class="toolbar-row mb-6">
{filter_html}        <a href="{rss_href}" class="card-cta mt-0">{rss_label}</a>
      </div>

      <div class="insight-list">
{rows_html}
      </div>
    </section>"""

    extra_head = f'  <link rel="alternate" type="application/rss+xml" title="{html.escape(title)}" href="{rss_href}" />'

    return render_page_shell(
        lang=lang,
        title=title,
        description=desc,
        canonical=canonical,
        en_url=en_url,
        de_url=de_url,
        og_type="website",
        main_html=main_html,
        extra_head=extra_head,
    )


def render_rss(lang: str, posts: List[Dict[str, str]]) -> str:
    is_de = lang == "de"
    title = (
        f"{BRAND_NAME} · Udo Schlegel — Insights (Deutsch)"
        if is_de
        else f"{BRAND_NAME} · Udo Schlegel — Insights (English)"
    )
    desc = (
        "Insights und Fachbeiträge von Dr. Udo Schlegel zu Data Science, Machine Learning und Explainable AI."
        if is_de
        else "Insights and technical essays by Dr. Udo Schlegel on Data Science, Machine Learning, and Explainable AI."
    )
    items = []
    for p in posts:
        url = f"{ORIGIN}/{lang}/insights/{p['slug']}/"
        d = dt.date.fromisoformat(p["date"])
        pub_dt = email.utils.format_datetime(
            dt.datetime(d.year, d.month, d.day, 9, 0, 0, tzinfo=dt.timezone.utc)
        )
        items.append(
            f"""    <item>
      <title>{xml_escape(p['title'])}</title>
      <link>{url}</link>
      <guid>{url}</guid>
      <pubDate>{pub_dt}</pubDate>
      <description>{xml_escape(p['subtitle'])}</description>
    </item>"""
        )

    items_xml = "\n".join(items)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>{xml_escape(title)}</title>
    <link>{ORIGIN}/{lang}/insights/</link>
    <description>{xml_escape(desc)}</description>
    <language>{lang}</language>
{items_xml}
  </channel>
</rss>
"""


def build_sitemap(en_posts: List[Dict[str, str]], de_posts: List[Dict[str, str]]) -> str:
    today = dt.date.today().isoformat()
    static_routes = [
        "/en/",
        "/de/",
        "/en/services/machine-learning/",
        "/de/leistungen/machine-learning/",
        "/en/services/explainable-ai/",
        "/de/leistungen/explainable-ai/",
        "/en/services/ai-strategy/",
        "/de/leistungen/ki-strategie/",
        "/en/services/genai-systems/",
        "/de/leistungen/genai-systeme/",
        "/en/insights/",
        "/de/insights/",
        "/en/about/",
        "/de/ueber-mich/",
        "/en/contact/",
        "/de/kontakt/",
    ]

    entries: List[str] = [
        f"""  <url>
    <loc>{ORIGIN}{loc}</loc>
    <lastmod>{today}</lastmod>
  </url>"""
        for loc in static_routes
    ]

    for lang, posts in (("en", en_posts), ("de", de_posts)):
        for p in posts:
            entries.append(
                f"""  <url>
    <loc>{ORIGIN}/{lang}/insights/{p['slug']}/</loc>
    <lastmod>{p['date']}</lastmod>
  </url>"""
            )

    urls_xml = "\n".join(entries)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls_xml}
</urlset>
"""


def process_language(lang: str) -> List[Dict[str, str]]:
    src_dir = ROOT / "content" / "insights" / lang
    out_base = ROOT / lang / "insights"
    out_base.mkdir(parents=True, exist_ok=True)

    posts: List[Dict[str, str]] = []
    for md_file in sorted(src_dir.glob("*.md")):
        raw = md_file.read_text(encoding="utf-8")
        meta, md_body = parse_frontmatter(raw)
        body_html, toc = render_markdown(md_body)
        article_html = render_article_page(lang, meta, body_html, toc)

        article_dir = out_base / meta["slug"]
        article_dir.mkdir(parents=True, exist_ok=True)
        (article_dir / "index.html").write_text(article_html, encoding="utf-8")
        posts.append(meta)

    posts.sort(key=lambda p: p["date"], reverse=True)
    active_slugs = {p["slug"] for p in posts}
    for child in out_base.iterdir():
        if child.is_dir() and child.name not in active_slugs:
            shutil.rmtree(child)

    (out_base / "index.html").write_text(render_insights_index(lang, posts), encoding="utf-8")
    (out_base / "rss.xml").write_text(render_rss(lang, posts), encoding="utf-8")
    return posts


def main() -> None:
    en_posts = process_language("en")
    de_posts = process_language("de")
    sitemap_xml = build_sitemap(en_posts, de_posts)
    (ROOT / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")
    print(f"Built {len(en_posts)} EN essays, {len(de_posts)} DE essays, RSS feeds, and sitemap.xml.")


if __name__ == "__main__":
    main()
