<div align="center">

<img src="assets/sahay_icon.svg" alt="Sahay AI logo" width="84" height="84">

# Sahay AI – Your AI Companion for Student Wellbeing

**An AI-powered student wellness companion — a calm, supportive space to reflect, check in, and find real support.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?style=flat&logo=supabase&logoColor=white)
![AI](https://img.shields.io/badge/AI-OpenRouter-8B85C1?style=flat)

[Overview](#overview) · [Features](#key-features) · [Explore](#explore--discover-other-projects) · [Setup](#installation--setup) · [Architecture](#system-architecture) · [Responsible Use](#limitations-and-responsible-use)

</div>

Sahay AI is a Streamlit web application that combines a conversational AI companion with practical wellness tools — mood check-ins, relaxation activities, self-reported wellness trends, and curated support resources — for students navigating everyday stress. It is **not** a therapist, doctor, or crisis service, and it never claims to be one.

Built for the Edunet Foundation × IBM SkillsBuild "AI for Non-Technical Students" internship, problem statement: *Mental Health Companion Chatbot*.

![Image Alt](https://github.com/tejasvimunjal17-source/LearnMate/blob/main/utils/file_000000005930821195115066d5f57910.png)

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" alt="" style="max-width: 100%; display: inline-block;" data-target="animated-image.originalImage">

Live At: https://sahay-ai-ai-companion-for-student-wellbeing.streamlit.app/ 

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" alt="" style="max-width: 100%; display: inline-block;" data-target="animated-image.originalImage">

---

<details open>
<summary>📋 <strong>Table of Contents</strong></summary>
<br>

1. [Overview](#overview)
2. [Key Features](#key-features)
3. [Explore – Discover Other Projects](#explore--discover-other-projects)
4. [Application Pages](#application-pages)
5. [AI Companion & Safety Pipeline](#ai-companion--safety-pipeline)
6. [Technology Stack](#technology-stack)
7. [System Architecture](#system-architecture)
8. [Application Navigation](#application-navigation)
9. [Project Structure](#project-structure)
10. [Application Screenshots](#application-screenshots)
11. [Streamlit App-Shell Configuration](#streamlit-app-shell-configuration)
12. [Installation & Setup](#installation--setup)
13. [Environment Variables](#environment-variables)
14. [Database Setup](#database-setup)
15. [Authentication & Demo Mode](#authentication--demo-mode)
16. [Reports & Data Export](#reports--data-export)
17. [Privacy & Safety](#privacy--safety)
18. [Admin Panel](#admin-panel)
19. [Application Usage](#application-usage)
20. [Deployment](#deployment)
21. [Current Project Status](#current-project-status)
22. [Limitations and Responsible Use](#limitations-and-responsible-use)
23. [Potential Future Work](#potential-future-work)
24. [Acknowledgements and Credits](#acknowledgements-and-credits)

</details>

---

## Overview

Sahay AI gives students a low-pressure place to talk through what's on their mind, notice patterns in how they've been feeling, and find the right kind of help when they want more than a chat — whether that's a breathing exercise, a support resource, or a real person.

**Who it's for:** students dealing with the ordinary pressures of academic life — exam stress, procrastination, sleep, loneliness, motivation — who want a private, judgment-free space to check in with themselves.

**What AI does here:** a conversational companion (built on a large language model via OpenRouter) that responds supportively to what a student shares, offers a non-clinical mood signal, and occasionally suggests a relevant wellness activity — always screened by a deterministic safety layer that runs independently of the model.

**What Sahay AI is *not*:** it does not diagnose, prescribe, or claim to be a therapist, psychologist, psychiatrist, or doctor, and it does not replace professional or emergency care. If a student is in immediate danger, the app's Human Help page is designed to point them to real emergency and support channels — Sahay AI does not attempt to handle the situation itself.

---

## Key Features

> Some features depend on how the app is deployed. Signed-in features need a configured Supabase project; AI replies need an OpenRouter key; **Demo Mode** needs neither. See [Authentication & Demo Mode](#authentication--demo-mode).

### AI Companion

| Feature | What it does |
|---|---|
| 💬 **Sahay Companion** | Full conversational chat with persisted history (signed-in users), grouped by Today / Yesterday / Older, with rename, delete, and clear-conversation controls |
| 🎈 **Floating Companion** | A lightweight, always-available chat widget on every dashboard page — session-only, independent of the persisted Companion history. It can be hidden with the "AI Chatbot" toggle in Settings (a visibility switch only) |
| 🛡️ **Safety pipeline** | Deterministic input and output screening around every model call, independent of the language model (see [AI Companion & Safety Pipeline](#ai-companion--safety-pipeline)) |
| 🌐 **Language preference** | Companion replies follow a preferred language chosen in Profile: English, Hindi, or Hinglish |

### Student Wellbeing

| Feature | What it does |
|---|---|
| 🙂 **Mood Check-in** | Mood picker plus optional stress / energy / sleep self-rating scales and a free-text note |
| 📈 **Mood History** | Chronological list of past mood entries with distribution and trend charts; per-entry deletion |
| 📊 **Wellness Dashboard** | At-a-glance activity summary — conversation counts, mood check-ins, mood distribution, self-reported wellness trends |
| 🔥 **Learning Streak** | A "🔥 N" pill in the page header that opens a dialog with the current streak and this week's 7-day status, computed from existing activity (conversations, mood check-ins, wellness activities). Signed-out and Demo Mode users see "–" rather than an invented number |
| 🧘 **Relaxation Center** | Eight guided wellness activities with step-by-step instructions and completion tracking |
| 🗂️ **Conversations** | Dedicated list view of every saved conversation, linking back into the full Companion |
| 📚 **Support Resources** | Ten practical, non-clinical guides for common student experiences |

### Support

| Feature | What it does |
|---|---|
| 🇮🇳 **Government & Student Support Services** | Plain-language explanations of relevant support programs, with official links where verified |
| 🤝 **Human Help** | Tiered support: everyday people to talk to, urgent-danger guidance, and a crisis-resources section that only ever shows verified information |

### Explore – Project Showcase

| Feature | What it does |
|---|---|
| 🔍 **Explore** | A discovery page presenting three separate projects by the Sahay AI author — each with a screenshot, name, description, and an **Explore Project →** button that opens the live app in a new tab. See [Explore – Discover Other Projects](#explore--discover-other-projects) |

### Accounts, Privacy, and Reports

| Feature | What it does |
|---|---|
| 📄 **Reports** | Downloadable Wellness Reflection Report (PDF or DOCX) over a selectable 7/14/30-day window |
| 👤 **Profile** | Manage display name and preferred chat language |
| 🔒 **Privacy Controls** | Plain-language data explanation, plus self-service deletion of conversation and mood history |
| ⚙️ **Settings** | Dark mode toggle, an "AI Chatbot" visibility toggle, and a feedback submission form |
| 🎭 **Demo Mode** | Explore the full app with no account — nothing typed in Demo Mode is saved anywhere |
| 🔐 **Authentication** | Email/password sign-up and login, password reset, and Google sign-in, all via Supabase Auth |

### Administration

| Feature | What it does |
|---|---|
| 🛡️ **Admin Panel** | A separate, isolated dashboard for administrators — never linked from student navigation (see [Admin Panel](#admin-panel)) |

---

## Explore – Discover Other Projects

**Explore** is a page inside Sahay AI that showcases three **separate** applications built by the Sahay AI author, covering educational technology, AI, data analytics, and cybersecurity. They are independent platforms, **not features of Sahay AI**. Each card shows a screenshot, the project name, a description, and an **Explore Project →** button that opens the live application in a new browser tab, so Sahay AI stays open.

In the sidebar, **Explore** sits in a **Discover** group, directly after Human Help and before the Account group. The page is implemented in `pages/explore.py`, its project data lives in `content/explore_projects.py`, and the screenshots are stored in `assets/projects/`.

<table>
<tr>
<td width="33%" valign="top">

### LearnMate AI – Personalized Career Learning Pathway Agent

An agentic career-learning platform that creates personalized roadmaps, identifies skill gaps, and recommends relevant courses and certifications. Powered by IBM watsonx.ai and Granite models, it combines intelligent guidance with downloadable PDF and Word reports, secure Supabase accounts, and an administrative dashboard in a polished, responsive Streamlit experience.

🔗 [Open live application](https://learnmate-ai-personalized-career-learning-pathway-agent.streamlit.app/)

</td>
<td width="33%" valign="top">

### LearnMate Analytics AI

LearnMate Analytics AI transforms placement and other structured datasets into actionable insights through exploratory analysis, predictive modelling, clustering, and interactive scenario simulations. Its AI Insight Copilot answers natural-language questions using evidence from the active dataset, while adaptive profiling supports multiple domains and preserves a specialized campus-placement workflow for informed decision-making.

🔗 [Open live application](https://learnmate-analytics-ai-student-employability.streamlit.app/)

</td>
<td width="33%" valign="top">

### CyberShield AI – Intelligent Cybersecurity Toolkit

CyberShield AI is an educational cybersecurity toolkit that helps users examine suspicious URLs, generate and inspect QR codes, and calculate file hashes. Built with Python and Streamlit, it also offers cybersecurity learning resources, optional VirusTotal lookups, and CyberGuide AI, an OpenRouter-powered guide for accessible security awareness and practical digital safety.

🔗 [Open live application](https://cybershield-ai-intelligent-cybersecurity-toolkit.streamlit.app/)

</td>
</tr>
</table>

| Project | Live application |
|---|---|
| LearnMate AI – Personalized Career Learning Pathway Agent | <https://learnmate-ai-personalized-career-learning-pathway-agent.streamlit.app/> |
| LearnMate Analytics AI | <https://learnmate-analytics-ai-student-employability.streamlit.app/> |
| CyberShield AI – Intelligent Cybersecurity Toolkit | <https://cybershield-ai-intelligent-cybersecurity-toolkit.streamlit.app/> |

The Explore page is presentation only: it does not use Supabase, OpenRouter, authentication, or any session-state writes. Project names, descriptions, and URLs are edited in `content/explore_projects.py`.

---

## Application Pages

| Page | Purpose | Main Capabilities |
|---|---|---|
| **Overview** | Home dashboard | At-a-glance activity snapshot and a quick way into the Companion |
| **Sahay Companion** | Full AI chat experience | Persisted, multi-conversation chat history; rename/delete; per-turn mood signal; wellness suggestions |
| **Mood Check-in** | Log how you're feeling | Mood picker, optional stress/energy/sleep scales, free-text note |
| **Wellness Dashboard** | Activity summary | Conversation/check-in counts, mood distribution, self-reported trend charts |
| **Relaxation** | Guided wellness activities | 8 activities with instructions and completion tracking |
| **Mood History** | Past mood entries | Chronological list, charts, per-entry deletion |
| **Conversations** | Saved conversation list | Browse and reopen any saved conversation |
| **Support Resources** | Practical guidance | 10 topic guides with tips and links to relevant activities |
| **Government & Student Support Services** | Program information | Plain-language explanations of relevant support programs |
| **Human Help** | Real support pathways | Everyday support contacts, urgent-danger guidance, verified crisis resources |
| **Explore** | Project discovery | Three separate projects with links to their live applications |
| **Reports** | Wellness summary export | PDF/DOCX Wellness Reflection Report over a selectable period |
| **Profile** | Account details | Display name and preferred language |
| **Privacy** | Data control | Explanation of data handling; delete conversations or mood history |
| **Settings** | App preferences | Dark mode, AI Chatbot visibility, feedback submission |

---

## AI Companion & Safety Pipeline

The Companion is designed to be calm, supportive, and non-judgmental — a space to talk through how your day or week is going, not a diagnostic tool.

**Provider:** conversational responses and mood classification are generated through **OpenRouter**, a unified API gateway for large language models (`backend/openrouter_client.py`). The default model, configurable via the `OPENROUTER_MODEL` environment variable, is `openai/gpt-4o-mini`.

Every chat turn runs through a single, fixed pipeline (`chatbot/response_generator.py::generate_response()`), so no other code path can call the AI provider directly or skip a safety step:

1. **Input safety screening** (`chatbot/safety.py`) — deterministic, pattern-based checks that run *before* the model is ever called, independent of the LLM itself. A crisis or blocked outcome short-circuits the turn with fixed, deterministic text.
2. **Mood analysis** (`chatbot/mood_analyzer.py`) — a non-clinical signal (e.g. "Calm," "Anxious," "Stressed") derived from the message. This is explicitly documented in the code as an *application-level signal, never a medical diagnosis*.
3. **Response generation** — the OpenRouter call itself, guided by a system prompt (`chatbot/system_prompt.py`) instructing the model not to diagnose, prescribe, or claim a professional identity.
4. **Output safety screening** — a final check on the model's reply before it reaches the user; a blocked reply is replaced with a safe fallback text.

If `OPENROUTER_API_KEY` isn't configured, the app degrades gracefully to a clearly-labeled placeholder reply instead of failing — it never silently pretends to be connected.

Signed-in users get a full, persisted conversation history; the floating Companion widget available on every dashboard page is a lighter, session-only quick-chat, deliberately not wired to that persisted history.

<details>
<summary><strong>Additional implementation details</strong> (agents, tools, safety categories)</summary>
<br>

These details come from the source code and are not covered by the pipeline summary above.

- **Two agents.** `AGENT_REGISTRY` defines a `companion` agent (used by the Sahay Companion page) and a `navigator` agent (used by the floating widget). Both run through the same `generate_response()` pipeline and the same safety screening; they differ in system prompt and in which tools they may use.
- **Controlled, read-only tool layer.** `chatbot/tools.py` defines a fixed `TOOL_REGISTRY` of seven tools: `get_user_checkins`, `get_recent_conversation_summary`, `get_wellness_progress`, `recommend_relaxation_activity`, `recommend_resource`, `find_human_support`, and `open_page`. Each agent has an explicit allowlist (the Companion may use all except `open_page`; the Navigator may use `recommend_relaxation_activity`, `recommend_resource`, `find_human_support`, and `open_page`). The model runs at most 3 tool-calling rounds per turn.
- **Tool safeguards.** Per-user tools use the signed-in user's RLS-scoped, anon-key session and never the admin client; tools accept no table names, raw queries, or user IDs from the model; no write or delete tools exist; free-text mood notes and message content are never returned to the model; Demo Mode returns empty results without touching Supabase.
- **Navigation suggestions.** When the Navigator's `open_page` tool returns a valid page key, the floating widget can offer to open that page. A blocked reply never carries such a suggestion.
- **Conversation context.** History sent to the model is trimmed to the most recent 12 turns (`MAX_HISTORY_TURNS`).
- **Screened categories.** `chatbot/safety.py` contains deterministic pattern sets for self-harm, violence, medical-diagnosis requests, medication questions, dangerous medical instructions, dependency, and prompt-injection attempts on input, plus diagnostic-style language on output.
- **Mood vocabulary.** Mood analysis returns one of: Happy, Calm, Neutral, Sad, Stressed, Anxious, Lonely, Angry, Overwhelmed, with a positive/neutral/negative sentiment. Some moods map to a suggested wellness activity.
- **Safety-event logging.** For signed-in users, crisis and blocked outcomes are recorded in the `safety_events` table by `backend/safety_log.py`. The function accepts only a user ID, a category, and an action (`crisis` or `block`) — never message text or AI replies. Logging is best-effort and never interrupts the chat turn.

</details>

---

## Technology Stack

### Programming Language
| Technology | Role |
|---|---|
| Python 3.10+ | Entire application (UI, backend service layer, AI pipeline, exports) |

### Application Framework
| Technology | Role |
|---|---|
| [Streamlit](https://streamlit.io/) (`>=1.38`) | Application framework — renders every page, form, and widget |
| Custom CSS design tokens (`components/theme.py`) | Consistent visual system — color, radius, shadow, typography, light/dark mode |

### AI and LLM Integration
| Technology | Role |
|---|---|
| [OpenRouter](https://openrouter.ai/) | LLM API gateway for the Companion's conversational responses and mood classification (default model: `openai/gpt-4o-mini`) |
| `requests` | HTTP client used by `backend/openrouter_client.py` |

### Backend / Database
| Technology | Role |
|---|---|
| [Supabase](https://supabase.com/) (Postgres) | Stores conversations, messages, mood events, wellness activity logs, profiles, feedback, and safety events |
| Supabase Row Level Security (RLS) | Enforces per-user data isolation at the database level |
| `supabase` Python client | Anon-key (RLS-scoped) client for student data; separate service-role client for the admin panel only |

### Authentication
| Technology | Role |
|---|---|
| Supabase Auth | Email/password sign-up, login, password reset |
| Google OAuth (via Supabase Auth) | Optional "Continue with Google" sign-in |
| bcrypt | Password hashing for the separate, independent admin-account system |

### Data Processing
| Technology | Role |
|---|---|
| pandas | Used by the admin views for charts and tables. It is not listed separately in `requirements.txt`; it is installed as a Streamlit dependency |
| Streamlit charts | `st.line_chart` / `st.bar_chart` for admin charts |

### Reporting and Export
| Technology | Role |
|---|---|
| [fpdf2](https://github.com/py-pdf/fpdf2) | Generates the PDF Wellness Reflection Report |
| [python-docx](https://python-docx.readthedocs.io/) | Generates the DOCX Wellness Reflection Report |

### Security
| Technology | Role |
|---|---|
| Supabase Row Level Security | Per-user data isolation |
| Deterministic safety layer (`chatbot/safety.py`) | Input and output screening independent of the LLM |
| bcrypt | Admin password hashing |
| `python-dotenv` | Loads local `.env` values; secrets are otherwise read from environment variables or Streamlit secrets (`config.py`) |

### Hosting
| Technology | Role |
|---|---|
| Streamlit (any Streamlit-compatible host) | Hosting |
| `.streamlit/config.toml` | Suppresses Streamlit's default multipage navigation/toolbar in favor of Sahay's own custom UI |

---

## System Architecture

![Image Alt](https://github.com/tejasvimunjal17-source/LearnMate/blob/main/utils/file_00000000385482118c578ff908f5417c.png)

```mermaid
flowchart TD
    S([Student]) --> APP["Streamlit application<br/>streamlit_app.py<br/>auth gate · admin gate · custom page router"]

    APP --> NAV["Custom navigation<br/>components/sidebar.py · topbar.py<br/>chatbot_launcher.py"]
    APP --> ADMIN["Admin shell<br/>admin/* · isolated session · own login"]

    NAV --> PAGES["Pages and components<br/>pages/*.py · one render() per page<br/>components/cards.py · page_components/*"]

    PAGES --> AI["AI services · chatbot/*<br/>safety screening → mood analysis<br/>→ OpenRouter call → output screening"]
    PAGES --> DATA["Backend / data layer<br/>backend/auth.py · conversations.py<br/>streak.py · safety_log.py"]
    PAGES --> EXPLORE["Explore page<br/>pages/explore.py<br/>content/explore_projects.py"]

    AI --> OR[(OpenRouter API)]
    AI --> DATA
    DATA --> SB[("Supabase<br/>Postgres + Auth<br/>RLS-scoped per user")]
    ADMIN --> ADATA["backend/admin_auth.py<br/>admin_data.py · audit_log.py"]
    ADATA --> SB
    EXPLORE -.->|"opens in a new tab"| EXT["Separate projects<br/>LearnMate AI · LearnMate Analytics AI<br/>CyberShield AI"]
```

Student-facing code uses only the anon-key, RLS-scoped Supabase client. The service-role client is reserved for the admin panel and the safety-event writer.

---

## Application Navigation

Sahay AI does **not** use Streamlit's native file-based multipage routing. All 15 user-facing modules under `pages/` are plain Python files, each exposing a single `render()` function — they are wired together entirely by the application's own custom router, not by Streamlit's automatic page discovery.

`streamlit_app.py` maintains a `PAGE_RENDERERS` dictionary mapping a page key (e.g. `"overview"`, `"companion"`, `"explore"`) to that page's `render` function. The currently active page is tracked in `st.session_state["sahay_page"]`, set by the custom sidebar (`components/sidebar.py`) whenever a navigation item is clicked, and dispatched each rerun via `PAGE_RENDERERS[current_page]()`. An import-time `assert` cross-checks `PAGE_RENDERERS`'s keys against `components/sidebar.py`'s `ALL_PAGE_KEYS`, so the two can't silently drift apart.

The sidebar groups pages as follows:

| Group | Items |
|---|---|
| Main | Overview · Sahay Companion · Mood Check-in · Wellness Dashboard |
| Wellness | Relaxation · Mood History · Conversations · Resources |
| Support | Government Services · Human Help |
| Discover | **Explore** |
| Account | Reports · Profile · Privacy · Settings |

A **Log Out** button (or **Exit Demo Mode** in Demo Mode) sits at the bottom of the sidebar.

The sidebar itself is a custom off-canvas drawer (fixed positioning, open/closed via `st.session_state["sahay_sidebar_open"]`), and the floating Companion widget is a separately fixed-position container — both built entirely in Streamlit/CSS, with no client-side routing framework involved.

---

## Project Structure

```
sahay-ai/
├── streamlit_app.py            # Entry point: auth gate, admin gate, custom page router
├── config.py                   # Centralized env/secrets loader
├── requirements.txt
├── .env.example                # Template for local, non-Streamlit environments
├── .gitignore
├── .streamlit/
│   ├── config.toml             # Hides Streamlit's default nav/toolbar chrome
│   └── secrets.toml.example    # Template for local secrets — copy, never commit
│
├── pages/                      # One file per user-facing page, each exposing render()
│   ├── overview.py
│   ├── companion.py
│   ├── mood_checkin.py
│   ├── wellness_dashboard.py
│   ├── relaxation.py
│   ├── mood_history.py
│   ├── conversations.py
│   ├── resources.py
│   ├── government_services.py
│   ├── human_help.py
│   ├── explore.py              # Explore – project showcase
│   ├── reports.py
│   ├── profile.py
│   ├── privacy.py
│   └── settings.py
│
├── components/                 # Shared, presentation-only UI building blocks
│   ├── theme.py                # Design tokens + global CSS injection
│   ├── sidebar.py              # Custom collapsible navigation drawer
│   ├── topbar.py               # Page header bar
│   ├── streak_widget.py        # "🔥 N" streak pill and Learning Streak dialog
│   ├── landing.py              # Public landing page (auth forms)
│   ├── cards.py                # metric_card, accent_card, empty_state, safety_note
│   ├── chatbot_launcher.py     # Floating Companion widget
│   └── page_components/        # page_header, section_header, list_row, confirm_action
│
├── backend/                    # Supabase-facing service layer
│   ├── auth.py                 # Sign-up/in, OAuth (PKCE), sessions, profile
│   ├── _pkce_bridge/index.html # Zero-height component carrying the OAuth PKCE verifier
│   ├── conversations.py        # Conversation/message/mood/activity CRUD
│   ├── streak.py               # Read-only streak computation
│   ├── supabase_client.py      # Anon-key (RLS-scoped) client
│   ├── supabase_admin_client.py# Service-role client (admin-only)
│   ├── admin_auth.py           # Independent admin login system
│   ├── admin_data.py           # Admin aggregate queries
│   ├── audit_log.py            # Admin action logging
│   ├── safety_log.py           # Safety-event writer (no message content)
│   ├── logging_config.py       # Shared logger setup
│   └── openrouter_client.py    # Low-level OpenRouter HTTP client
│
├── chatbot/                    # The AI conversation pipeline
│   ├── safety.py               # Deterministic input/output safety screening
│   ├── mood_analyzer.py        # Non-clinical mood/sentiment classification
│   ├── system_prompt.py        # Companion and Navigator system prompts
│   ├── tools.py                # Allowlisted, read-only tool registry
│   └── response_generator.py   # Orchestrates a single chat turn
│
├── admin/                      # Isolated administrator panel
│   ├── login.py
│   ├── shell.py
│   ├── theme.py
│   └── views.py
│
├── content/                    # Static, editable factual content
│   ├── government_services.py
│   ├── crisis_resources.py     # Populated only with verified sources
│   └── explore_projects.py     # Explore project names, descriptions, URLs
│
├── assets/
│   ├── sahay_icon.svg          # Sahay AI logo
│   ├── fonts/                  # DejaVu fonts (and licence) used for report export
│   └── projects/               # Explore project screenshots
│       ├── learnmate_ai.jpg
│       ├── learnmate_analytics_ai.jpg
│       └── cybershield_ai.jpg
│
├── exports/                    # Report generation
│   ├── _shared.py              # Report data shaping (library-independent)
│   ├── pdf.py
│   └── docx.py
│
├── database/migrations/        # Versioned SQL migrations 001–013 (Supabase/Postgres) + README
└── utils/                      # Formatting and validation helpers
```

> An earlier version of this README listed a mock-backed `tests/` directory. It is not present in the repository snapshot this README was written against, so it is not shown above.

---

## Application Screenshots

> 📸 **Screenshots have not been added yet.** The repository does not currently contain Sahay AI interface screenshots (only the logo and the three Explore project images in `assets/projects/`, which belong to other projects).

To add them:

1. Save images under a new folder such as `docs/screenshots/` (for example `overview.png`, `companion.png`, `explore.png`).
2. Reference them with relative paths, for example `![Overview](docs/screenshots/overview.png)`.
3. Prefer images captured in Demo Mode so that no personal data appears.

---

## Streamlit App-Shell Configuration

`.streamlit/config.toml` sets two Streamlit client options:

```toml
[client]
showSidebarNavigation = false
toolbarMode = "minimal"
```

- **`showSidebarNavigation = false`** disables the native sidebar page list Streamlit would otherwise auto-generate from the `pages/` directory — since Sahay AI has its own custom navigation (see [Application Navigation](#application-navigation)), that native list is not used.
- **`toolbarMode = "minimal"`** reduces Streamlit's built-in header toolbar (menu, deploy/share controls).

This configuration only affects Streamlit's own default chrome. It has no effect on, and cannot remove, any chrome added by a hosting provider around the app itself (for example, a platform-level "manage app" control on Streamlit Community Cloud) — that lives outside the application and is not something this project can control.

---

## Installation & Setup

### Prerequisites
- Python 3.10+
- A Supabase project (optional — the app runs without one, in Demo Mode only)
- An OpenRouter API key (optional — without one, the Companion shows a placeholder reply instead of a generated one)

### Setup

```bash
# 1. Clone the repository
git clone <repository-url>
cd sahay-ai

# 2. Create and activate a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure secrets (optional — the app runs fully in Demo Mode without this)
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# then edit .streamlit/secrets.toml with your own values

# 5. Run the app
streamlit run streamlit_app.py
```

To run outside Streamlit's secrets mechanism, you can instead copy `.env.example` to `.env` and fill it in. `config.py` reads environment variables first and falls back to Streamlit secrets. Neither `.env` nor `.streamlit/secrets.toml` should ever be committed.

`requirements.txt` installs `streamlit`, `python-dotenv`, `supabase`, `requests`, `fpdf2`, `python-docx`, and `bcrypt`. The Explore feature adds no dependencies.

---

## Environment Variables

All values are read from `.streamlit/secrets.toml` (local), a `.env` file, process environment variables, or your host's secrets manager, and every one is optional — the app runs with none of them configured, in Demo Mode.

| Variable | Purpose | Default |
|---|---|---|
| `APP_NAME` | Application display name | `Sahay AI` |
| `COMPANION_NAME` | Name of the AI companion | `Sahay` |
| `APP_ENV` | Environment label (`development` / `production`) | `development` |
| `SUPABASE_URL` | Supabase project URL (student auth, data, and admin) | — |
| `SUPABASE_ANON_KEY` | Supabase anon key; used for RLS-scoped student access | — |
| `SUPABASE_SERVICE_ROLE_KEY` | Service-role key, **admin panel and safety-event logging only** — never expose to the browser or commit it | — |
| `GOOGLE_OAUTH_CLIENT_ID` | Enables the optional "Continue with Google" sign-in | — |
| `GOOGLE_OAUTH_REDIRECT_URL` | OAuth redirect URL for Google sign-in | — |
| `OPENROUTER_API_KEY` | Enables AI-generated Companion replies | — |
| `OPENROUTER_BASE_URL` | OpenRouter API base URL | `https://openrouter.ai/api/v1` |
| `OPENROUTER_MODEL` | Model used for replies and mood classification | `openai/gpt-4o-mini` |

Example `.streamlit/secrets.toml` (placeholders only — use your own values):

```toml
APP_NAME = "Sahay AI"
COMPANION_NAME = "Sahay"
APP_ENV = "development"

# Supabase Auth + user data
SUPABASE_URL = "your_value"
SUPABASE_ANON_KEY = "your_value"

# Google OAuth (optional "Continue with Google")
GOOGLE_OAUTH_CLIENT_ID = "your_value"
GOOGLE_OAUTH_REDIRECT_URL = "your_value"

# AI engine (OpenRouter)
OPENROUTER_API_KEY = "your_value"
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
OPENROUTER_MODEL = "openai/gpt-4o-mini"

# Admin panel only — service-role key, NEVER expose to the browser or commit it
SUPABASE_SERVICE_ROLE_KEY = "your_value"
```

---

## Database Setup

Sahay AI's persisted data (conversations, messages, mood events, wellness activity logs, profiles, feedback, safety events, and admin accounts) lives in a Supabase Postgres project, defined by 13 versioned SQL migrations in `database/migrations/`. If you're connecting a real Supabase project, apply these in order (`001_initial_schema.sql` through `013_safety_events.sql`) via the Supabase SQL editor before first use. Row Level Security policies (`002`, `008`) are part of this migration set and enforce that each signed-in user can only read or write their own rows.

No database is required to explore the app in Demo Mode.

<details>
<summary><strong>Migration list</strong></summary>
<br>

The migrations README describes each file as idempotent (safe to re-run) and recommends applying them in order via the Supabase SQL editor or `supabase db push`.

| # | File | Contents |
|---|---|---|
| 001 | `001_initial_schema.sql` | `profiles`, `audit_logs` |
| 002 | `002_rls_policies.sql` | RLS for `profiles` and `audit_logs` |
| 003 | `003_role_protection.sql` | Role self-escalation protection trigger |
| 004 | `004_conversations.sql` | `conversations` |
| 005 | `005_messages.sql` | `messages` |
| 006 | `006_mood_events.sql` | `mood_events` |
| 007 | `007_wellness_activity_logs.sql` | `wellness_activity_logs` |
| 008 | `008_rls_policies.sql` | RLS for the four tables above, owner-scoped only |
| 009 | `009_indexes.sql` | Query-pattern indexes |
| 010 | `010_wellness_scales.sql` | Adds nullable 1–5 `stress_level`, `energy_level`, `sleep_quality` to `mood_events` |
| 011 | `011_admin_users.sql` | `admin_users` (bcrypt hash, no relation to `auth.users`, service-role only) |
| 012 | `012_feedback.sql` | `feedback` (owner-scoped RLS, rating + optional message) |
| 013 | `013_safety_events.sql` | `safety_events` (service-role only; non-`allow` outcomes only, never message content) |

The activity catalogue is static content in `pages/relaxation.py`, not a database table.

</details>

---

## Authentication & Demo Mode

Sahay AI supports two ways to use the app:

- **Signed in** — via email/password or Google, through Supabase Auth. Signed-in users get real, private, persisted data: saved conversations, mood history, wellness activity logs, and a profile, all scoped to that user by Supabase Row Level Security.
- **Demo Mode** — a no-account preview accessible directly from the landing page. Demo Mode never calls Supabase: the Companion chat, mood check-ins, and activity completions all live only in the browser session and are lost when the session ends.

Authentication is checked once, centrally, in `streamlit_app.py`. The UI routing flag in session state is not the security boundary — `backend.auth.get_current_user()` re-validates the session against Supabase on every run, and a real signed-in user always takes precedence over a stale Demo Mode flag.

Email/password users can request a password-reset email. Google sign-in uses Supabase's PKCE flow: the code verifier is kept in the user's own browser (a short-lived cookie plus a `localStorage` copy handed back through the small `backend/_pkce_bridge` component) so the callback can complete after the redirect from Google.

The **Admin Panel** is a third, completely separate system — see [Admin Panel](#admin-panel).

---

## Reports & Data Export

The Reports page builds a **Wellness Reflection Report** summarizing recent activity — conversation counts, mood check-ins, and completed activities — over a period you choose (7, 14, or 30 days). It is available as a **PDF** (via fpdf2) or **DOCX** (via python-docx) download.

- **Signed-in users** get a real report built from their actual persisted data, always bounded to the selected period — never an unlimited history export.
- **Demo Mode** generates a clearly-labeled *sample* report from the current session's chat only; nothing is read from or written to Supabase.

---

## Privacy & Safety

Sahay AI is built around a few explicit principles, reflected directly in the app:

- **Data isolation** — every signed-in user's data is scoped to that user via Supabase Row Level Security, enforced at the database level.
- **User-controlled deletion** — the Privacy page lets a signed-in user permanently delete all saved conversations or all mood history, each behind an explicit confirm/cancel step.
- **Transparent data handling** — the Privacy page plainly explains what is and isn't stored, and why mood signals are kept.
- **No fabricated safety information** — the crisis-resources section only ever displays verified, explicitly added entries; if none are populated yet, it says so honestly rather than showing a placeholder. `content/crisis_resources.py` is currently empty by design.
- **A distinct urgent-support tier** — the Human Help page visually separates "someone to talk to" from "immediate danger" guidance.
- **Independent safety screening** — chat safety checks run as fixed, deterministic logic outside the language model.
- **No message content in safety logs** — safety events record only the user, a category, and an action.
- **Least-privilege database access** — student pages use the anon-key client under RLS; the service-role key is confined to admin and safety-logging code and must never be exposed to the browser.

Sahay AI does **not** claim to be fully secure, fully anonymous, or medically safe, and has not undergone an independent third-party security audit or any formal compliance certification (e.g. HIPAA, GDPR). It relies on Supabase's authentication and Row Level Security for data protection.

---

## Admin Panel

Administrators reach a separate dashboard via a `?admin=1` URL parameter — it is **never** linked from student-facing navigation. The admin system:

- authenticates independently of Supabase Auth, via a dedicated `admin_users` table and bcrypt password hashing (`backend/admin_auth.py`);
- has its own session state, entirely isolated from any student session;
- provides a dashboard, user list, feedback review, safety-event log, and system view (`admin/views.py`), plus a Database view;
- has no code path reachable from a student account, and the floating Companion widget is never rendered inside it.

The Announcements, Notifications, Analytics, and Export sections appear in the admin sidebar but are not implemented: they show a "not available" notice, and nothing is stored or sent from them. The usage, mood, language, and wellness-activity charts currently live on the Dashboard tab.

There is no public admin sign-up flow. The first admin account must be created directly in the database. The `admin_users` table has the columns `id`, `email` (unique), `password_hash` (bcrypt), `display_name`, `is_active`, `created_at`, and `last_login_at`, and sign-in verifies the password with `bcrypt.checkpw`. A step-by-step procedure is not included in this repository: the comment in `011_admin_users.sql` refers to a README section named "Creating the first admin account", which does not exist in this README or in `database/migrations/README.md`.

---

## Application Usage

1. **Open the app.** On the landing page, sign in (email/password or Google), create an account, or choose **Demo Mode** to try it without one.
2. **Start from Overview.** It shows a snapshot of your activity and a quick way into the Companion.
3. **Talk to Sahay.** Use **Sahay Companion** for full conversations, or the floating chat button on any page for a quick, session-only chat.
4. **Check in.** Log a mood (with optional stress, energy, and sleep ratings) in **Mood Check-in**, then review trends in **Mood History** and the **Wellness Dashboard**.
5. **Try an activity or guide.** **Relaxation** has eight guided activities; **Resources** has ten practical guides.
6. **Find real support.** **Government Services** explains relevant programs, and **Human Help** points to people to talk to and urgent-support guidance.
7. **Explore other projects.** Open **Explore** (under Discover) to browse the three separate projects and open any of them in a new tab.
8. **Manage your account.** **Reports** exports your summary, **Profile** sets your name and preferred language, **Privacy** lets you delete saved data, and **Settings** controls dark mode, the AI Chatbot visibility, and feedback.
9. **Keep an eye on your streak.** The "🔥 N" pill in the page header opens the Learning Streak dialog (signed-in users only).

The sidebar also contains a **Notifications** panel. It currently shows an empty state, because no notification data source exists in this build.

---

## Deployment

Sahay AI is a standard Streamlit application and can run on any Streamlit-compatible host, with the entry point `streamlit_app.py`. The configuration files indicate Streamlit Community Cloud as a target: the secrets template says to paste its values into that platform's secrets manager, and the app-shell notes mention its "manage app" control.

Deployment checklist:

- Install the dependencies from `requirements.txt` (Python 3.10+).
- Provide configuration through your host's secrets manager or environment variables (see [Environment Variables](#environment-variables)). Never commit `.env` or `.streamlit/secrets.toml`.
- If using Supabase, apply migrations `001`–`013` in order first (see [Database Setup](#database-setup)).
- For Google sign-in, set `GOOGLE_OAUTH_CLIENT_ID` and `GOOGLE_OAUTH_REDIRECT_URL` to match your deployed URL.
- For the admin panel, provide `SUPABASE_SERVICE_ROLE_KEY` server-side only.
- Keep `.streamlit/config.toml` in place so Streamlit's native page navigation stays hidden (see [Streamlit App-Shell Configuration](#streamlit-app-shell-configuration)).
- To add or edit Explore projects, change `content/explore_projects.py` and the matching image in `assets/projects/`.

With no configuration at all, the app still starts and runs in Demo Mode.

---

## Current Project Status

Sahay AI's frontend has gone through a staged, LearnMate-inspired visual redesign, implemented and reviewed in phases. As of the previous README revision, the status was:

| Area | Status |
|---|---|
| Design system (theme, tokens) | Implemented |
| Landing page | Implemented |
| User dashboard shell (sidebar, topbar) | Implemented |
| Floating Companion widget | Implemented |
| All non-Companion user pages | Implemented |
| Sahay Companion page redesign | **Implemented, pending final review/approval** |
| Streamlit app-shell chrome cleanup | Implemented |
| Explore – project showcase | Implemented (added after the previous status table) |

The Companion page's visual redesign has been implemented in the codebase but had not yet received final explicit sign-off at the time of the previous README — it should not be read as a fully closed-out, approved milestone the way the other listed items are. Core functionality (authentication, conversation persistence, AI pipeline, safety screening, database operations) is implemented and unaffected by this distinction, which concerns presentation/UI review status only.

---

## Limitations and Responsible Use

Sahay AI is a **student support and guidance companion**. It is **not** a therapist, psychologist, psychiatrist, doctor, or diagnostic system, and it does not diagnose, treat, or prescribe. Mood signals are application-level, non-clinical indicators, never a medical assessment.

- It does not replace professional medical, psychological, or emergency care.
- If you or someone you know is in immediate danger, contact local emergency services right away. Sahay AI does not attempt to handle emergencies itself.
- The crisis-resources list is intentionally empty until verified sources are added. Until then, the app says so rather than showing unverified contacts.
- AI replies depend on a third-party model via OpenRouter and may be imperfect. Deterministic safety screening reduces risk but cannot guarantee that every harmful input or output is caught.
- Without `OPENROUTER_API_KEY`, the Companion shows a placeholder message instead of an AI reply.
- In Demo Mode nothing is persisted, and reports are samples built from the current session only.
- The app has not had an independent security audit or any formal compliance certification (e.g. HIPAA, GDPR).
- Several admin sections (Announcements, Notifications, Analytics, Export) are not implemented.
- The projects shown in Explore are separate applications with their own features, data handling, and terms. Sahay AI's privacy and safety descriptions do not apply to them.

---

## Potential Future Work

The following are **not implemented** — they are ideas noted for possible future consideration, not existing functionality:

- Expanding the verified crisis-resources list (currently intentionally empty pending verified sources)
- Additional relaxation activities
- Broader analytics for the admin dashboard
- Automated end-to-end test coverage (earlier documentation referred to a mock-backed test suite; it is not part of this repository snapshot)
- Admin Announcements, Notifications, and Export, which have placeholders in the admin sidebar but no backend
- An additional "Insight" agent: the agent registry in `chatbot/response_generator.py` has a commented-out extension point for one, but no implementation

---

## Acknowledgements and Credits

- Built for the **Edunet Foundation × IBM SkillsBuild** "AI for Non-Technical Students" internship, problem statement: *Mental Health Companion Chatbot*.
- Visual design and several UI patterns were adapted from the author's LearnMate AI project (see [Explore](#explore--discover-other-projects)); branding, copy, and colours are original to Sahay AI.
- Built with [Streamlit](https://streamlit.io/), [Supabase](https://supabase.com/), [OpenRouter](https://openrouter.ai/), [fpdf2](https://github.com/py-pdf/fpdf2), [python-docx](https://python-docx.readthedocs.io/), and bcrypt.
- The DejaVu fonts bundled in `assets/fonts/` are distributed under their own licence (`DejaVu-LICENSE.txt`).

---

Sahay AI is a student wellness support tool, not a medical device or licensed healthcare service. It does not diagnose, treat, or prescribe, and it is not a substitute for professional medical, psychological, or emergency care. If you or someone you know is in immediate danger, please contact local emergency services right away.
