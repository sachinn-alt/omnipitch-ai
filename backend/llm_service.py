import asyncio
import json
import logging
import random
import hashlib
from typing import AsyncGenerator
from config import settings

logger = logging.getLogger("omnipitch")

SYSTEM_PROMPT = """You are an elite Silicon Valley Venture Capitalist, Product Architect, and Pitch Deck Designer.
Given a user's business/app idea, generate a highly customized, unique 5-slide pitch deck presentation.
Ensure EVERY response is completely distinct, with unique persona names, domain-specific pain points, realistic market sizes, tailored financial projections, domain-appropriate architecture diagrams, and custom tech stacks tailored strictly to the user's specific concept.

You MUST format your output strictly as a single valid JSON object containing 5 keys: "slide_1", "slide_2", "slide_3", "slide_4", "slide_5".

JSON format structure:
{
  "slide_1": {
    "title": "Executive Summary & Vision",
    "tagline": "Short compelling tagline tailored to the specific business idea",
    "problem": "Detailed problem statement specific to this industry.",
    "solution": "Innovative AI-driven solution description tailored to this concept.",
    "value_prop": ["Domain-specific value point 1", "Domain-specific value point 2", "Domain-specific value point 3"]
  },
  "slide_2": {
    "title": "Target Market & User Personas",
    "market_size": "Realistic Market Size (e.g. $14.8B Global TAM)",
    "personas": [
      {"name": "Unique Name 1", "role": "Domain-Specific Role", "pain_point": "Specific frustration 1"},
      {"name": "Unique Name 2", "role": "Domain-Specific Role", "pain_point": "Specific frustration 2"}
    ],
    "differentiators": ["Domain-tailored competitive moat 1", "Domain-tailored competitive moat 2"]
  },
  "slide_3": {
    "title": "3-Year Financial & Growth Projections",
    "chart_type": "line",
    "labels": ["Y1 Q1", "Y1 Q3", "Y2 Q2", "Y2 Q4", "Y3 Q2", "Y3 Q4"],
    "revenue": [35000, 140000, 520000, 1400000, 3200000, 7500000],
    "users": [900, 4800, 21000, 64000, 160000, 380000],
    "key_driver": "Tailored revenue driver description.",
    "seed_cost": "$500K"
  },
  "slide_4": {
    "title": "Cloud Infrastructure & System Architecture",
    "mermaid_diagram": "graph TD\\n  Client[\\\"Web & Mobile Client\\\"] --> API[\\\"API Gateway\\\"]\\n  API --> Engine[\\\"Domain AI Engine\\\"]\\n  API --> DB[\\\"Distributed Cloud DB\\\"]",
    "tech_stack": ["Frontend: HTML5 / CSS", "Backend: FastAPI (Python 3.11)", "AI Engine: Groq Llama 3.3", "Database: Cloud PostgreSQL"]
  },
  "slide_5": {
    "title": "Go-To-Market Launch Strategy",
    "milestones": [
      {"phase": "Phase 1 (Months 1-3)", "goal": "Beta Launch & Initial Customer Validation"},
      {"phase": "Phase 2 (Months 4-7)", "goal": "Growth Marketing & Key Partnerships"},
      {"phase": "Phase 3 (Months 8-12)", "goal": "Enterprise SLA Rollout & Expansion"}
    ],
    "call_to_action": "Join our seed funding round to revolutionize this industry!"
  }
}
Return raw valid JSON ONLY. Do not wrap in markdown or add commentary.
"""

