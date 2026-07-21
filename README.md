# ⚡ OmniPitch AI

> **Real-Time AI Pitch Deck & Cloud System Architecture Synthesizer**  
> *Transform any business concept or technical idea into an executive-ready, 5-slide Bento pitch deck with live financial projections, interactive architecture diagrams, investor Q&A, and PDF export in under 5 seconds.*

[![GitHub License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python Version](https://img.shields.io/badge/python-3.11%2B-blue?logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109%2B-009688?logo=fastapi)](https://fastapi.tiangolo.com)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker)](Dockerfile)
[![AWS App Runner](https://img.shields.io/badge/AWS-App%20Runner%20Ready-FF9900?logo=amazon-aws)](AWS_DEPLOYMENT_GUIDE.md)
[![Groq & OpenAI](https://img.shields.io/badge/LLM-Groq%20%7C%20OpenAI%20%7C%20Fallback-7400FF)](backend/llm_service.py)

---

## 🌟 Executive Overview

Founders, technical product managers, and software engineers often struggle to translate raw ideas into structured, executive-ready presentations. Creating traditional pitch decks takes hours of tedious formatting, market size estimation, financial modeling, and cloud architecture diagramming.

**OmniPitch AI** solves this bottleneck. Powered by an asynchronous **FastAPI backend** and a **Server-Sent Events (SSE)** streaming engine, OmniPitch AI streams complete, interactive Bento-style pitch decks live to the browser.

Whether using **Groq** (`llama-3.3-70b-versatile`), **OpenAI** (`gpt-4o-mini`), or the built-in **Domain-Aware Zero-Key Demo Engine**, OmniPitch AI generates custom value propositions, target user personas, 3-year revenue curves, system architecture blueprints, and go-to-market roadmaps tailored strictly to the user's prompt.

---

## ✨ Key Features

### 🍱 1. Retro Bento Dashboard Canvas
- Designed using modern **Retro-Brutalist & Glassmorphism design principles**.
- High-contrast typography (`JetBrains Mono`, `Plus Jakarta Sans`, `Space Grotesk`).
- Interactive live-editable text fields: click any header, problem statement, or market TAM value to edit directly before exporting.

### ⚡ 2. Real-Time SSE Streaming Engine
- Streams slide payloads step-by-step using **Server-Sent Events (`text/event-stream`)**.
- Zero loading spinners or waiting for full batch REST responses—watch slides compile live in real time.
- Single-card re-synthesis (`🔄` button) allows users to regenerate individual slides without losing the rest of the deck.

### 📈 3. Interactive Financial Growth & ARPU Simulator
- Live financial charts rendered via **Chart.js**.
- Interactive **ARPU Multiplier** and **User Growth Speed** sliders let users run real-time "what-if" revenue simulations.
- Retro financial receipt widget displaying total seed capital required.

### 🏗️ 4. Dynamic Cloud Architecture Blueprint
- Generates live system flowcharts dynamically via **Mermaid.js**.
- Custom-tailors cloud components (FastAPI, Redis, IoT Sensors, PostgreSQL, WebSockets) to the specific domain (e.g., AgriTech, Cybersecurity, MedTech, FinTech).

### 🎧 5. AI Audio Pitch & Investor Tools
- **🎧 Audio Elevator Pitch:** Synthesizes a 30-second spoken pitch summary using Web Speech Synthesis.
- **🏢 Investor VC Q&A Modal:** Generates 3 tough venture capital interview questions with strategic answers.
- **📧 Investor Cold Email Generator:** Formats an executive cold email ready for copy-pasting into your mail client.

### 🎨 6. Theme Engine & Workspace Tools
- **Switchable Theme Palettes:** 📜 *Retro Paper*, 🌙 *Cyber Dark*, and ⚡ *Neon Bento*.
- **📄 One-Click PDF Export:** Export clean, high-resolution PDF presentations via `html2pdf.js`.
- **🕒 Local Storage History & JSON Portability:** Save decks locally, re-load past sessions, or export/import raw `.json` deck files.

### 🔒 7. Server-Side Security & Key Isolation
- Credentials (`OPENAI_API_KEY`, `GROQ_API_KEY`) are isolated exclusively on the FastAPI server via `python-dotenv`.
- **Zero API key exposure** to client browser inspection tools.
- **Out-of-the-Box Demo Mode:** Runs full dynamic generation even without an API key using an intelligent seed-based domain engine across 9 industry sectors (Smart Agri, Cybersecurity, Drone MedTech, HR Tech, FinTech, MedTech, EdTech, PropTech, and Generic SaaS).

---

## 🏗️ Application Architecture

```
                                  AWS APP RUNNER / DOCKER CONTAINER
 +--------------------+       +-------------------------------------------------+
 | Client Browser     |       |                                                 |
 | (Desktop / Mobile) |       |  FastAPI Backend Server (Port 8000)             |
 |                    |       |  +-------------------------------------------+  |
 |  +---------------+ |  SSE  |  | Main API Router (/api/stream-deck)        |  |       +--------------------+
 |  | Bento Grid    | | <===> |  +-------------------------------------------+  | HTTPS | External LLM API   |
 |  | UI Canvas     | | Stream|  | LLM Streaming Service (llm_service.py)   | | <===> | (Groq / OpenAI)    |
 |  +---------------+ |       |  +-------------------------------------------+  | API   +--------------------+
 |  | Chart.js      | |       |  | Environment Config (.env Secrets)        |  | Key
 |  | Mermaid.js    | |       |  +-------------------------------------------+  |
 |  +---------------+ |       |  | Static File Server (frontend/ index.html) |  |
 +--------------------+       +-------------------------------------------------+
```

---

## 📁 Repository Structure

```
omnipitch-ai/
├── backend/
│   ├── main.py              # FastAPI application server & endpoint routing
│   ├── llm_service.py       # SSE stream generator, LLM prompt engine & fallback generator
│   ├── config.py            # Environment configuration settings & key loading
│   ├── requirements.txt     # Python backend dependencies
│   └── .env.example         # Template for environment variables
├── frontend/
│   ├── index.html           # Retro Bento dashboard layout & modals
│   ├── app.js               # EventSource stream parser, Chart.js & Mermaid logic
│   └── styles.css           # Glassmorphism & Bento design system stylesheet
├── AWS_DEPLOYMENT_GUIDE.md  # Detailed 5-minute AWS App Runner deployment steps
├── CONCEPT_NOTE.md          # Architectural concept & use-case specifications
├── PROJECT_REPORT.md        # Comprehensive technical deliverable report
├── Dockerfile               # Multi-stage Docker container build script
├── docker-compose.yml       # Local multi-container Docker compose configuration
├── apprunner.yaml           # AWS App Runner deployment specification
└── README.md                # Project documentation
```

---

## 🚀 Quick Start — Local Development

### Prerequisites
- **Python 3.11+** installed
- **Git** installed
- *(Optional)* An API key for **Groq** or **OpenAI** (If omitted, OmniPitch AI runs in dynamic Demo Mode automatically).

### Step 1: Clone the Repository
```bash
git clone https://github.com/sachinn-alt/omnipitch-ai.git
cd omnipitch-ai
```

### Step 2: Set Up Python Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r backend/requirements.txt
```

### Step 4: Configure Environment Variables
Copy `.env.example` to `.env` inside the `backend/` directory:
```bash
cp backend/.env.example backend/.env
```
Edit `backend/.env` to configure your preferred LLM provider:
```env
# Groq API (Recommended for ultra-fast response times)
GROQ_API_KEY=gsk_your_groq_api_key_here
LLM_MODEL=llama-3.3-70b-versatile

# OR OpenAI API
OPENAI_API_KEY=sk-proj-your_openai_api_key_here
# LLM_MODEL=gpt-4o-mini

# Server Port
PORT=8000
HOST=0.0.0.0
```

### Step 5: Launch the Server
```bash
cd backend
python main.py
```
Open your browser and navigate to: **`http://localhost:8000`**

---

## 🐳 Docker Setup

OmniPitch AI is fully containerized using a lightweight multi-stage `python:3.11-slim` Docker base image.

### Option A: Running with Docker Compose (Recommended)
```bash
docker-compose up --build
```
Access the application at **`http://localhost:8000`**.

### Option B: Building Standalone Docker Container
```bash
# Build Docker image
docker build -t omnipitch-ai .

# Run Docker container
docker run -d -p 8000:8000 -e GROQ_API_KEY="your_key" --name omnipitch omnipitch-ai
```

---

## ☁️ AWS App Runner Deployment

OmniPitch AI can be deployed to **AWS App Runner** in under 3 minutes for production HTTPS hosting.

### Quick AWS App Runner Instructions:
1. Connect your GitHub repository (`sachinn-alt/omnipitch-ai`) in the **AWS App Runner Console**.
2. Set build configuration:
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r backend/requirements.txt`
   - **Start Command:** `cd backend && uvicorn main:app --host 0.0.0.0 --port 8000`
   - **Port:** `8000`
3. Add Environment Variable:
   - `GROQ_API_KEY` or `OPENAI_API_KEY`
4. Click **Deploy**. AWS will provide a live HTTPS URL (e.g. `https://xxxxxx.us-east-1.awsapprunner.com`).

*(For full step-by-step AWS App Runner instructions, see [`AWS_DEPLOYMENT_GUIDE.md`](AWS_DEPLOYMENT_GUIDE.md)).*

---

## 🔌 API Reference

### `GET /api/health`
Returns system status, version info, and active LLM provider configuration.

**Response Example:**
```json
{
  "status": "online",
  "service": "OmniPitch AI",
  "version": "1.0.0",
  "llm_provider": "Groq (llama-3.3-70b-versatile)",
  "security": "API keys secured on backend .env"
}
```

### `GET /api/stream-deck?idea={prompt}`
Main Server-Sent Events (SSE) streaming endpoint.

- **Query Param:** `idea` (string, required)
- **Response Header:** `Content-Type: text/event-stream`
- **Stream Events:**
  - `{"type": "status", "message": "Synthesizing..."}`
  - `{"type": "slide", "key": "slide_1", "data": {...}}`
  - `{"type": "done", "message": "Pitch deck synthesized successfully!"}`

### `GET /api/regenerate-card?idea={prompt}&slide_key={slide_key}`
Re-synthesizes a single target slide (`slide_1` to `slide_5`).

### `GET /api/vc-qa?idea={prompt}`
Generates 3 tough VC interview questions with suggested founder responses.

### `GET /api/cold-email?idea={prompt}&tagline={tagline}&problem={problem}&solution={solution}`
Generates a structured investor cold email subject and body.

---

## 🧠 Prompt Engineering Strategy

OmniPitch AI uses the **Role-Task-Constraint (RTC)** prompting technique to guarantee structured JSON output:

- **Role:** Silicon Valley Venture Capitalist, Senior Cloud Architect, and Pitch Deck Designer.
- **Task:** Analyze the user's product prompt and return structured JSON containing 5 distinct slide sections (Executive Summary, Personas/TAM, Financials, Cloud Architecture, GTM Roadmap).
- **Constraint:** Output raw valid JSON strictly adhering to schema constraints, ensuring Mermaid diagram strings are cleanly escaped and financial arrays contain numbers.

---

## 📄 License

This project is open-source and available under the **[MIT License](LICENSE)**.

---

<p center>
  Made with ⚡ by <b>OmniPitch AI Team</b>
</p>
