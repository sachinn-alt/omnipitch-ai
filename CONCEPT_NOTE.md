# PROJECT CONCEPT NOTE

## 1. Project Title & Application Name
* **Application Name:** OmniPitch AI
* **Subtitle:** Real-Time AI Pitch Deck & System Architecture Synthesizer
* **Vibe Coding Focus:** AI-First Web Architecture, Server-Sent Events (SSE) Streaming, Interactive Data & Diagram Synthesis.

---

## 2. Problem Statement & Objective
Founders, product managers, and developers often struggle to turn raw business ideas or API concepts into structured, executive-ready presentations quickly. Traditional slide creation takes hours of manual formatting, market estimation, and diagramming. 

**Objective:** OmniPitch AI solves this bottleneck by turning a single text idea into an interactive 5-slide visual pitch deck in seconds. The application leverages real-time LLM streaming to progressively build slides, synthesize 3-year revenue charts via Chart.js, render live system architecture diagrams via Mermaid.js, and provide one-click PDF export.

---

## 3. Target User & Primary Use Cases
* **Target Users:** Startup Founders, Technical Product Managers, Hackathon Teams, Software Engineers pitching new features.
* **Primary Use Cases:**
  1. **Instant Pitch Deck Creation:** Rapidly generating 5-slide decks for seed funding, pitch competitions, or internal review.
  2. **Technical Architecture Visualization:** Automatically mapping cloud infrastructure components (FastAPI, Redis, DynamoDB, Docker) for technical stakeholders.
  3. **Financial Projections:** Interactive growth curves showing revenue vs. active users.

---

## 4. LLM Model & API Integration
* **Primary Model:** OpenAI GPT-4o-mini (or Anthropic Claude 3.5 Sonnet / Google Gemini 1.5).
* **Integration Strategy:** FastAPI backend manages secure outbound API streaming calls. Credentials (`OPENAI_API_KEY`) are isolated in backend `.env` environment variables and are never transmitted to client browsers.
* **Streaming Protocol:** Server-Sent Events (SSE) via FastAPI `StreamingResponse` emitting `text/event-stream`.

---

## 5. Key Application Features
1. **Real-Time SSE Streaming Canvas:** Live typewriter effect rendering text, value propositions, and personas as the model generates them.
2. **Dynamic Chart.js Financial Engine:** Live interactive chart visualization rendering 3-year growth and user adoption metrics.
3. **Live Mermaid.js Cloud Architecture Generator:** Renders system architecture flowcharts dynamically from LLM markup.
4. **Vibe Glassmorphism Interface & Theme Engine:** Dark mode design system with 3 switchable color palettes (*Indigo Cyber*, *Emerald Tech*, *Sunset Crimson*).
5. **One-Click PDF/Print Export:** Responsive stylesheet rules for immediate presentation generation.

---

## 6. Expected User Experience & Outcomes
* **Speed:** From idea prompt to complete 5-slide presentation in <5 seconds.
* **User Engagement:** Fluid micro-animations, glowing status indicators, zero page reloads, and responsive desktop/mobile optimization.
* **Production Value:** Complete containerized deployment on AWS App Runner with public HTTPS accessibility.