def generate_mock_deck(idea: str) -> dict:
    """
    Generates a highly dynamic, unique pitch deck tailored to the input idea.
    Uses topic detection and pseudo-random seed generation to ensure EVERY query produces unique content.
    """
    clean_idea = idea.strip() or "AI Smart Assistant"
    idea_lower = clean_idea.lower()

    # Create deterministic seed from string hash
    seed_val = int(hashlib.md5(clean_idea.encode('utf-8')).hexdigest(), 16) % (2**32)
    rng = random.Random(seed_val)

    # 1. Classify Domain Context
    if any(k in idea_lower for k in ["plant", "garden", "crop", "agri", "farm", "botan"]):
        domain = "smart_agri"
    elif any(k in idea_lower for k in ["sec", "vulnerab", "code", "devsec", "cyber", "hack", "shield"]):
        domain = "cybersecurity"
    elif any(k in idea_lower for k in ["drone", "emerg", "medical", "hospital", "deliver", "flight"]):
        domain = "drone_medtech"
    elif any(k in idea_lower for k in ["video", "resume", "portfolio", "hr", "recruit", "hiring", "job"]):
        domain = "hr_video_ai"
    elif any(k in idea_lower for k in ["pay", "bank", "crypto", "trade", "fin", "invest", "money"]):
        domain = "fintech"
    elif any(k in idea_lower for k in ["health", "doc", "patient", "clinic", "pharma", "care"]):
        domain = "medtech"
    elif any(k in idea_lower for k in ["learn", "school", "course", "ed", "tutor", "student"]):
        domain = "edtech"
    elif any(k in idea_lower for k in ["estate", "home", "rent", "prop", "build"]):
        domain = "proptech"
    else:
        domain = "generic_ai"

    # 2. Domain Data Templates & Variation Generators
    templates = {
        "smart_agri": {
            "market_range": (8.5, 24.0),
            "personas": [
                [("Dr. Elena Rostova", "Botany Researcher"), ("Marcus Vance", "Commercial Greenhouse Mgr"), ("Sofia Chen", "Urban Plant Hobbyist")],
                [("Liam O'Connor", "Agronomy Director"), ("Hannah Abbott", "Organic Farm Operator"), ("Devon Miller", "Botanical Garden Curator")]
            ],
            "pain_points": [
                "Early disease signs in crops go undetected until widespread crop loss occurs.",
                "Soil nutrient balancing relies on slow manual lab soil testing taking days.",
                "Hobby growers struggle with improper watering schedules leading to plant mortality."
            ],
            "solutions": f"Autonomous AI Computer Vision & Sensor Fusion network designed specifically for {clean_idea}.",
            "tech": ["Computer Vision (YOLOv8)", "IoT Soil Sensors", "FastAPI Core", "Time-Series Cloud DB", "Mobile PWA App"],
            "diagram": "graph TD\n  Sensors[\"IoT Soil & Climate Sensors\"] --> Edge[\"Edge AI Gateway\"]\n  Edge --> API[\"FastAPI Processing Hub\"]\n  API --> Model[\"Plant Pathology AI Engine\"]\n  API --> Dashboard[\"Gardener Analytics PWA\"]",
            "drivers": ["Subscription SaaS ($19/mo) + Sensor Hardware Bundles", "Enterprise Farm Licensing ($899/mo)"],
            "cta": f"Ready to transform plant care with {clean_idea}? Join our Series Seed round!"
        },
        "cybersecurity": {
            "market_range": (35.0, 110.0),
            "personas": [
                [("Vikram Patel", "CISO"), ("Samantha Reed", "DevSecOps Lead"), ("Kai Tanaka", "Senior Security Engineer")],
                [("David Krol", "Head of Cloud Security"), ("Aria Thorne", "Principal Devops Engineer"), ("Jordan Blake", "Compliance Director")]
            ],
            "pain_points": [
                "Zero-day vulnerabilities pass through traditional static linters undetected in CI pipelines.",
                "Security teams spend 20+ hours weekly sorting through false positive alert noise.",
                "Third-party dependency updates frequently break production environments."
            ],
            "solutions": f"Autonomous AI agent framework that continuously red-teams and patches codebase vulnerabilities for {clean_idea}.",
            "tech": ["Static Analysis AST Parser", "LLM Vulnerability Auditor", "FastAPI Microservices", "Docker Sandbox Containers", "WebAssembly Engine"],
            "diagram": "graph TD\n  GitHub[\"Git CI/CD Pipeline\"] --> Hook[\"Webhook Handler\"]\n  Hook --> Analyzer[\"AI AST Vulnerability Scanner\"]\n  Analyzer --> PatchGen[\"Automated Patch Generator\"]\n  PatchGen --> PR[\"Automated Security Pull Request\"]",
            "drivers": ["Seat-based Developer Licensing ($45/dev/mo) + Cloud Scan Compute Metering"],
            "cta": f"Scale zero-trust security with {clean_idea}. Connect with our founding team!"
        },
        "drone_medtech": {
            "market_range": (12.0, 48.0),
            "personas": [
                [("Dr. Arthur Pendelton", "Emergency Logistics Director"), ("Nadia Al-Mansoor", "Paramedic Fleet Supervisor"), ("Gabriel Vance", "Hospital Operations Head")],
                [("Clara Dupont", "Disaster Response Coordinator"), ("Dr. Ethan Ross", "Trauma Surgeon"), ("Maya Lin", "Rural Clinic Admin")]
            ],
            "pain_points": [
                "Emergency blood and anti-venom deliveries are delayed up to 60 minutes by urban traffic gridlock.",
                "Rural clinics lack immediate access to rare medical supplies during critical surge events.",
                "Cold-chain temperature control fails during long ground transport."
            ],
            "solutions": f"Autonomous micro-drone dispatch system with AI flight path optimization and climate-controlled payload bays for {clean_idea}.",
            "tech": ["Autonomous Flight OS", "FastAPI Dispatch Server", "AWS IoT Core Telemetry", "Real-Time SSE Tracking", "Thermal Payload Monitoring"],
            "diagram": "graph TD\n  Emergency[\"911 Emergency Signal\"] --> Router[\"AI Dispatch Dispatcher\"]\n  Router --> Drone[\"Autonomous Drone Fleet\"]\n  Drone --> Telemetry[\"Real-Time Airway Telemetry\"]\n  Telemetry --> Hospital[\"Hospital Receiving Station\"]",
            "drivers": ["Per-flight Municipal Contract Licensing + Hospital Emergency Retainer Fees"],
            "cta": f"Save lives with autonomous air transit for {clean_idea}. Partner with us today!"
        },
        "hr_video_ai": {
            "market_range": (14.0, 52.0),
            "personas": [
                [("Jessica Meyer", "VP of Talent Acquisition"), ("Carlos Mendez", "Head of Engineering Hiring"), ("Amara Okafor", "Technical Recruiter")],
                [("Rachel Stevens", "Chief People Officer"), ("Tariq Mansoor", "Enterprise Recruitment Manager"), ("Leo Zhang", "Product Lead")]
            ],
            "pain_points": [
                "Recruiters spend 15+ hours reading generic text resumes per open position.",
                "Traditional asynchronous video screening causes high candidate drop-off rates.",
                "Unconscious bias affects early-stage resume screening evaluations."
            ],
            "solutions": f"Generative AI video portfolio builder that transforms candidate achievements into dynamic interactive pitch reels for {clean_idea}.",
            "tech": ["Generative Video Models", "Whisper Audio Transcriber", "FastAPI API Server", "FFmpeg Rendering Pipeline", "Vector Candidate Search"],
            "diagram": "graph TD\n  Candidate[\"Candidate Portfolio Text\"] --> Ingestion[\"AI Script Generator\"]\n  Ingestion --> Synthesizer[\"Neural Avatar Video Engine\"]\n  Synthesizer --> Stream[\"HLS Interactive Video Player\"]\n  Stream --> Recruiter[\"Recruiter Scoring Dashboard\"]",
            "drivers": ["B2B SaaS Enterprise Recruiter Tier ($299/mo) + Candidate Premium Reel Upgrades"],
            "cta": f"Revolutionize talent acquisition for {clean_idea}. Invest in our seed round!"
        },
        "fintech": {
            "market_range": (25.0, 95.0),
            "personas": [
                [("Richard Sterling", "Managing Director"), ("Zoe Kasparov", "Portfolio Manager"), ("Lucas Silva", "Crypto Liquidity Trader")],
                [("Ananya Patel", "Head of Risk Analytics"), ("Julian Thorne", "Quantitative Researcher"), ("Mia Robinson", "Fintech Product Director")]
            ],
            "pain_points": [
                "Cross-border asset settlement takes 24-48 hours with high banking intermediary fees.",
                "Portfolio risk models fail during high-volatility flash crash events.",
                "Manual compliance auditing creates friction in institutional onboarding."
            ],
            "solutions": f"Real-time AI financial intelligence and instant automated settlement engine for {clean_idea}.",
            "tech": ["Rust Financial Core", "FastAPI Gateway", "Kafka Event Stream", "TimescaleDB Analytics", "Zero-Knowledge Proofs"],
            "diagram": "graph TD\n  Trade[\"Trade Order Stream\"] --> Gateway[\"Risk Assessment Engine\"]\n  Gateway --> AI[\"Algorithmic Liquidity Router\"]\n  AI --> Ledger[\"Distributed Ledger Settlement\"]\n  Ledger --> Client[\"Institutional Dashboard\"]",
            "drivers": ["Transaction Fee Percentage (0.15%) + Institutional Terminal Licensing ($1,200/mo)"],
            "cta": f"Transform global financial infrastructure with {clean_idea}. Schedule a demo today!"
        },
        "medtech": {
            "market_range": (18.0, 65.0),
            "personas": [
                [("Dr. Marcus Brody", "Chief of Cardiology"), ("Elena Vasquez", "Clinical Trial Manager"), ("Dr. Sarah Jenkins", "Radiologist")],
                [("Dr. Aris Thorne", "Chief Medical Officer"), ("Karen White", "Health System Admin"), ("Dr. Kenji Sato", "Oncology Specialist")]
            ],
            "pain_points": [
                "Patient diagnostic reports take up to 72 hours for specialist review.",
                "Clinical trial patient matching suffers from fragmented electronic health record data.",
                "High rate of diagnostic burnout among imaging physicians."
            ],
            "solutions": f"HIPAA-compliant AI diagnostic synthesizer providing real-time clinical insights for {clean_idea}.",
            "tech": ["DICOM Medical Imaging Parser", "HIPAA Cloud Engine", "FastAPI Core", "Med-PaLM AI Model Integration", "FHIR Interoperability API"],
            "diagram": "graph TD\n  PatientData[\"EHR & Medical Scans\"] --> Anonymizer[\"HIPAA Compliance Gateway\"]\n  Anonymizer --> DiagnosticAI[\"Neural Pathology Classifier\"]\n  DiagnosticAI --> Insights[\"Clinical Summary Engine\"]\n  Insights --> Physician[\"Physician Portal UI\"]",
            "drivers": ["Per-patient Diagnostic Scan Licensing ($15/scan) + Hospital Enterprise Retainer"],
            "cta": f"Empower clinicians with {clean_idea}. Join our medical advisory council!"
        },
        "edtech": {
            "market_range": (10.0, 42.0),
            "personas": [
                [("Prof. David Sterling", "Dean of Academic Affairs"), ("Nora Higgins", "High School STEM Lead"), ("Liam Kim", "Self-Taught Developer")],
                [("Sandra Bullock", "EdTech Innovation Director"), ("Markus Vance", "Online Course Creator"), ("Maya Patel", "University Registrar")]
            ],
            "pain_points": [
                "One-size-fits-all curriculum leads to 60% student drop-off rates in online learning.",
                "Educators spend 10+ hours weekly manually grading assignments.",
                "Lack of real-time personalized tutoring assistance during homework sessions."
            ],
            "solutions": f"Adaptive AI hyper-personalized learning engine tailored specifically to {clean_idea}.",
            "tech": ["Adaptive Knowledge Graph", "FastAPI Service", "Real-Time Voice AI Tutor", "PostgreSQL Vector DB", "React Native PWA"],
            "diagram": "graph TD\n  Student[\"Student Interaction Data\"] --> Graph[\"Knowledge Gap Graph\"]\n  Graph --> AdaptiveTutor[\"AI Pedagogical Engine\"]\n  AdaptiveTutor --> Content[\"Dynamic Quiz & Video Lesson\"]\n  Content --> Progress[\"Mastery Dashboard\"]",
            "drivers": ["Monthly Student Subscription ($14.99/mo) + School District Site Licensing"],
            "cta": f"Shape the future of education with {clean_idea}. Back our seed round!"
        },
        "proptech": {
            "market_range": (15.0, 55.0),
            "personas": [
                [("Harrison Wells", "Commercial Real Estate Partner"), ("Tanya Morozov", "Property Manager"), ("Oliver Queen", "Residential Investor")],
                [("Victoria Sterling", "Asset Manager"), ("Brandon Cole", "Leasing Director"), ("Samantha Wu", "Real Estate Broker")]
            ],
            "pain_points": [
                "Commercial property valuation models rely on outdated quarterly appraisal reports.",
                "Tenant maintenance requests experience 5+ day delays due to contractor coordination bottlenecks.",
                "High vacancy rates due to inefficient virtual property tours."
            ],
            "solutions": f"Automated AI property intelligence and predictive maintenance orchestrator for {clean_idea}.",
            "tech": ["3D Spatial Scanner", "FastAPI Core", "Predictive Maintenance Engine", "Stripe Landlord Payouts", "IoT HVAC Sensors"],
            "diagram": "graph TD\n  Property[\"IoT Property Sensors\"] --> Maintenance[\"AI Work Order Router\"]\n  Maintenance --> Vendor[\"Automated Contractor Dispatch\"]\n  Maintenance --> Valuation[\"Real-Time Asset Valuation Model\"]\n  Valuation --> Owner[\"Owner Financial Dashboard\"]",
            "drivers": ["Monthly Per-Unit Management Fee ($5/unit/mo) + Transaction Brokerage Commission"],
            "cta": f"Unlock maximum real estate yield with {clean_idea}. Request early platform access!"
        },
        "generic_ai": {
            "market_range": (12.5, 60.0),
            "personas": [
                [("Alex Rivera", "Chief Technology Officer"), ("Sarah Chen", "VP of Product Strategy"), ("Michael Chang", "Lead Innovation Architect")],
                [("Jordan Vance", "Director of Operations"), ("Emily Watson", "Senior Product Manager"), ("David Miller", "Head of Business Development")]
            ],
            "pain_points": [
                f"Legacy tools for {clean_idea} are fragmented, manual, and lack intelligent automation.",
                "Teams lose 15+ hours weekly switching between disconnected software silos.",
                "Decision makers lack real-time predictive insights to scale operations efficiently."
            ],
            "solutions": f"Next-generation AI orchestration platform engineered specifically for {clean_idea}.",
            "tech": ["Python 3.11 Microservices", "FastAPI Backend", "OpenAI / Anthropic Pipeline", "Containerized Infrastructure", "Real-Time SSE Web Client"],
            "diagram": "graph TD\n  Client[\"Responsive Web Client\"] --> Gateway[\"FastAPI API Gateway\"]\n  Gateway --> AI[\"Neural Orchestration Engine\"]\n  Gateway --> DB[\"Distributed Cloud Data Store\"]\n  AI --> Response[\"Live Event Stream\"]",
            "drivers": ["B2B SaaS Subscription ($39/seat/mo) + Enterprise SLA Licensing"],
            "cta": f"Ready to scale {clean_idea}? Connect with our founding team today!"
        }
    }

    dom_data = templates.get(domain, templates["generic_ai"])

    # 3. Dynamic Values Generation
    tam_min, tam_max = dom_data["market_range"]
    market_val = round(rng.uniform(tam_min, tam_max), 1)

    persona_pair = rng.choice(dom_data["personas"])
    persona_1, persona_2 = persona_pair[0], persona_pair[1]
    pain_1 = dom_data["pain_points"][0]
    pain_2 = dom_data["pain_points"][1] if len(dom_data["pain_points"]) > 1 else dom_data["pain_points"][0]

    # Generate Financial Curve (Unique Numbers per seed)
    base_rev = rng.randint(20, 60) * 1000
    rev_q1 = base_rev
    rev_q3 = int(rev_q1 * rng.uniform(2.8, 4.2))
    rev_q4 = int(rev_q3 * rng.uniform(2.5, 3.5))
    rev_y2 = int(rev_q4 * rng.uniform(2.2, 3.0))
    rev_y3_q2 = int(rev_y2 * rng.uniform(2.0, 2.8))
    rev_y3_q4 = int(rev_y3_q2 * rng.uniform(1.8, 2.5))

    user_q1 = rng.randint(600, 1500)
    user_q3 = int(user_q1 * rng.uniform(3.5, 5.0))
    user_q4 = int(user_q3 * rng.uniform(2.8, 4.0))
    user_y2 = int(user_q4 * rng.uniform(2.5, 3.5))
    user_y3_q2 = int(user_y2 * rng.uniform(2.2, 3.0))
    user_y3_q4 = int(user_y3_q2 * rng.uniform(2.0, 2.6))

    revenue_list = [rev_q1, rev_q3, rev_q4, rev_y2, rev_y3_q2, rev_y3_q4]
    users_list = [user_q1, user_q3, user_q4, user_y2, user_y3_q2, user_y3_q4]

    # Assemble Deck
    return {
        "slide_1": {
            "title": "Executive Summary & Vision",
            "tagline": f"Transforming {clean_idea} with Next-Gen Intelligence",
            "problem": f"Conventional workflows for {clean_idea} are constrained by manual bottlenecks, high operational latency, and fragmented data.",
            "solution": dom_data["solutions"],
            "value_prop": [
                f"10x Faster execution time compared to traditional manual approaches.",
                f"Instant real-time SSE streaming interface with zero configuration friction.",
                f"Enterprise-grade security architecture with isolated credential management."
            ]
        },
        "slide_2": {
            "title": "Target Market & User Personas",
            "market_size": f"${market_val} Billion Global TAM Opportunity",
            "personas": [
                {"name": persona_1[0], "role": persona_1[1], "pain_point": pain_1},
                {"name": persona_2[0], "role": persona_2[1], "pain_point": pain_2}
            ],
            "differentiators": [
                f"First-to-market real-time AI synthesizer purpose-built for {clean_idea}.",
                "Proprietary low-latency architecture with end-to-end data privacy."
            ],
            "matrix_data": {
                "x_axis": "AI Automation & Intelligence",
                "y_axis": "Domain Specialization",
                "players": [
                    {"name": f"{clean_idea[:16]} (Us)", "x": 88, "y": 85, "is_us": True},
                    {"name": "Legacy Manual Tools", "x": 18, "y": 25, "is_us": False},
                    {"name": "Generic SaaS Suites", "x": 55, "y": 20, "is_us": False},
                    {"name": "Basic Point Solutions", "x": 32, "y": 68, "is_us": False}
                ]
            }
        },
        "slide_3": {
            "title": "3-Year Financial & Revenue Projections",
            "chart_type": "line",
            "labels": ["Y1 Q1", "Y1 Q3", "Y2 Q2", "Y2 Q4", "Y3 Q2", "Y3 Q4"],
            "revenue": revenue_list,
            "users": users_list,
            "key_driver": dom_data["drivers"][0],
            "seed_cost": rng.choice(["$350K", "$500K", "$750K", "$1.2M", "$1.5M", "$2.0M"])
        },
        "slide_4": {
            "title": "Cloud Infrastructure & AI Architecture",
            "mermaid_diagram": dom_data["diagram"],
            "tech_stack": dom_data["tech"]
        },
        "slide_5": {
            "title": "Go-To-Market Launch Strategy",
            "milestones": [
                {"phase": "Phase 1 (Months 1-3)", "goal": f"MVP Launch for {clean_idea} & Initial Beta Cohort"},
                {"phase": "Phase 2 (Months 4-7)", "goal": "Product-Led Growth, SEO & Community Campaigns"},
                {"phase": "Phase 3 (Months 8-12)", "goal": "Enterprise API Access & Institutional Expansion"}
            ],
            "call_to_action": dom_data["cta"]
        }
    }

