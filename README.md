<div align="center">

# ⚡ OmniPitch AI

### Real-Time Startup Pitch Deck & Cloud Architecture Synthesizer

*Turn any raw business concept or technical product idea into an interactive, 5-card Retro-Brutalist Bento pitch deck—complete with live financial simulations, Mermaid.js system blueprints, VC Q&A prep, cold outreach, and PDF export in under 5 seconds.*

<p>
  <a href="http://omnipitch-app-env.eba-ymczziep.ap-south-1.elasticbeanstalk.com/">
    <img src="https://img.shields.io/badge/Live%20Demo-AWS%20Elastic%20Beanstalk-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white" alt="Live Demo on AWS" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-2563EB?style=for-the-badge" alt="MIT License" />
  </a>
  <a href="https://python.org">
    <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.11+" />
  </a>
  <a href="https://fastapi.tiangolo.com">
    <img src="https://img.shields.io/badge/FastAPI-0.109%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  </a>
  <a href="Dockerfile">
    <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker Ready" />
  </a>
  <a href="backend/llm_service.py">
    <img src="https://img.shields.io/badge/LLM-Groq%20%7C%20OpenAI%20%7C%20Zero--Key%20Demo-7C3AED?style=for-the-badge" alt="Groq, OpenAI, and Demo Mode" />
  </a>
</p>

<p>
  <a href="http://omnipitch-app-env.eba-ymczziep.ap-south-1.elasticbeanstalk.com/"><strong>🌐 Live App</strong></a> •
  <a href="#-visual-tour"><strong>📸 Screenshots</strong></a> •
  <a href="#-bento-workspace--features"><strong>✨ Features</strong></a> •
  <a href="#-system-architecture"><strong>🏗️ Architecture</strong></a> •
  <a href="#-quick-start"><strong>🚀 Quick Start</strong></a> •
  <a href="#-api-reference"><strong>🔌 API</strong></a> •
  <a href="#-cloud-deployment"><strong>☁️ AWS Deploy</strong></a>
</p>

<br />

<img src="screenshots/01_homepage.png" alt="OmniPitch AI Retro Bento Dashboard Homepage" width="92%" />

</div>

---

## 🌟 Executive Overview

Founders, technical product managers, and engineers spend hours translating raw ideas into cohesive investor narratives, market sizing tables, financial models, and cloud diagrams.

**OmniPitch AI** compresses that workflow into a single real-time stream. Powered by an asynchronous **FastAPI** backend and **Server-Sent Events (`text/event-stream`)**, it compiles a live, editable **5-card Bento workspace** straight into the browser—backed by **Groq** (`llama-3.3-70b-versatile`), **OpenAI** (`gpt-4o-mini`), or a built-in **Zero-Key Domain Engine** across 9 industry verticals.

| ⚡ Under 5s Streaming | 🎨 3 Retro-Brutalist Themes | 📈 Live What-If Modeling | 🔒 Backend Key Isolation |
| :--- | :--- | :--- | :--- |
| Slide-by-slide SSE delivery with zero full-page spinner waits. | Switch instantly between **Retro Paper**, **Cyber Dark**, and **Neon Bento**. | Interactive **ARPU** & **Growth Speed** sliders update Chart.js projections live. | API keys stay strictly on the FastAPI server via `.env`—never in browser JS. |

---

## 📸 Visual Tour

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="screenshots/02_executive_summary_market.png" alt="Executive Summary and Market Quadrant" />
      <p align="center"><strong>Cards 01 &amp; 02 — Executive Summary &amp; Market Matrix</strong><br /><sub>Inline-editable tagline, Problem/Solution split, terminal preview, TAM, personas &amp; 2×2 quadrant.</sub></p>
    </td>
    <td width="50%" valign="top">
      <img src="screenshots/03_techstack_financials.png" alt="Tech Stack Matrix and Chart.js Financials" />
      <p align="center"><strong>Cards 03 &amp; 04 — Tech Stack &amp; Financial Simulator</strong><br /><sub>Tailored stack badge grid, retro Seed Cost receipt, ARPU/growth sliders &amp; dual-axis Chart.js curve.</sub></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="screenshots/04_architecture_gtm.png" alt="Mermaid Architecture Diagram and GTM Roadmap" />
      <p align="center"><strong>Card 05 — Cloud Architecture &amp; GTM Milestones</strong><br /><sub>Live Mermaid.js system flowchart, phased 12-month launch timeline &amp; seed CTA banner.</sub></p>
    </td>
    <td width="50%" valign="top">
      <img src="screenshots/01_homepage.png" alt="Prompt Canvas and Preset Pills" />
      <p align="center"><strong>Command Canvas — Prompt &amp; Quick Presets</strong><br /><sub>Instant launch with curated presets, theme switcher, Audio Pitch, VC Q&amp;A, Cold Email &amp; PDF export.</sub></p>
    </td>
  </tr>
