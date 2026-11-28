"""
content/explore_projects.py
----------------------------
Static, editorial data for the Explore page (pages/explore.py): three
separate projects built by the Sahay AI author. These are NOT Sahay AI
features — the page labels them as separate applications that open in a
new browser tab.

Names, descriptions and URLs below are the exact approved wording; edit
them here (not in pages/explore.py) if they ever need to change.

`image` is a filename inside assets/projects/ (committed to the repo, so
it ships with the deployment — nothing depends on a temporary directory).
`image_position` is the CSS object-position used when the card crops the
image to the shared card ratio (see pages/explore.py).
"""

from __future__ import annotations

EXPLORE_PROJECTS: list[dict] = [
    {
        "key": "learnmate_ai",
        "name": "LearnMate AI – Personalized Career Learning Pathway Agent",
        "description": (
            "LearnMate AI is an agentic career-learning platform that creates "
            "personalized roadmaps, identifies skill gaps, and recommends relevant "
            "courses and certifications. Powered by IBM watsonx.ai and Granite "
            "models, it combines intelligent guidance with downloadable PDF and "
            "Word reports, secure Supabase accounts, and an administrative "
            "dashboard in a polished, responsive Streamlit experience."
        ),
        "url": "https://learnmate-ai-personalized-career-learning-pathway-agent.streamlit.app/",
        "image": "learnmate_ai.jpg",
        "image_position": "center top",
    },
    {
        "key": "learnmate_analytics_ai",
        "name": "LearnMate Analytics AI",
        "description": (
            "LearnMate Analytics AI transforms placement and other structured "
            "datasets into actionable insights through exploratory analysis, "
            "predictive modelling, clustering, and interactive scenario "
            "simulations. Its AI Insight Copilot answers natural-language "
            "questions using evidence from the active dataset, while adaptive "
            "profiling supports multiple domains and preserves a specialized "
            "campus-placement workflow for informed decision-making."
        ),
        "url": "https://learnmate-analytics-ai-student-employability.streamlit.app/",
        "image": "learnmate_analytics_ai.jpg",
        "image_position": "center top",
    },
    {
        "key": "cybershield_ai",
        "name": "CyberShield AI – Intelligent Cybersecurity Toolkit",
        "description": (
            "CyberShield AI is an educational cybersecurity toolkit that helps "
            "users examine suspicious URLs, generate and inspect QR codes, and "
            "calculate file hashes. Built with Python and Streamlit, it also "
            "offers cybersecurity learning resources, optional VirusTotal "
            "lookups, and CyberGuide AI, an OpenRouter-powered guide for "
            "accessible security awareness and practical digital safety."
        ),
        "url": "https://cybershield-ai-intelligent-cybersecurity-toolkit.streamlit.app/",
        "image": "cybershield_ai.jpg",
        "image_position": "center top",
    },
]

EXPLORE_BUTTON_LABEL = "Explore Project →"