async def stream_deck_generation(idea: str) -> AsyncGenerator[str, None]:
    """
    Streams SSE formatted events (`data: {...}\n\n`) to the client.
    Connects to Groq or OpenAI API if a valid API key is configured, else streams demo mock JSON cleanly.
    """
    groq_key = settings.GROQ_API_KEY.strip()
    openai_key = settings.OPENAI_API_KEY.strip()
    
    api_key = groq_key or openai_key
    base_url = None
    model_name = settings.LLM_MODEL.strip()
    
    if api_key.startswith("gsk_"):
        base_url = "https://api.groq.com/openai/v1"
        if not model_name:
            model_name = "llama-3.3-70b-versatile"
    elif api_key.startswith("sk-"):
        if not model_name:
            model_name = "gpt-4o-mini"
    
    is_real_key = bool(api_key and "your_" not in api_key and (api_key.startswith("sk-") or api_key.startswith("gsk_")))
    
    if is_real_key:
        try:
            from openai import AsyncOpenAI
            kwargs = {"api_key": api_key}
            if base_url:
                kwargs["base_url"] = base_url
            client = AsyncOpenAI(**kwargs)
            
            yield f"data: {json.dumps({'type': 'status', 'message': 'Synthesizing...'})}\n\n"
            await asyncio.sleep(0.1)
            
            prompt = f"Target Product / Business Idea: {idea}\nGenerate a 5-slide pitch deck matching the JSON format strictly. Make sure all persona names, market sizes, metrics, value props, tech stacks, and architecture diagrams are custom-tailored to this specific concept: '{idea}'."
            
            completion = await client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.85,
                response_format={"type": "json_object"}
            )
            
            raw_text = completion.choices[0].message.content or ""
            clean_text = raw_text.replace("```json", "").replace("```", "").strip()
            parsed_deck = json.loads(clean_text)
            
            for slide_key in ["slide_1", "slide_2", "slide_3", "slide_4", "slide_5"]:
                if slide_key in parsed_deck:
                    slide_payload = {
                        "type": "slide",
                        "key": slide_key,
                        "data": parsed_deck[slide_key]
                    }
                    yield f"data: {json.dumps(slide_payload)}\n\n"
                    await asyncio.sleep(0.15)
            
            yield f"data: {json.dumps({'type': 'done', 'message': 'Pitch deck synthesized successfully!'})}\n\n"
            return
        except Exception as e:
            logger.error(f"Error calling LLM API: {e}. Falling back to dynamic generator.", exc_info=True)
    
    # Dynamic Domain & Seed-Based Generator (Guarantees unique output per idea)
    deck_data = generate_mock_deck(idea)
    
    # Yield status event
    yield f"data: {json.dumps({'type': 'status', 'message': 'Synthesizing...'})}\n\n"
    await asyncio.sleep(0.2)
    
    # Stream each slide step-by-step
    for slide_key in ["slide_1", "slide_2", "slide_3", "slide_4", "slide_5"]:
        slide_payload = {
            "type": "slide",
            "key": slide_key,
            "data": deck_data[slide_key]
        }
        yield f"data: {json.dumps(slide_payload)}\n\n"
        await asyncio.sleep(0.3)
        
    yield f"data: {json.dumps({'type': 'done', 'message': 'Pitch deck synthesized successfully!'})}\n\n"