</table>

<details>
  <summary><strong>🖼️ View Full-Page 5-Card Bento Deck Output</strong></summary>
  <br />
  <div align="center">
    <img src="screenshots/05_full_deck_overview.png" alt="Complete 5-Card Bento Deck Overview" width="90%" />
  </div>
</details>

---

## ✨ Bento Workspace & Features

### 🍱 The 5-Card Interactive Bento Grid

| Card | Title | What It Synthesizes &amp; Renders |
| :---: | :--- | :--- |
| **01** | `SIMPLE AND POWERFUL` | Live-editable startup tagline (`contenteditable`), Python SDK terminal snippet preview, and editable **Problem / Solution** split cards. |
| **02** | `FULL FEATURED` | Editable **Global TAM** stat pill, validation checklist, 2 domain-specific **User Personas**, an interactive **2×2 Competitive Quadrant** (*Leaders*, *Specialists*, *Legacy*, *Commodity SaaS*), and strategic moats. |
| **03** | `SPEAKS YOUR LANGUAGE` | Tailored **Tech Stack Badge Grid** and component pills extracted dynamically for your architecture. |
| **04** | `FREE & SCALABLE` | Revenue driver summary, retro **Seed Cost Receipt**, dual-axis **Chart.js** 3-year revenue/user projection chart, and live **ARPU (`0.5x–3.0x`)** + **Growth (`0.5x–2.5x`)** sliders. |
| **05** | `INTEGRATED ARCHITECTURE` | Full-width **Mermaid.js** cloud system flowchart paired with a 3-phase **Go-To-Market** execution roadmap and seed call-to-action banner. |

### 🧰 Founder Toolkit & Workspace Engine

- **🔄 Per-Card Re-Synthesis:** Refresh any single Bento card (`slide_1`–`slide_5`) via `/api/regenerate-card` without overwriting the rest of your deck.
- **🎧 Audio Elevator Pitch:** Reads your tagline, problem, solution, and call-to-action aloud in ~30 seconds via the browser **Web Speech Synthesis API**.
- **🏢 Mock VC Q&A Interview:** Opens a modal with 3 tough investor questions and strategic founder answers tailored to your startup idea.
- **📧 Investor Cold Email Builder:** Drafts a structured Seed Round outreach subject + email body with one-click clipboard copy.
- **🎨 Multi-Theme Engine:** Instant switching across `📜 Retro Paper`, `🌙 Cyber Dark`, and `⚡ Neon Bento` palettes with Retro-Brutalist offset borders and dotted canvas grids.
- **🕒 Local History & JSON Portability:** Automatically saves up to 10 recent decks in `localStorage`, with full `.json` **Export** and **Import** support.
- **📄 One-Click Landscape PDF Export:** Exports the entire Bento board to A4 landscape PDF via `html2pdf.js` (with `window.print()` fallback).
- **🛡️ Zero-Key Fallback Across 9 Verticals:** When no external API key is configured (or if an upstream call fails), `generate_mock_deck()` deterministically generates domain-tailored decks across **Smart AgriTech**, **Cybersecurity / DevSecOps**, **Drone MedTech**, **HR Video AI**, **FinTech**, **MedTech**, **EdTech**, **PropTech**, and **Generic AI SaaS**.

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    U["Browser UI<br/>(HTML5 · CSS3 · ES6+ JS)"] -->|GET /api/stream-deck| API["FastAPI Server<br/>(GZip · CORS · StaticFiles)"]
    U -->|GET /api/vc-qa<br/>GET /api/cold-email<br/>GET /api/regenerate-card| API

    subgraph Backend ["FastAPI Backend (Port 8000)"]
        API --> CFG["Config & Secrets<br/>(backend/.env)"]
        API --> LLM["LLM & SSE Service<br/>(llm_service.py)"]
        LLM -->|gsk_* Key| GROQ["Groq API<br/>(llama-3.3-70b-versatile)"]
        LLM -->|sk-* Key| OAI["OpenAI API<br/>(gpt-4o-mini)"]
        LLM -->|No Key / Fallback| MOCK["9-Domain Seeded<br/>Mock Engine"]
    end

    API -->|SSE text/event-stream<br/>slide_1 ... slide_5| U
    U --> VIZ["Client Visualizers<br/>Chart.js · Mermaid.js · html2pdf.js"]
