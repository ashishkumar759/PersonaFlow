# 🌱 GrowBuddy — Personal Growth Operating System

> A self-reflection, progress-tracking, and AI coaching platform for students — powered by Llama 3.2 running **100% locally**.

---

## 📋 Prerequisites

- Python 3.10+
- [Ollama](https://ollama.ai) installed with `llama3.2` model pulled
- VS Code (recommended)

---

## 🚀 Setup (One Time)

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Start Ollama
Open a separate terminal and keep it running:
```bash
ollama serve
```

### Step 3 — Pull the AI model
```bash
ollama pull llama3.2
```

### Step 4 — Run GrowBuddy
```bash
streamlit run app.py
```

Your browser opens at `http://localhost:8501`

---

## 🎯 Features

| Feature | Description |
|---|---|
| **Daily Journal** | Structured entries with mood, energy, focus, stress, sleep tracking + gratitude/wins/lessons sections |
| **AI Analysis** | Context-aware analysis using 14-day history + dual memory system |
| **Tomorrow's Plan** | Auto-generated personalized action plan every evening |
| **Chat Interface** | Conversational AI that knows your history, goals, and patterns |
| **Goal Tracker** | Full goals module with priority, progress, deadlines, and status tracking |
| **Dual Memory** | Permanent memory (extracted automatically) + Temporary memory (7-day rolling context) |
| **Analytics Dashboard** | Mood, energy, focus, stress trend charts with Plotly |
| **AI Personality** | Choose between Mentor, Therapist, Coach, or Friend style |
| **Data Export** | Export journals and memories as JSON |
| **Settings Panel** | Profile, AI behavior, database management |

---

## 📁 Project Structure

```
growbuddy/
├── app.py              # Main application (single-file architecture)
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── data/
    └── growbuddy.db    # SQLite database (auto-created on first run)
```

**Planned modular architecture (v3.0 roadmap):**
```
growbuddy/
├── app.py
├── pages/              # One file per UI page
├── database/           # DB init, migrations, queries
├── services/           # Memory, journal, goal services
├── ai/                 # Prompt templates, Ollama client
├── memory/             # Memory pipeline logic
├── analytics/          # Chart generation
└── config/             # Settings and constants
```

---

## 🧠 Memory System

GrowBuddy uses a **two-layer memory system** that makes the AI more personal over time:

### Permanent Memory
- Auto-extracted from journal entries using the AI
- Stores: goals, recurring struggles, habits, personality patterns, ambitions
- Categories: `goals`, `struggles`, `habits`, `patterns`, `preferences`, `achievements`
- User-editable from the Memory page
- Persists indefinitely

### Temporary Memory
- Stores recent context (current week's emotional state, ongoing situations)
- Expires automatically after 7 days
- Prevents context overload in AI prompts

**Memory is injected into every AI prompt** — so after 2 weeks, GrowBuddy genuinely knows your patterns.

---

## 🤖 AI Prompt Engineering

Four intelligent prompt types:

| Prompt | Purpose |
|---|---|
| **Journal Analysis** | Pattern detection, emotional insights, behavioral feedback |
| **Day Plan** | Personalized, time-boxed tomorrow's action plan |
| **Chat** | Context-aware conversational coaching |
| **Memory Extraction** | Silently extracts key facts to store permanently |

---

## 📊 Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| AI Model | Llama 3.2 via Ollama (100% local) |
| Database | SQLite with structured schema |
| Charts | Plotly |
| Language | Python 3.10+ |

---

## 🗃️ Database Schema

| Table | Purpose |
|---|---|
| `journals` | Daily entries with all tracking fields |
| `user_profile` | Name, goal, streak, AI personality |
| `permanent_memory` | Long-term facts about the user |
| `temp_memory` | Rolling 7-day context |
| `goals` | Goals with type, priority, progress, deadline |
| `chat_history` | Full conversation log |

---

## 🔧 Troubleshooting

**"GrowBuddy AI is offline"**
→ Make sure Ollama is running: `ollama serve` in a separate terminal

**"llama3.2 not found"**
→ Pull the model: `ollama pull llama3.2`

**App loads but no charts**
→ Run: `pip install plotly --break-system-packages`

**Blank database / errors on first run**
→ The `data/` folder is auto-created. If issues persist, delete `data/growbuddy.db` and restart.

---

## 🗺️ Roadmap

- [ ] Modular file architecture
- [ ] PDF export for journals and reports
- [ ] Weekly and monthly AI-generated review reports
- [ ] Habit tracker module
- [ ] Mobile-responsive layout improvements
- [ ] Multi-user support
- [ ] Encrypted local database

---

## 🎓 Academic Info

| Field | Details |
|---|---|
| **App Name** | GrowBuddy |
| **Branch** | B.Tech AIDS (AI & Data Science) |
| **College** | LNCT, Bhopal |
| **Project Type** | Final Year Major Project |
| **Domain** | NLP + Local LLM + Mental Health Tech |

---

*Built with Python · Streamlit · Ollama · Llama 3.2 · Plotly*