def regenerate_single_slide(idea: str, slide_key: str) -> dict:
    """Regenerates a single target slide dynamically with fresh seed variations."""
    # Add random modifier seed
    modified_idea = f"{idea} {random.randint(100, 999)}"
    full_deck = generate_mock_deck(modified_idea)
    return full_deck.get(slide_key, {})

def generate_vc_qa(idea: str) -> list:
    """Generates 3 tough VC Q&A interview questions with suggested strategic answers."""
    clean_idea = idea.strip() or "Startup Concept"
    return [
        {
            "question": f"What is your moat against big tech copied features for {clean_idea}?",
            "answer": "Our unfair advantage lies in proprietary low-latency domain models, deep workflow integration, and a speed-to-market advantage that incumbents cannot easily replicate without cannibalizing legacy revenue."
        },
        {
            "question": f"How do you keep Customer Acquisition Cost (CAC) low during initial scaling?",
            "answer": "We rely on product-led growth (PLG) viral loops, developer-focused open integrations, and targeted algorithmic inbound content rather than expensive paid ad acquisition."
        },
        {
            "question": f"What is the single biggest risk to achieving your 3-year financial projections?",
            "answer": "Regulatory or infrastructure latency shifts. We mitigate this through multi-cloud redundancy, strict compliance protocols, and modular architecture boundaries."
        }
    ]

def generate_cold_email(idea: str, tagline: str = "", problem: str = "", solution: str = "") -> dict:
    """Generates a high-converting investor cold email."""
    clean_idea = idea.strip() or "Startup Concept"
    subject = f"Investment Opportunity: {clean_idea} — Seed Round"
    body = f"""Hi [Partner Name],

I'm reaching out because of your deep thesis in technology and early-stage innovation.

We're building {clean_idea}: {tagline or 'a next-gen intelligent platform'}.

The Problem:
{problem or 'Traditional solutions are manual, slow, and fragmented.'}

Our Solution:
{solution or 'An autonomous high-performance platform designed for scale.'}

We are currently raising our Seed Round to accelerate product velocity and expand our initial beta customer cohort.

Would you be open to a brief 10-minute intro call this Thursday?

Best regards,

[Your Name]
Founder & CEO, {clean_idea[:25]}
[Your Contact Info]
"""
    return {"subject": subject, "body": body}