```

### Tech Stack

| Layer | Technologies | Role |
| :--- | :--- | :--- |
| **Frontend** | HTML5, CSS3 (`styles.css`), Vanilla JS (`app.js`) | Zero-bundler Retro-Brutalist Bento UI, SSE `EventSource` client, inline editing, theme switching, `localStorage` history |
| **Visualizations &amp; Export** | Chart.js, Mermaid.js v10, `html2pdf.js` v0.10.1, Web Speech API | Dual-axis financial curves, live architecture flowcharts, A4 landscape PDF export, audio elevator pitch |
| **Backend** | Python 3.11+, FastAPI, Uvicorn, Pydantic, `python-dotenv` | Async SSE streaming, REST endpoints, GZip compression, static frontend serving |
| **AI &amp; Fallback** | `openai` Async SDK (`Groq` &amp; `OpenAI`), MD5-seeded domain templates | Role-Task-Constraint (RTC) JSON synthesis with deterministic offline/zero-key fallback |
| **Containers &amp; Cloud** | Docker (`python:3.11-slim`), Docker Compose, AWS Elastic Beanstalk, AWS App Runner | Single-container deployment serving both UI and API on port `8000` |

---

## 📁 Repository Structure

```text
omnipitch-ai/
├── backend/
│   ├── main.py                  # FastAPI server, middleware, API routes & static mounting
│   ├── llm_service.py           # SSE generator, RTC prompt, Groq/OpenAI & 9-domain fallback
│   ├── config.py                # Environment & settings loader (python-dotenv)
│   ├── requirements.txt         # Python dependencies
│   └── .env.example             # Environment variable template
├── frontend/
│   ├── index.html               # Bento dashboard layout, presets & modals
│   ├── app.js                   # SSE parser, Chart.js, Mermaid.js, sliders, audio & JSON I/O
│   └── styles.css               # Retro-Brutalist Bento CSS & 3 theme palettes
├── screenshots/                 # Live application captures
├── Dockerfile                   # Production python:3.11-slim container image
├── docker-compose.yml           # Local container orchestration
├── Dockerrun.aws.json           # AWS Elastic Beanstalk Docker configuration
├── Procfile                     # Process command for Elastic Beanstalk Python platform
├── apprunner.yaml               # AWS App Runner build & runtime specification
├── test_stream.py               # Async CLI test for SSE deck generation
├── AWS_BEANSTALK_GUIDE.md       # AWS Elastic Beanstalk deployment guide
├── AWS_DEPLOYMENT_GUIDE.md      # AWS App Runner & ECR deployment guide
├── CONCEPT_NOTE.md              # Project concept specification
├── PROJECT_REPORT.md            # Technical deliverable report
└── LICENSE                      # MIT License
```

---

## 🚀 Quick Start

### Option 1: Local Development (Python 3.11+)

1. **Clone the repository**
   ```bash
   git clone https://github.com/sachinn-alt/omnipitch-ai.git
   cd omnipitch-ai
   ```

2. **Create and activate a virtual environment**
   ```bash
   # Windows (PowerShell / CMD)
   python -m venv venv
   venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install backend dependencies**
   ```bash
   pip install -r backend/requirements.txt
   ```

4. **Configure environment variables *(optional — Demo Mode works with zero keys)***
   ```bash
   # macOS / Linux
   cp backend/.env.example backend/.env

   # Windows PowerShell
   Copy-Item backend/.env.example backend/.env
   ```
   Edit `backend/.env` with either a Groq (`gsk_...`) or OpenAI (`sk-...`) key:
   ```env
   # Groq API (Recommended for ultra-low latency)
   GROQ_API_KEY=gsk_your_groq_api_key_here
   LLM_MODEL=llama-3.3-70b-versatile

   # OR OpenAI API
   # OPENAI_API_KEY=sk-proj-your_openai_api_key_here
   # LLM_MODEL=gpt-4o-mini

   HOST=0.0.0.0
   PORT=8000
   MOCK_MODE_IF_NO_KEY=true
   ```

