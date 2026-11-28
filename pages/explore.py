"""pages/explore.py — Explore: a project-discovery page showcasing three
SEPARATE projects by the Sahay AI author (LearnMate AI, LearnMate
Analytics AI, CyberShield AI). They are not Sahay features — the page
says so — and each card's button opens the project in a new browser tab,
so the Sahay AI session stays open.

Presentation only: no Supabase / OpenRouter / auth / session-state writes
anywhere in this module. Content lives in content/explore_projects.py;
images live in assets/projects/ and are embedded as data URIs (the same
technique components/theme.py's sahay_icon_html() uses for the app icon),
so they load identically locally and on Streamlit Community Cloud with no
static-file serving configuration.

Card structure (exact order): photograph -> project name -> complete
description -> "Explore Project →" button (st.link_button, which Streamlit
opens in a new tab).

Layout: the grid container uses CSS `auto-fit` columns, so it shows three
cards across on wide screens, two on tablet-width content areas and one
on phones with no horizontal overflow. Colours come from the app's
existing COLORS tokens and --sahay-* CSS variables; nothing new is added
to components/theme.py.
"""

from __future__ import annotations

import base64
import html
from pathlib import Path

import streamlit as st

from backend.logging_config import get_logger
from components.page_components.page_header import render_page_header
from components.theme import COLORS
from content.explore_projects import EXPLORE_BUTTON_LABEL, EXPLORE_PROJECTS

logger = get_logger(__name__)

PROJECT_IMAGE_DIR = Path(__file__).resolve().parent.parent / "assets" / "projects"
_GRID_KEY = "sahay_explore_grid"
_CARD_KEY_PREFIX = "sahay_explore_card_"
_SUBTITLE = "Discover innovative projects built with AI, data analytics, and cybersecurity."
_NOTE = (
    "These are separate projects, not features of Sahay AI. "
    "Each one opens in a new tab and Sahay AI stays open here."
)


@st.cache_data(show_spinner=False)
def _image_data_uri(filename: str) -> str:
    """Return the project photo as a data URI, or "" if it can't be read.
    Cached so the file is read/encoded once per server process."""
    path = PROJECT_IMAGE_DIR / filename
    try:
        encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
    except OSError:
        logger.warning("Explore project image missing or unreadable: %s", path)
        return ""
    return f"data:image/jpeg;base64,{encoded}"


def _inject_explore_css(dark: bool) -> None:
    card_bg = COLORS["card_dark"] if dark else COLORS["card_light"]
    text = COLORS["text_dark"] if dark else COLORS["text_light"]
    muted = COLORS["muted_dark"] if dark else COLORS["muted_light"]
    # One line, no blank lines inside the <style> block — see the markdown
    # blank-line note in components/page_components/page_header.py.
    css = (
        "<style>"
        f'div[class*="st-key-{_GRID_KEY}"]{{display:grid !important;'
        "grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr));"
        "gap:1.25rem !important;align-items:stretch;width:100%;max-width:1280px;}"
        f'div[class*="st-key-{_GRID_KEY}"] > *{{min-width:0;}}'
        f'div[class*="st-key-{_CARD_KEY_PREFIX}"]{{background:{card_bg};'
        "border:1px solid var(--sahay-border);border-radius:var(--sahay-radius);"
        "box-shadow:var(--sahay-shadow);overflow:hidden;padding:0 !important;"
        "gap:0 !important;height:100%;display:flex !important;flex-direction:column;"
        "transition:transform 220ms ease,border-color 220ms ease,box-shadow 220ms ease;}"
        f'div[class*="st-key-{_CARD_KEY_PREFIX}"]:hover{{transform:translateY(-3px);'
        f"border-color:{COLORS['lavender']}88;}}"
        f'div[class*="st-key-{_CARD_KEY_PREFIX}"] > div:first-child{{flex:1 1 auto;}}'
        f'div[class*="st-key-{_CARD_KEY_PREFIX}"] .stLinkButton{{padding:0 1.1rem 1.15rem 1.1rem;}}'
        ".sahay-explore-img{display:block;width:100%;aspect-ratio:16/9;"
        "object-fit:cover;border-radius:0;background:rgba(127,127,127,0.12);"
        "border-bottom:1px solid var(--sahay-border);}"
        ".sahay-explore-img-empty{aspect-ratio:16/9;width:100%;"
        "background:var(--sahay-gradient);opacity:0.35;}"
        ".sahay-explore-body{padding:1.1rem 1.1rem 1rem 1.1rem;}"
        f".sahay-explore-title{{font-size:1.08rem;font-weight:700;line-height:1.35;"
        f"color:{text};margin:0 0 0.6rem 0;overflow-wrap:anywhere;}}"
        f".sahay-explore-desc{{font-size:0.9rem;line-height:1.65;color:{muted};"
        "margin:0;overflow-wrap:anywhere;}"
        f".sahay-explore-note{{display:inline-block;margin:6px 0 18px 0;padding:6px 14px;"
        f"border-radius:999px;font-size:12.5px;color:{muted};"
        "border:1px solid var(--sahay-border);}"
        "@media (prefers-reduced-motion:reduce){"
        f'div[class*="st-key-{_CARD_KEY_PREFIX}"]{{transition:none;}}'
        f'div[class*="st-key-{_CARD_KEY_PREFIX}"]:hover{{transform:none;}}}}'
        "</style>"
    )
    st.markdown(css, unsafe_allow_html=True)


def _card_html(project: dict) -> str:
    """Photograph, name and full description as one continuous string (no
    blank lines — see the note in components/page_components/page_header.py)."""
    name = html.escape(project["name"])
    desc = html.escape(project["description"])
    uri = _image_data_uri(project["image"])
    if uri:
        position = html.escape(project.get("image_position", "center"), quote=True)
        image = (
            f'<img class="sahay-explore-img" src="{uri}" alt="{name}" '
            f'style="object-position:{position};" />'
        )
    else:
        image = '<div class="sahay-explore-img-empty"></div>'
    return (
        f"{image}"
        '<div class="sahay-explore-body">'
        f'<h3 class="sahay-explore-title sahay-display">{name}</h3>'
        f'<p class="sahay-explore-desc">{desc}</p>'
        "</div>"
    )


def render() -> None:
    dark = st.session_state.get("sahay_dark_mode", False)
    _inject_explore_css(dark)

    render_page_header("Explore", description=_SUBTITLE, icon="🔍")
    st.markdown(f'<div class="sahay-explore-note">{html.escape(_NOTE)}</div>', unsafe_allow_html=True)

    with st.container(key=_GRID_KEY):
        for project in EXPLORE_PROJECTS:
            with st.container(key=f"{_CARD_KEY_PREFIX}{project['key']}"):
                st.markdown(_card_html(project), unsafe_allow_html=True)
                st.link_button(
                    EXPLORE_BUTTON_LABEL,
                    project["url"],
                    type="primary",
                    use_container_width=True,
                )
