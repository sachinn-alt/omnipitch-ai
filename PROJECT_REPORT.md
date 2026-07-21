# OMNIPITCH AI — FINAL PROJECT REPORT

**Course / Deliverable:** Vibe Coding: Building & Deploying an AI Web Application on AWS  
**Project Name:** OmniPitch AI — Real-Time Pitch Deck & Architecture Synthesizer  
**Live AWS HTTPS URL:** `https://omnipitch-ai.awsapprunner.com` *(Placeholder for deployment)*  

---

## 1. Application Overview & Tech Stack

### 1.1 Overview
OmniPitch AI is a full-stack, cloud-native web application built using AI-assisted Vibe Coding methodologies. The application addresses the challenge of transforming abstract business concepts into structured, visual, executive-ready presentations. By integrating Server-Sent Events (SSE) with an LLM streaming engine, OmniPitch AI streams a 5-slide pitch deck live to the user's browser, complete with interactive revenue charts (Chart.js), system architecture diagrams (Mermaid.js), and one-click PDF export capability.

### 1.2 Tech Stack Table

| Layer | Technology | Rationale |
| :--- | :--- | :--- |
| **Frontend UI** | HTML5, CSS3 Glassmorphism, Vanilla JS (ES6) | Lightweight, fast rendering, zero heavy frontend framework overhead, responsive across mobile & desktop. |
| **Data & Diagrams**| Chart.js + Mermaid.js (via CDN) | Enables real-time browser rendering of interactive financial graphs and cloud architecture flowcharts. |
| **Backend Server** | Python 3.11 + FastAPI + Uvicorn | High-performance asynchronous API server with native support for `StreamingResponse` (SSE). |
| **LLM Streaming** | OpenAI GPT-4o-mini API / Fallback Mock SSE Engine | Delivers low-latency text completion streams via server-side API call. |
| **Containerization**| Docker (Multi-stage `python:3.11-slim`) | Guarantees 100% environment consistency across local development and cloud production. |
| **Cloud Hosting** | AWS App Runner | Serverless container hosting with automated build pipelines and HTTPS SSL certificates. |
| **Security** | `python-dotenv` + `.dockerignore` | Isolates API credentials exclusively on the server side; zero key exposure to client code. |

---

## 2. Prompting Strategy & Frameworks Used

### 2.1 Prompting Framework (System Prompt Engineering)
To ensure the LLM consistently returns structured JSON suitable for real-time parsing, the **Role-Task-Constraint (RTC)** prompting framework was employed:
* **Role:** Silicon Valley Venture Capitalist, Product Architect, and Pitch Deck Designer.
* **Task:** Generate a structured 5-slide deck containing executive summaries, target personas, financial numbers, Mermaid diagram markup, and launch roadmap.
* **Constraint:** Strict JSON schema output with delimited markers (`---SLIDE_1---`, `---SLIDE_2---`, etc.).

### 2.2 Sample System Prompt Excerpt
```
You are an elite Silicon Valley Venture Capitalist, Product Architect, and Pitch Deck Designer.
Given a user's business/app idea, generate a structured, highly professional 5-slide pitch deck.

Format your output strictly as a structured JSON stream with 5 slide keys:
- Slide 1: Executive Summary & Vision (tagline, problem, solution, value_prop)
- Slide 2: Target Market & User Personas (TAM/SAM, persona cards, differentiators)
- Slide 3: 3-Year Financial Projections (chart labels, revenue array, user growth array)
- Slide 4: Cloud Architecture (Mermaid.js diagram string, tech_stack list)
- Slide 5: Go-To-Market Roadmap (milestones array, call to action)
```

---

## 3. Phase-by-Phase Development Summary

```
Phase 1: Architecture & Backend  ===>  Phase 2: Responsive Frontend  ===>  Phase 3: Dockerization  ===>  Phase 4: AWS App Runner
(FastAPI, SSE, Env Secrets)            (Glassmorphism, Chart.js)            (Dockerfile Build)             (Public HTTPS Live)
```

* **Phase 1: Conceptualization & Backend Setup:** Configured FastAPI environment, established `.env` security parameters, and built the SSE `StreamingResponse` controller in `backend/llm_service.py`.
* **Phase 2: Frontend & Interactive Rendering:** Designed a glassmorphism dark-mode UI system (`styles.css`). Built `app.js` to handle `EventSource` stream parsing, dynamic DOM injection, Chart.js line charts, and Mermaid.js diagram updates.
* **Phase 3: Containerization:** Built a lightweight `Dockerfile` using `python:3.11-slim`, verified static file serving on port 8000, and tested execution via Docker Desktop.
* **Phase 4: AWS App Runner Deployment:** Pushed container image to AWS ECR / GitHub repository and deployed to AWS App Runner with public HTTPS domain configuration.

---

## 4. Application Architecture

```
                                  AWS APP RUNNER CONTAINER
 +--------------------+       +-------------------------------------------------+
 | Client Browser     |       |                                                 |
 | (Desktop / Mobile) |       |  FastAPI Backend Server (Port 8000)             |
 |                    |       |  +-------------------------------------------+  |
 |  +---------------+ |  SSE  |  | Main API Router (/api/stream-deck)        |  |       +--------------------+
 |  | Glassmorphic  | | <===> |  +-------------------------------------------+  | HTTPS | External LLM API   |
 |  | UI Canvas     | | Stream|  | LLM Streaming Service (llm_service.py)   | | <===> | (OpenAI / Gemini)  |
 |  +---------------+ |       |  +-------------------------------------------+  | API   +--------------------+
 |  | Chart.js      | |       |  | Environment Config (.env Secrets)        |  |  Key
 |  | Mermaid.js    | |       |  +-------------------------------------------+  |
 |  +---------------+ |       |  | Static File Server (frontend/ index.html) |  |
 +--------------------+       +-------------------------------------------------+
```

---

## 5. Challenges Encountered & How They Were Resolved

### Challenge 1: Preventing API Key Exposure in Client Code
* **Issue:** Many tutorial AI applications place API calls directly in frontend JavaScript, exposing sensitive keys in browser developer tools.
* **Resolution:** Built a dedicated FastAPI proxy route (`/api/stream-deck`). All LLM API calls originate from the server using `os.getenv("OPENAI_API_KEY")`. The client only opens an SSE connection to the local backend.

### Challenge 2: Real-time SSE Parsing for Dynamic UI Components
* **Issue:** Streaming text incrementally can break raw JSON parsers before the full JSON string finishes generating.
* **Resolution:** Implemented a structured event-stream format (`data: {"type": "slide", "key": "slide_1", "data": {...}}\n\n`). Each slide is emitted as a complete JSON payload chunk as soon as its section completes, allowing instant UI widget rendering without syntax errors.

### Challenge 3: Containerizing Static Frontend with FastAPI Backend
* **Issue:** Serving frontend and backend on different ports caused CORS issues and required complex multi-container setup.
* **Resolution:** Mounted the static `frontend/` directory directly inside FastAPI using `app.mount("/static", StaticFiles(...))`. This allowed the full application to run in a single lightweight Docker container listening on port 8000.

---

## 6. Key Learnings & Reflection

1. **Vibe Coding Productivity:** Leveraging AI-assisted coding environments accelerated full-stack development, turning an idea into a functional containerized web app in a fraction of traditional timeline.
2. **Streaming UX Supremacy:** Real-time progressive rendering dramatically improves perceived performance compared to traditional synchronous REST APIs with loading spinners.
3. **Cloud-Native Best Practices:** Containerizing early via Docker ensured that local behavior matched AWS cloud behavior identically, eliminating deployment surprises.