5. **Run the server**
   ```bash
   cd backend
   python main.py
   ```
   Open **`http://localhost:8000`** in your browser (or visit **`http://localhost:8000/docs`** for FastAPI's interactive Swagger UI).

6. **Verify the SSE stream *(optional)***
   ```bash
   python test_stream.py
   ```

---

### Option 2: Docker &amp; Docker Compose

```bash
# Run with Docker Compose (reads ./backend/.env)
docker-compose up --build
```

Or build and run the standalone container directly:

```bash
docker build -t omnipitch-ai .
docker run -d -p 8000:8000 -e GROQ_API_KEY="gsk_your_key" --name omnipitch omnipitch-ai
```

Then visit **`http://localhost:8000`**.

---

## ☁️ Cloud Deployment

OmniPitch AI ships with ready-to-use configurations for both **AWS Elastic Beanstalk** and **AWS App Runner**:

- **AWS Elastic Beanstalk** (`Dockerrun.aws.json` / `Procfile`): Deploy via ZIP upload or `eb cli` on Free Tier (`t2.micro` / `t3.micro`). See [`AWS_BEANSTALK_GUIDE.md`](AWS_BEANSTALK_GUIDE.md).
- **AWS App Runner** (`apprunner.yaml`): Connect GitHub or Amazon ECR on port `8000` with `GROQ_API_KEY` or `OPENAI_API_KEY` set in environment variables. See [`AWS_DEPLOYMENT_GUIDE.md`](AWS_DEPLOYMENT_GUIDE.md).

---

## 🔌 API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Serves the OmniPitch Bento Dashboard (`frontend/index.html`) |
| `GET` | `/api/health` | Returns service status, version, and active LLM provider |
| `GET` | `/api/stream-deck?idea={prompt}` | Streams 5 pitch deck slides in real time via SSE (`min_length=2`) |
| `GET` | `/api/regenerate-card?idea={prompt}&slide_key={key}` | Re-synthesizes a single slide (`slide_1`–`slide_5`) |
| `GET` | `/api/vc-qa?idea={prompt}` | Generates 3 VC interview questions and strategic answers |
| `GET` | `/api/cold-email?idea={prompt}&tagline=...` | Generates a structured investor cold outreach email |

<details>
  <summary><strong>📡 View Endpoint Payload &amp; SSE Event Examples</strong></summary>

#### `GET /api/health`
```json
{
  "status": "online",
  "service": "OmniPitch AI",
  "version": "1.0.0",
  "llm_provider": "Groq (llama-3.3-70b-versatile)",
  "security": "API keys secured on backend .env"
}
```

#### `GET /api/stream-deck?idea=Emergency%20Drone%20Fleet` (`text/event-stream`)
```text
data: {"type": "status", "message": "Synthesizing..."}

data: {"type": "slide", "key": "slide_1", "data": {"title": "Executive Summary & Vision", "tagline": "...", "problem": "...", "solution": "...", "value_prop": [...]}}

data: {"type": "slide", "key": "slide_2", "data": {"title": "Target Market & User Personas", "market_size": "...", "personas": [...], "differentiators": [...]}}

...

data: {"type": "done", "message": "Pitch deck synthesized successfully!"}
```

</details>

---

## 🧠 Prompt Engineering Strategy

OmniPitch AI uses a **Role-Task-Constraint (RTC)** system prompt in [`backend/llm_service.py`](backend/llm_service.py) to guarantee parseable structured JSON:

- **Role:** Silicon Valley Venture Capitalist, Product Architect, and Pitch Deck Designer.
- **Task:** Transform the user's idea into 5 distinct, domain-tailored slide objects (`slide_1` through `slide_5`) with personas, TAM estimates, financial arrays, Mermaid flowcharts, tech stacks, and GTM milestones.
- **Constraint:** Return raw valid JSON only (`response_format={"type": "json_object"}`), backed by markdown-fence stripping and automatic fallback to `generate_mock_deck()` if parsing or API calls fail.

For deeper architecture notes and project deliverables, see [`CONCEPT_NOTE.md`](CONCEPT_NOTE.md) and [`PROJECT_REPORT.md`](PROJECT_REPORT.md).

---

## 📄 License

Distributed under the **[MIT License](LICENSE)** — Copyright © 2026 OmniPitch AI.

<div align="center">
  <br />
  <sub>Built with ⚡ by the <strong>OmniPitch AI Team</strong></sub>
</div>
