# 🌦️ WeatherMind AI
### Intelligent Weather Insights & Advisory Platform

WeatherMind AI is an AI-powered weather intelligence platform that transforms real-time weather data into **actionable insights, executive summaries, and professional reports**.  
It combines **deterministic analytics** with **selective AI reasoning** to ensure accuracy, clarity, and trust.

---

## 🚀 Key Features

### 🔹 Real-Time Weather Intelligence
- Fetches live weather data for multiple cities
- Clean and structured data processing
- Supports side-by-side city comparisons

### 🔹 AI-Powered Insights
- Converts raw weather metrics into human-readable interpretations
- Generates executive-friendly summaries
- Focuses on **meaning and judgment**, not raw numbers

### 🔹 Interactive Dashboard
- Built with **Streamlit**
- Visual analytics using **Plotly**
- City-wise KPIs and comparison charts

### 🔹 Professional PDF Reports
- Executive-grade PDF reports using **ReportLab (Platypus)**
- Deterministic layout with clean typography
- Suitable for sharing with stakeholders and leadership

---

## 🧠 Role of AI in WeatherMind AI

AI is used **intentionally and responsibly**.

### ✅ What AI Does
- Interprets numerical weather data into natural language
- Generates executive summaries and insights
- Adds qualitative meaning (e.g., *pleasant*, *humid*, *windy*)

### ❌ What AI Does NOT Do
- Fetch data from APIs
- Perform calculations or comparisons
- Control UI layout or PDF structure
- Generate charts or tables

This separation ensures **reliability, transparency, and stability**.

---

## 🏗️ System Architecture

```text
User Input
   ↓
Weather API (facts)
   ↓
Python (data processing & structure)
   ↓
AI (interpretation & language)
   ↓
Streamlit Dashboard + PDF Report

## 🔁 Workflow & Data Flow

WeatherMind AI follows a **layered, deterministic-first architecture** where AI is used strictly for **interpretation and insight generation**, not for controlling logic or layout.

---
┌──────────────────────┐
│        User          │
│  (City Input via UI) │
└─────────┬────────────┘
          │
          ▼
┌──────────────────────┐
│   Streamlit UI       │
│  (app.py)            │
│  - Input handling    │
│  - Orchestration     │
└─────────┬────────────┘
          │
          ▼
┌──────────────────────┐
│  Weather API Layer   │
│  (OpenWeather API)   │
└─────────┬────────────┘
          │
          ▼
┌──────────────────────┐
│  Data Processing     │
│  (Python / Pandas)   │
└─────────┬────────────┘
          │
          ├────────────► AI Interpretation (Groq via Phi)
          │               - Insights
          │               - Executive summaries
          ▼
┌──────────────────────┐
│ Visualization Layer  │
│ (Plotly Charts)      │
└─────────┬────────────┘
          ▼
┌──────────────────────────────────────────┐
│ Presentation Layer                       │
│ - Streamlit Dashboard                    │
│ - Professional PDF Report                │
└──────────────────────────────────────────┘

# 📂 Project Structure

```text
weathermind-ai/
│
├── app.py                     # Streamlit UI & orchestration
├── requirements.txt
├── .gitignore
│
├── agents/
│   ├── content_agent.py       # AI insight generation (Groq)
│   └── pdf_agent.py           # Professional PDF generation
│
├── tools/
│   └── weather_tool.py        # Weather API integration
│
├── utils/
│   └── text_utils.py          # Text cleaning utilities
│
└── outputs/
    └── reports/               # Generated PDFs (ignored by Git)



⚙️ Tech Stack

Python

Streamlit – Interactive UI

Plotly – Data visualization

ReportLab (Platypus) – PDF generation

Phi – Multi-agent orchestration

Groq LLM – Natural language insights

OpenWeather API – Real-time weather data


🛠️ Setup & Run Locally

1️⃣ Clone the repository
git clone https://github.com/thallamlikhith/WeatherMind-AI.git
cd WeatherMind-AI

2️⃣ Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate   # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Configure environment variables
Create a .env file:
WEATHER_API_KEY=your_openweather_api_key
GROQ_API_KEY=your_groq_api_key

⚠️ The .env file is ignored by Git for security reasons.

5️⃣ Run the application
streamlit run app.py



📌 Use Cases

Executive weather briefings

City-wise weather comparison

Decision support for travel and operations

Demonstration of responsible AI integration


🔮 Planned Enhancements

City-wise AI insight narratives

Risk & alert detection (heat, humidity, wind)

Natural language Q&A (chat mode)

Role-based summaries (user / manager / analyst)

Forecast interpretation and trend analysis


🎯 Why WeatherMind AI Stands Out

Clear separation of AI and deterministic logic

Professional reporting (not screenshots)

Interview-ready system design

Scalable and future-proof architecture


👤 Author

Likhith
Project: WeatherMind AI