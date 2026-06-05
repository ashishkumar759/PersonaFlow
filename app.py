"""
GrowBuddy — Personal Growth Operating System
A self-reflection, progress-tracking, and AI coaching platform for students.
Built with Python + Streamlit + Ollama + Llama 3.2 (100% local)
"""

import streamlit as st
import json
import os
import datetime
import sqlite3
import requests
from pathlib import Path

# ── Config ───────────────────────────────────────────────────────────────────
DB_PATH = Path("data/growbuddy.db")
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"
MAX_CONTEXT_ENTRIES = 14
APP_VERSION = "2.0.0"

st.set_page_config(
    page_title="GrowBuddy — Personal Growth OS",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── CSS: Modern Minimal Productivity Dark UI ──────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,wght@0,300;0,400;0,500;0,600;1,400&family=DM+Mono:wght@400;500&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --bg:        #0f1117;
    --surface:   #161b27;
    --surface2:  #1c2333;
    --surface3:  #222840;
    --border:    #2a3248;
    --border2:   #3a4560;
    --text:      #e2e8f4;
    --text-dim:  #6b7a99;
    --text-muted:#3f4f6e;
    --accent:    #7c6af7;
    --accent2:   #a78bfa;
    --green:     #34d399;
    --amber:     #fbbf24;
    --red:       #f87171;
    --teal:      #22d3ee;
    --rose:      #fb7185;
    --radius:    10px;
}

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 0 !important;
}

/* Typography */
h1, h2, h3 {
    font-family: 'DM Sans', sans-serif !important;
    color: var(--text) !important;
    font-weight: 600 !important;
    letter-spacing: -0.3px !important;
    text-shadow: none !important;
}

/* Inputs */
.stTextArea textarea, .stTextInput input {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
    border-radius: var(--radius) !important;
    padding: 12px 14px !important;
    font-size: 14px !important;
    transition: border-color 0.2s !important;
}
.stTextArea textarea:focus, .stTextInput input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(124,106,247,0.12) !important;
}

/* Buttons */
.stButton button {
    background: var(--accent) !important;
    color: white !important;
    border: none !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    letter-spacing: 0.2px !important;
    border-radius: var(--radius) !important;
    padding: 8px 18px !important;
    transition: all 0.2s !important;
}
.stButton button:hover {
    background: var(--accent2) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 16px rgba(124,106,247,0.3) !important;
}

/* Form submit */
[data-testid="stFormSubmitButton"] button {
    background: var(--accent) !important;
    width: auto !important;
    min-width: 160px !important;
}

/* Slider */
.stSlider [data-baseweb="slider"] { color: var(--accent) !important; }
.stSlider [data-testid="stTickBarMin"],
.stSlider [data-testid="stTickBarMax"] { color: var(--text-dim) !important; }

/* Selectbox / Multiselect */
[data-testid="stSelectbox"] div,
[data-testid="stMultiSelect"] div {
    background: var(--surface2) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
    border-radius: var(--radius) !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: var(--surface2) !important;
    border-radius: var(--radius) !important;
    padding: 4px !important;
    gap: 4px !important;
    border: 1px solid var(--border) !important;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    color: var(--text-dim) !important;
    background: transparent !important;
    border-radius: 7px !important;
    padding: 6px 16px !important;
    border: none !important;
}
.stTabs [aria-selected="true"] {
    background: var(--surface3) !important;
    color: var(--text) !important;
    border: 1px solid var(--border2) !important;
}
.stTabs [data-baseweb="tab-panel"] {
    padding-top: 20px !important;
}

/* Expander */
.streamlit-expanderHeader {
    background: var(--surface2) !important;
    border-radius: var(--radius) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}
.streamlit-expanderContent {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-top: none !important;
    border-radius: 0 0 var(--radius) var(--radius) !important;
}

/* Radio */
[data-testid="stRadio"] label {
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
}

/* Metrics */
div[data-testid="metric-container"] {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius) !important;
    padding: 14px 18px !important;
}
div[data-testid="metric-container"] label {
    color: var(--text-dim) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 12px !important;
}
div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
    color: var(--text) !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 26px !important;
}

/* Success/Warning/Info */
.stSuccess { background: rgba(52,211,153,0.1) !important; border: 1px solid rgba(52,211,153,0.3) !important; border-radius: var(--radius) !important; }
.stWarning { background: rgba(251,191,36,0.1) !important; border: 1px solid rgba(251,191,36,0.3) !important; border-radius: var(--radius) !important; }
.stInfo { background: rgba(124,106,247,0.1) !important; border: 1px solid rgba(124,106,247,0.3) !important; border-radius: var(--radius) !important; }

/* Charts */
[data-testid="stPlotlyChart"] { background: transparent !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--surface); }
::-webkit-scrollbar-thumb { background: var(--border2); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--text-muted); }

/* ── Custom Components ── */

.gb-card {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 20px 24px;
    margin: 10px 0;
}

.gb-card-accent {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: var(--radius);
    padding: 20px 24px;
    margin: 10px 0;
}

.gb-card-green {
    background: rgba(52,211,153,0.07);
    border: 1px solid rgba(52,211,153,0.2);
    border-left: 3px solid var(--green);
    border-radius: var(--radius);
    padding: 20px 24px;
    margin: 10px 0;
}

.gb-card-amber {
    background: rgba(251,191,36,0.07);
    border: 1px solid rgba(251,191,36,0.2);
    border-left: 3px solid var(--amber);
    border-radius: var(--radius);
    padding: 20px 24px;
    margin: 10px 0;
}

.gb-hero {
    background: linear-gradient(135deg, var(--surface) 0%, #1a1f35 100%);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 36px 40px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.gb-hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(124,106,247,0.12) 0%, transparent 70%);
    pointer-events: none;
}

.gb-stat {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 18px 20px;
    text-align: center;
}
.gb-stat-val {
    font-family: 'DM Mono', monospace;
    font-size: 30px;
    font-weight: 500;
    line-height: 1;
    margin-bottom: 4px;
}
.gb-stat-label {
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    color: var(--text-dim);
}

.gb-tag {
    display: inline-block;
    background: rgba(124,106,247,0.15);
    color: var(--accent2);
    border: 1px solid rgba(124,106,247,0.3);
    border-radius: 6px;
    padding: 2px 9px;
    font-size: 11px;
    font-weight: 500;
    margin: 2px 3px;
}

.gb-tag-green {
    background: rgba(52,211,153,0.12);
    color: var(--green);
    border-color: rgba(52,211,153,0.25);
}
.gb-tag-amber {
    background: rgba(251,191,36,0.12);
    color: var(--amber);
    border-color: rgba(251,191,36,0.25);
}
.gb-tag-red {
    background: rgba(248,113,113,0.12);
    color: var(--red);
    border-color: rgba(248,113,113,0.25);
}

.gb-entry-row {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 14px 18px;
    margin: 8px 0;
    transition: border-color 0.2s;
}
.gb-entry-row:hover { border-color: var(--border2); }

.gb-section-label {
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    color: var(--text-muted);
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border);
}

.gb-memory-item {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 12px 16px;
    margin: 6px 0;
    font-size: 14px;
}
.gb-memory-cat {
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    color: var(--accent2);
    margin-bottom: 4px;
}

.gb-chat-user {
    background: rgba(124,106,247,0.12);
    border: 1px solid rgba(124,106,247,0.2);
    border-radius: 12px 12px 3px 12px;
    padding: 12px 16px;
    margin: 8px 0 8px 40px;
    font-size: 14px;
    line-height: 1.6;
}
.gb-chat-ai {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 3px 12px 12px 12px;
    padding: 14px 18px;
    margin: 8px 40px 8px 0;
    font-size: 14px;
    line-height: 1.7;
}

.gb-goal-card {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 16px 20px;
    margin: 8px 0;
}
.gb-goal-progress-bg {
    background: var(--surface3);
    border-radius: 4px;
    height: 6px;
    margin-top: 10px;
    overflow: hidden;
}
.gb-goal-progress-fill {
    height: 100%;
    border-radius: 4px;
    background: linear-gradient(90deg, var(--accent), var(--teal));
    transition: width 0.4s ease;
}

.gb-insight {
    background: linear-gradient(135deg, rgba(124,106,247,0.08) 0%, rgba(34,211,238,0.05) 100%);
    border: 1px solid rgba(124,106,247,0.2);
    border-radius: var(--radius);
    padding: 18px 22px;
    margin: 10px 0;
}

.online-dot {
    display: inline-block;
    width: 7px; height: 7px;
    background: var(--green);
    border-radius: 50%;
    box-shadow: 0 0 6px var(--green);
    margin-right: 6px;
    animation: pulse 2.5s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.35; }
}

/* Sidebar nav */
.gb-nav-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 9px 14px;
    border-radius: 8px;
    font-size: 14px;
    font-weight: 500;
    color: var(--text-dim);
    cursor: pointer;
    margin: 2px 0;
    transition: all 0.15s;
    border: 1px solid transparent;
}
.gb-nav-item:hover {
    background: var(--surface3);
    color: var(--text);
}
.gb-nav-item.active {
    background: rgba(124,106,247,0.15);
    color: var(--accent2);
    border-color: rgba(124,106,247,0.2);
}
</style>
""", unsafe_allow_html=True)


# ── Database ──────────────────────────────────────────────────────────────────
def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # Journals table (extended)
    c.execute("""
        CREATE TABLE IF NOT EXISTS journals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT UNIQUE,
            raw_entry TEXT,
            mood_score INTEGER DEFAULT 5,
            energy_score INTEGER DEFAULT 5,
            focus_score INTEGER DEFAULT 5,
            stress_level INTEGER DEFAULT 5,
            sleep_hours REAL DEFAULT 7.0,
            focus_areas TEXT DEFAULT '[]',
            gratitude TEXT DEFAULT '',
            wins TEXT DEFAULT '',
            lessons TEXT DEFAULT '',
            ai_summary TEXT DEFAULT '',
            next_day_plan TEXT DEFAULT '',
            ai_insights TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # User profile
    c.execute("""
        CREATE TABLE IF NOT EXISTS user_profile (
            id INTEGER PRIMARY KEY,
            name TEXT DEFAULT 'Student',
            goal TEXT DEFAULT '',
            streak INTEGER DEFAULT 0,
            last_entry_date TEXT DEFAULT '',
            ai_personality TEXT DEFAULT 'mentor',
            branch TEXT DEFAULT 'B.Tech AIDS',
            college TEXT DEFAULT 'LNCT, Bhopal',
            year TEXT DEFAULT 'Final Year'
        )
    """)

    # Permanent memory
    c.execute("""
        CREATE TABLE IF NOT EXISTS permanent_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT DEFAULT 'general',
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Temporary memory (expires in 7 days)
    c.execute("""
        CREATE TABLE IF NOT EXISTS temp_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            expires_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Goals
    c.execute("""
        CREATE TABLE IF NOT EXISTS goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT DEFAULT '',
            goal_type TEXT DEFAULT 'short',
            priority TEXT DEFAULT 'medium',
            status TEXT DEFAULT 'active',
            progress INTEGER DEFAULT 0,
            deadline TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Chat history
    c.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Seed profile if not exists
    c.execute("INSERT OR IGNORE INTO user_profile (id) VALUES (1)")
    conn.commit()
    conn.close()


def get_db():
    return sqlite3.connect(DB_PATH)


# ── Profile functions ─────────────────────────────────────────────────────────
def get_profile():
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT name, goal, streak, last_entry_date, ai_personality, branch, college, year FROM user_profile WHERE id=1")
    row = c.fetchone()
    conn.close()
    return {
        "name": row[0], "goal": row[1], "streak": row[2],
        "last_entry_date": row[3], "ai_personality": row[4],
        "branch": row[5], "college": row[6], "year": row[7]
    }


def update_profile(**kwargs):
    conn = get_db()
    c = conn.cursor()
    allowed = ["name", "goal", "ai_personality", "branch", "college", "year"]
    for key, val in kwargs.items():
        if key in allowed and val is not None:
            c.execute(f"UPDATE user_profile SET {key}=? WHERE id=1", (val,))
    conn.commit()
    conn.close()


def update_streak(today_str):
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT streak, last_entry_date FROM user_profile WHERE id=1")
    streak, last_date = c.fetchone()
    if not last_date:
        streak = 1
    else:
        try:
            last = datetime.date.fromisoformat(last_date)
            diff = (datetime.date.fromisoformat(today_str) - last).days
            streak = streak + 1 if diff == 1 else (streak if diff == 0 else 1)
        except Exception:
            streak = 1
    c.execute("UPDATE user_profile SET streak=?, last_entry_date=? WHERE id=1", (streak, today_str))
    conn.commit()
    conn.close()
    return streak


# ── Journal functions ─────────────────────────────────────────────────────────
def save_journal(date, raw, mood, energy, focus_score, stress, sleep,
                 focus_areas, gratitude, wins, lessons, summary, plan, insights):
    conn = get_db()
    c = conn.cursor()
    c.execute("""
        INSERT OR REPLACE INTO journals
        (date, raw_entry, mood_score, energy_score, focus_score, stress_level,
         sleep_hours, focus_areas, gratitude, wins, lessons, ai_summary, next_day_plan, ai_insights)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, (date, raw, mood, energy, focus_score, stress, sleep,
          json.dumps(focus_areas), gratitude, wins, lessons, summary, plan, insights))
    conn.commit()
    conn.close()


def get_today_entry(today_str):
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT * FROM journals WHERE date=?", (today_str,))
    row = c.fetchone()
    conn.close()
    return row


def get_all_entries():
    conn = get_db()
    c = conn.cursor()
    c.execute("""SELECT date, mood_score, energy_score, focus_score, stress_level,
                        sleep_hours, focus_areas, ai_summary, next_day_plan, ai_insights
                 FROM journals ORDER BY date DESC""")
    rows = c.fetchall()
    conn.close()
    return rows


def get_recent_context(n=MAX_CONTEXT_ENTRIES):
    conn = get_db()
    c = conn.cursor()
    c.execute("""SELECT date, mood_score, energy_score, focus_score, stress_level,
                        focus_areas, ai_summary
                 FROM journals ORDER BY date DESC LIMIT ?""", (n,))
    rows = c.fetchall()
    conn.close()
    return rows


# ── Memory functions ──────────────────────────────────────────────────────────
def get_permanent_memories():
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT id, category, content, created_at FROM permanent_memory ORDER BY category, created_at DESC")
    rows = c.fetchall()
    conn.close()
    return rows


def add_permanent_memory(category, content):
    conn = get_db()
    c = conn.cursor()
    # Avoid exact duplicates
    c.execute("SELECT id FROM permanent_memory WHERE content=?", (content,))
    if not c.fetchone():
        c.execute("INSERT INTO permanent_memory (category, content) VALUES (?,?)", (category, content))
        conn.commit()
    conn.close()


def delete_permanent_memory(mem_id):
    conn = get_db()
    c = conn.cursor()
    c.execute("DELETE FROM permanent_memory WHERE id=?", (mem_id,))
    conn.commit()
    conn.close()


def get_temp_memories():
    """Get non-expired temp memories."""
    conn = get_db()
    c = conn.cursor()
    now = datetime.datetime.now().isoformat()
    c.execute("SELECT id, content, expires_at FROM temp_memory WHERE expires_at > ? ORDER BY created_at DESC", (now,))
    rows = c.fetchall()
    conn.close()
    return rows


def add_temp_memory(content, days=7):
    conn = get_db()
    c = conn.cursor()
    expires = (datetime.datetime.now() + datetime.timedelta(days=days)).isoformat()
    c.execute("INSERT INTO temp_memory (content, expires_at) VALUES (?,?)", (content, expires))
    conn.commit()
    conn.close()


def cleanup_expired_temp():
    conn = get_db()
    c = conn.cursor()
    now = datetime.datetime.now().isoformat()
    c.execute("DELETE FROM temp_memory WHERE expires_at <= ?", (now,))
    conn.commit()
    conn.close()


def build_memory_context():
    """Build a compact memory context string for AI prompts."""
    perm = get_permanent_memories()
    temp = get_temp_memories()
    parts = []
    if perm:
        by_cat = {}
        for _, cat, content, _ in perm:
            by_cat.setdefault(cat, []).append(content)
        parts.append("PERMANENT MEMORIES:")
        for cat, items in by_cat.items():
            parts.append(f"  [{cat.upper()}]: {' | '.join(items[:3])}")
    if temp:
        parts.append("RECENT CONTEXT (temp):")
        for _, content, _ in temp[:5]:
            parts.append(f"  • {content}")
    return "\n".join(parts) if parts else "No memory stored yet."


# ── Goals functions ───────────────────────────────────────────────────────────
def get_goals(status=None):
    conn = get_db()
    c = conn.cursor()
    if status:
        c.execute("SELECT id, title, description, goal_type, priority, status, progress, deadline, created_at FROM goals WHERE status=? ORDER BY priority DESC, created_at DESC", (status,))
    else:
        c.execute("SELECT id, title, description, goal_type, priority, status, progress, deadline, created_at FROM goals ORDER BY priority DESC, created_at DESC")
    rows = c.fetchall()
    conn.close()
    return rows


def add_goal(title, description, goal_type, priority, deadline):
    conn = get_db()
    c = conn.cursor()
    c.execute("INSERT INTO goals (title, description, goal_type, priority, deadline) VALUES (?,?,?,?,?)",
              (title, description, goal_type, priority, deadline))
    conn.commit()
    conn.close()


def update_goal_progress(goal_id, progress, status=None):
    conn = get_db()
    c = conn.cursor()
    if status:
        c.execute("UPDATE goals SET progress=?, status=?, updated_at=CURRENT_TIMESTAMP WHERE id=?",
                  (progress, status, goal_id))
    else:
        c.execute("UPDATE goals SET progress=?, updated_at=CURRENT_TIMESTAMP WHERE id=?",
                  (progress, goal_id))
    conn.commit()
    conn.close()


def delete_goal(goal_id):
    conn = get_db()
    c = conn.cursor()
    c.execute("DELETE FROM goals WHERE id=?", (goal_id,))
    conn.commit()
    conn.close()


# ── Chat functions ────────────────────────────────────────────────────────────
def save_chat_message(role, content):
    conn = get_db()
    c = conn.cursor()
    c.execute("INSERT INTO chat_history (role, content) VALUES (?,?)", (role, content))
    conn.commit()
    conn.close()


def get_chat_history(limit=30):
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT role, content FROM chat_history ORDER BY created_at DESC LIMIT ?", (limit,))
    rows = c.fetchall()
    conn.close()
    return list(reversed(rows))


def clear_chat_history():
    conn = get_db()
    c = conn.cursor()
    c.execute("DELETE FROM chat_history")
    conn.commit()
    conn.close()


# ── Ollama / AI ───────────────────────────────────────────────────────────────
def call_ollama(prompt, stream_placeholder=None, css_class="gb-card"):
    """Call Ollama with streaming. Returns full response text."""
    try:
        resp = requests.post(
            OLLAMA_URL,
            json={"model": MODEL, "prompt": prompt, "stream": True},
            stream=True,
            timeout=180
        )
        resp.raise_for_status()
        full = ""
        for line in resp.iter_lines():
            if line:
                try:
                    chunk = json.loads(line)
                    token = chunk.get("response", "")
                    full += token
                    if stream_placeholder:
                        stream_placeholder.markdown(
                            f'<div class="{css_class}" style="font-family:\'DM Sans\',sans-serif; line-height:1.8;">{full}▌</div>',
                            unsafe_allow_html=True
                        )
                    if chunk.get("done", False):
                        break
                except Exception:
                    continue
        if stream_placeholder:
            stream_placeholder.markdown(
                f'<div class="{css_class}" style="font-family:\'DM Sans\',sans-serif; line-height:1.8;">{full}</div>',
                unsafe_allow_html=True
            )
        return full.strip()
    except requests.exceptions.ConnectionError:
        err = "⚠️ GrowBuddy AI is offline — Ollama isn't running. Start it with: `ollama serve`"
        if stream_placeholder:
            stream_placeholder.error(err)
        return err
    except Exception as e:
        err = f"⚠️ Error communicating with AI: {str(e)}"
        if stream_placeholder:
            stream_placeholder.error(err)
        return err


def build_context_string(context_rows):
    if not context_rows:
        return "No journal history available yet."
    lines = []
    for row in reversed(context_rows):
        date, mood, energy, focus_sc, stress, focus_json, summary = row
        try:
            focus = json.loads(focus_json)
        except Exception:
            focus = []
        lines.append(
            f"[{date}] Mood:{mood}/10 Energy:{energy}/10 Focus:{focus_sc}/10 Stress:{stress}/10 "
            f"Areas:{', '.join(focus) if focus else 'none'} | {(summary or '')[:180]}"
        )
    return "\n".join(lines)


def prompt_journal_analysis(raw_entry, mood, energy, focus_sc, stress, sleep,
                             focus_areas, gratitude, wins, lessons, profile, context_str, mem_str):
    personality_map = {
        "mentor": "a thoughtful, strategic mentor who provides clear insights and honest feedback",
        "therapist": "a compassionate therapist who listens deeply and reflects patterns without judgment",
        "coach": "a direct, action-oriented coach who pushes for accountability and concrete steps",
        "friend": "a supportive friend who speaks casually, with empathy and genuine care"
    }
    style = personality_map.get(profile.get("ai_personality", "mentor"), personality_map["mentor"])

    return f"""You are GrowBuddy's AI — {style}.
You are supporting {profile['name']}, a {profile['year']} {profile['branch']} student at {profile['college']}.
Their primary goal: "{profile['goal']}"

MEMORY CONTEXT:
{mem_str}

JOURNAL HISTORY (last {MAX_CONTEXT_ENTRIES} days):
{context_str}

TODAY'S JOURNAL:
Entry: "{raw_entry}"
Mood: {mood}/10 | Energy: {energy}/10 | Focus: {focus_sc}/10 | Stress: {stress}/10 | Sleep: {sleep}h
Focus Areas: {', '.join(focus_areas) if focus_areas else 'not specified'}
Gratitude: {gratitude or 'not shared'}
Wins: {wins or 'none noted'}
Lessons: {lessons or 'none noted'}

Write a personalised analysis (3–4 short paragraphs) that:
1. Acknowledges what happened today with genuine understanding
2. Detects patterns from history — reference specific dates if you see trends
3. Identifies 1–2 key insights about their mental, emotional, or academic state
4. Ends with one sharp, specific, non-generic actionable observation

Guidelines:
- Be specific, not generic
- Reference their actual history when relevant
- No motivational platitudes or filler
- Speak naturally as described in your role
- Under 250 words"""


def prompt_next_day_plan(raw_entry, mood, energy, focus_areas, profile, context_str):
    return f"""You are GrowBuddy's AI planning assistant.
User: {profile['name']} | Goal: "{profile['goal']}"
Today: Mood {mood}/10, Energy {energy}/10 | Focus: {', '.join(focus_areas) if focus_areas else 'general'}
Journal: "{raw_entry[:300]}"
Recent history: {context_str[:500]}

Generate a practical, personalised action plan for tomorrow.

Format EXACTLY:

## Good morning, {profile['name']} 🌱

[One personalised 2-sentence opening based on their recent state and patterns]

## 🎯 Top Priority
[Single most important task with why it matters right now — be specific]

## 📋 Day Plan
- [Task 1 — specific, time-boxed: "9–10 AM: ..."]
- [Task 2]
- [Task 3]
- [Task 4]

## 🧠 Mental Note
[One specific mental health or focus tip based on their mood/stress patterns]

## ✅ Success Looks Like
[One sentence defining what a good day tomorrow means for them]

Keep it tight, specific, and actionable. Under 180 words. No fluff."""


def prompt_chat(user_message, profile, context_str, mem_str, chat_history):
    history_text = ""
    if chat_history:
        for role, msg in chat_history[-10:]:
            prefix = "User" if role == "user" else "GrowBuddy"
            history_text += f"{prefix}: {msg[:200]}\n"

    personality_map = {
        "mentor": "strategic mentor — insightful, direct, and honest",
        "therapist": "compassionate guide — warm, reflective, and non-judgmental",
        "coach": "accountability coach — direct, action-focused, and challenging",
        "friend": "supportive friend — casual, genuine, and caring"
    }
    style = personality_map.get(profile.get("ai_personality", "mentor"), personality_map["mentor"])

    return f"""You are GrowBuddy AI — a {style}.
User: {profile['name']} | Goal: "{profile['goal']}"

MEMORY:
{mem_str}

RECENT JOURNAL HISTORY:
{context_str[:400]}

CONVERSATION SO FAR:
{history_text}

User's message: "{user_message}"

Respond naturally and helpfully. Be specific to their context. Ask a follow-up question if relevant.
Keep response under 200 words. Use simple formatting if needed (no excessive markdown)."""


def prompt_extract_memory(journal_entry, profile):
    return f"""Analyze this journal entry and extract any information that should be stored as permanent memory about this person.

Profile: {profile['name']} | Goal: {profile['goal']}
Journal: "{journal_entry[:500]}"

Return ONLY a JSON array of memory objects. If nothing new is worth storing, return empty array [].
Each object: {{"category": "<goals|struggles|habits|patterns|preferences|achievements>", "content": "<concise factual memory>"}}

Examples of what to store:
- "User wants to get placed in a data science role"
- "User struggles with procrastination in the evenings"
- "User is preparing for campus placements"
- "User has a habit of staying up late before deadlines"

DO NOT store temporary emotions, weather, or trivial events.
Respond ONLY with valid JSON. No explanation."""


# ── UI Pages ──────────────────────────────────────────────────────────────────

def page_dashboard():
    profile = get_profile()
    today = datetime.date.today().isoformat()
    today_entry = get_today_entry(today)
    all_entries = get_all_entries()

    # Hero
    day_name = datetime.datetime.now().strftime('%A')
    date_str = datetime.datetime.now().strftime('%B %d, %Y')
    st.markdown(f"""
    <div class="gb-hero">
        <div style="font-size:12px; color:var(--text-dim); margin-bottom:10px; font-weight:500;">
            <span class="online-dot"></span>{day_name}, {date_str}
        </div>
        <div style="font-family:'Playfair Display',serif; font-size:32px; color:var(--text); font-weight:700; line-height:1.1;">
            Welcome back, {profile['name']}
        </div>
        <div style="color:var(--text-dim); font-size:14px; margin-top:8px; max-width:500px;">
            Your personal growth operating system — <span style="color:var(--accent2);">AI running locally</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Stats
    total = len(all_entries)
    streak = profile["streak"]
    avg_mood = round(sum(e[1] for e in all_entries) / total, 1) if total else 0
    avg_energy = round(sum(e[2] for e in all_entries) / total, 1) if total else 0
    active_goals = len(get_goals(status="active"))

    c1, c2, c3, c4, c5 = st.columns(5)
    stats = [
        (str(streak), "Day Streak", "#fbbf24"),
        (str(total), "Journal Entries", "#7c6af7"),
        (str(avg_mood), "Avg Mood", "#34d399"),
        (str(avg_energy), "Avg Energy", "#22d3ee"),
        (str(active_goals), "Active Goals", "#fb7185"),
    ]
    for col, (val, label, color) in zip([c1, c2, c3, c4, c5], stats):
        with col:
            st.markdown(f"""
            <div class="gb-stat">
                <div class="gb-stat-val" style="color:{color};">{val}</div>
                <div class="gb-stat-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_left, col_right = st.columns([3, 2])

    with col_left:
        # Today's plan
        if today_entry and today_entry[13]:
           st.markdown('<div class="gb-section-label">Today\'s Action Plan</div>', unsafe_allow_html=True)

           st.markdown('<div class="gb-card-accent">', unsafe_allow_html=True)
           st.markdown(today_entry[13])
           st.markdown('</div>', unsafe_allow_html=True)
        elif not today_entry:
            st.markdown(f"""
            <div class="gb-card" style="text-align:center; padding:32px;">
                <div style="font-size:32px; margin-bottom:12px;">📓</div>
                <div style="font-size:16px; font-weight:600; color:var(--text); margin-bottom:6px;">No entry today</div>
                <div style="color:var(--text-dim); font-size:13px;">
                    Write your journal entry to get AI insights and tomorrow's plan
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Mood chart
        if len(all_entries) >= 3:
            try:
                import plotly.graph_objects as go
                recent = list(reversed(all_entries[:14]))
                dates = [e[0] for e in recent]
                moods = [e[1] for e in recent]
                energies = [e[2] for e in recent]

                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=dates, y=moods, name="Mood",
                    line=dict(color="#7c6af7", width=2),
                    fill='tozeroy',
                    fillcolor='rgba(124,106,247,0.08)'
                ))
                fig.add_trace(go.Scatter(
                    x=dates, y=energies, name="Energy",
                    line=dict(color="#34d399", width=2, dash='dot')
                ))
                fig.update_layout(
                    title=dict(text="Mood & Energy (last 14 days)", font=dict(size=13, color="#6b7a99")),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="DM Sans", color="#6b7a99"),
                    margin=dict(l=0, r=0, t=40, b=0),
                    height=220,
                    legend=dict(
                        bgcolor='rgba(0,0,0,0)',
                        bordercolor='rgba(0,0,0,0)',
                        font=dict(size=12)
                    ),
                    xaxis=dict(
                        gridcolor='rgba(42,50,72,0.6)',
                        showgrid=True,
                        tickfont=dict(size=11)
                    ),
                    yaxis=dict(
                        gridcolor='rgba(42,50,72,0.6)',
                        showgrid=True,
                        range=[0, 11],
                        tickfont=dict(size=11)
                    )
                )
                st.plotly_chart(fig, use_container_width=True)
            except ImportError:
                pass

    with col_right:
        # Recent entries
        st.markdown('<div class="gb-section-label">Recent Entries</div>', unsafe_allow_html=True)
        if all_entries:
            for entry in all_entries[:4]:
                date, mood, energy, focus_sc, stress, sleep, focus_json, summary, _, _ = entry
                try:
                    focus = json.loads(focus_json)
                except Exception:
                    focus = []
                mood_color = "#34d399" if mood >= 7 else ("#fbbf24" if mood >= 4 else "#f87171")
                # Strip all HTML/markdown tags from summary so raw AI output never leaks into the card
                import re as _re
                clean_summary = _re.sub(r'<[^>]+>', '', str(summary or ''))
                clean_summary = clean_summary.strip()
                preview = clean_summary[:120] + ('...' if len(clean_summary) > 120 else '')
                st.markdown(f"""
                <div class="gb-entry-row" style="overflow:hidden;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-size:12px; font-weight:600; color:var(--text-dim);">{date}</span>
                        <span style="font-size:12px; color:{mood_color}; font-family:'DM Mono',monospace;">
                            {mood}/10
                        </span>
                    </div>
                    <div style="margin-top:4px;">
                        {''.join(f'<span class="gb-tag">{f}</span>' for f in focus[:3])}
                    </div>
                    <div style="color:var(--text-dim); font-size:12px; margin-top:6px; line-height:1.5; overflow:hidden; word-break:break-word;">
                        {preview}
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="gb-card" style="text-align:center; color:var(--text-dim); font-size:13px;">No entries yet</div>', unsafe_allow_html=True)

        # Active goals
        st.markdown('<div class="gb-section-label" style="margin-top:16px;">Active Goals</div>', unsafe_allow_html=True)
        goals = get_goals(status="active")
        if goals:
            for g in goals[:3]:
                g_id, title, desc, g_type, priority, status, progress, deadline, _ = g
                p_color = "#f87171" if priority == "high" else ("#fbbf24" if priority == "medium" else "#6b7a99")
                st.markdown(f"""
                <div class="gb-goal-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-size:13px; font-weight:600; color:var(--text);">{title[:35]}</span>
                        <span style="font-size:11px; color:{p_color}; text-transform:uppercase; font-weight:600; letter-spacing:0.5px;">{priority}</span>
                    </div>
                    <div style="color:var(--text-dim); font-size:11px; margin-top:4px;">{progress}% complete {('· Due: ' + deadline) if deadline else ''}</div>
                    <div class="gb-goal-progress-bg">
                        <div class="gb-goal-progress-fill" style="width:{progress}%;"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="gb-card" style="text-align:center; color:var(--text-dim); font-size:13px; padding:16px;">No goals added yet</div>', unsafe_allow_html=True)


def page_journal():
    profile = get_profile()
    today = datetime.date.today().isoformat()
    today_entry = get_today_entry(today)

    st.markdown("## Journal")

    if today_entry:
        st.markdown(f"""
        <div class="gb-card-green" style="padding:12px 18px;">
            ✅ You've already journaled today ({today}). You can overwrite it below.
        </div>
        """, unsafe_allow_html=True)

    tabs = st.tabs(["✍️ Write Entry", "📊 Entry History"])

    with tabs[0]:
        with st.form("journal_form", clear_on_submit=False):
            st.markdown("**How was your day?**")
            entry = st.text_area(
                "Share anything — studies, feelings, events, struggles, wins...",
                placeholder="What happened today? What did you study? How are you feeling? Any challenges or breakthroughs? The more honest you are, the better GrowBuddy understands you.",
                height=160,
                value=today_entry[2] if today_entry else "",
                label_visibility="collapsed"
            )

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Mood & Energy**")
                mood = st.slider("Mood", 1, 10,
                                 value=today_entry[3] if today_entry else 5,
                                 help="1 = terrible, 10 = excellent")
                energy = st.slider("Energy", 1, 10,
                                   value=today_entry[4] if today_entry else 5,
                                   help="1 = drained, 10 = fully charged")
            with col2:
                st.markdown("**Focus & Wellbeing**")
                focus_sc = st.slider("Focus", 1, 10,
                                     value=today_entry[5] if today_entry else 5,
                                     help="1 = scattered, 10 = laser-focused")
                stress = st.slider("Stress", 1, 10,
                                   value=today_entry[6] if today_entry else 5,
                                   help="1 = zero stress, 10 = overwhelmed")
                sleep = st.number_input("Sleep hours last night", 0.0, 16.0,
                                        value=float(today_entry[7]) if today_entry else 7.0,
                                        step=0.5)

            focus_options = ["Academics", "Projects", "Coding", "Health", "Job Prep",
                             "Exam Prep", "Personal Development", "Social", "Recreation", "Side Projects"]
            try:
                default_focus = json.loads(today_entry[8]) if today_entry and today_entry[8] else []
            except Exception:
                default_focus = []

            focus_areas = st.multiselect(
                "Focus Areas",
                focus_options,
                default=default_focus
            )

            st.markdown("**Reflections (optional)**")
            r1, r2, r3 = st.columns(3)
            with r1:
                gratitude = st.text_area("Gratitude", placeholder="What are you grateful for?",
                                         height=80, value=today_entry[9] if today_entry else "")
            with r2:
                wins = st.text_area("Wins / Highlights", placeholder="Any wins, big or small?",
                                    height=80, value=today_entry[10] if today_entry else "")
            with r3:
                lessons = st.text_area("Lessons Learned", placeholder="What did you learn today?",
                                       height=80, value=today_entry[11] if today_entry else "")

            submitted = st.form_submit_button("🌱 Analyze with GrowBuddy", use_container_width=True)

        if submitted and entry.strip():
            cleanup_expired_temp()
            with st.spinner("GrowBuddy is analyzing your entry..."):
                context_rows = get_recent_context()
                context_str = build_context_string(context_rows)
                mem_str = build_memory_context()

                # Analysis
                st.markdown("### 🤖 AI Analysis")
                analysis_placeholder = st.empty()
                analysis_prompt = prompt_journal_analysis(
                    entry, mood, energy, focus_sc, stress, sleep,
                    focus_areas, gratitude, wins, lessons, profile, context_str, mem_str
                )
                analysis = call_ollama(analysis_prompt, analysis_placeholder, "gb-card-accent")

                # Next day plan
                st.markdown("### 📋 Tomorrow's Plan")
                plan_placeholder = st.empty()
                plan_prompt = prompt_next_day_plan(entry, mood, energy, focus_areas, profile, context_str)
                plan = call_ollama(plan_prompt, plan_placeholder, "gb-card-green")

                # Extract memories silently
                insights = ""
                try:
                    mem_prompt = prompt_extract_memory(entry, profile)
                    raw_mem = call_ollama(mem_prompt)
                    clean = raw_mem.strip()
                    if clean.startswith("["):
                        memories = json.loads(clean)
                        for m in memories:
                            if isinstance(m, dict) and "category" in m and "content" in m:
                                add_permanent_memory(m["category"], m["content"])
                        if memories:
                            st.caption(f"💾 {len(memories)} memory item(s) stored automatically")
                except Exception:
                    pass

                # Add to temp memory
                add_temp_memory(f"[{today}] Mood:{mood} Energy:{energy} | {entry[:150]}", days=7)

                # Save journal
                save_journal(today, entry, mood, energy, focus_sc, stress, sleep,
                             focus_areas, gratitude, wins, lessons, analysis, plan, insights)
                streak = update_streak(today)
                st.success(f"✅ Entry saved! Streak: {streak} day{'s' if streak != 1 else ''}")

        elif submitted:
            st.warning("Please write something in your journal before submitting.")

    with tabs[1]:
        entries = get_all_entries()
        if not entries:
            st.markdown('<div class="gb-card" style="text-align:center; color:var(--text-dim);">No journal entries yet.</div>', unsafe_allow_html=True)
            return

        for entry in entries:
            date, mood, energy, focus_sc, stress, sleep, focus_json, summary, plan, _ = entry
            try:
                focus = json.loads(focus_json)
            except Exception:
                focus = []
            mood_color = "#34d399" if mood >= 7 else ("#fbbf24" if mood >= 4 else "#f87171")
            with st.expander(f"📅  {date}  ·  Mood {mood}/10  ·  Energy {energy}/10"):
                cols = st.columns(4)
                with cols[0]:
                    st.metric("Mood", f"{mood}/10")
                with cols[1]:
                    st.metric("Energy", f"{energy}/10")
                with cols[2]:
                    st.metric("Focus", f"{focus_sc}/10")
                with cols[3]:
                    st.metric("Stress", f"{stress}/10")
                st.markdown(f"{''.join(f'<span class=\"gb-tag\">{f}</span>' for f in focus)}", unsafe_allow_html=True)
                if summary:
                    st.markdown("**AI Analysis:**")
                    st.markdown(f'<div class="gb-card-accent">{summary}</div>', unsafe_allow_html=True)
                if plan:
                    st.markdown("**Tomorrow's Plan:**")
                    st.markdown(f'<div class="gb-card-green">{plan}</div>', unsafe_allow_html=True)


def page_chat():
    profile = get_profile()
    st.markdown("## Chat with GrowBuddy")

    col_chat, col_controls = st.columns([4, 1])
    with col_controls:
        if st.button("Clear Chat"):
            clear_chat_history()
            if "chat_input" in st.session_state:
                del st.session_state["chat_input"]
            st.rerun()

    # Display history
    history = get_chat_history(limit=40)
    chat_container = st.container()
    with chat_container:
        if not history:
            st.markdown(f"""
            <div class="gb-card" style="text-align:center; padding:32px;">
                <div style="font-size:28px; margin-bottom:10px;">💬</div>
                <div style="font-size:15px; font-weight:600; color:var(--text);">Start a conversation</div>
                <div style="color:var(--text-dim); font-size:13px; margin-top:6px;">
                    Ask for advice, reflect on your day, discuss your goals, or just vent.
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            for role, msg in history:
                if role == "user":
                    st.markdown(f'<div class="gb-chat-user">{msg}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="gb-chat-ai">{msg}</div>', unsafe_allow_html=True)

    # Input
    st.markdown("<br>", unsafe_allow_html=True)
    with st.form("chat_form", clear_on_submit=True):
        user_input = st.text_input(
            "Message",
            placeholder="Ask anything — goals, emotions, advice, accountability...",
            label_visibility="collapsed"
        )
        send = st.form_submit_button("Send →", use_container_width=True)

    if send and user_input.strip():
        save_chat_message("user", user_input)
        context_rows = get_recent_context()
        context_str = build_context_string(context_rows)
        mem_str = build_memory_context()
        current_history = get_chat_history(limit=20)

        with st.spinner("GrowBuddy is thinking..."):
            chat_prompt = prompt_chat(user_input, profile, context_str, mem_str, current_history)
            response = call_ollama(chat_prompt)

        save_chat_message("assistant", response)
        st.rerun()


def page_goals():
    st.markdown("## Goals")
    tabs = st.tabs(["📌 Active Goals", "✅ Completed", "➕ Add Goal"])

    with tabs[0]:
        goals = get_goals(status="active")
        if not goals:
            st.markdown('<div class="gb-card" style="text-align:center; color:var(--text-dim); padding:32px;">No active goals. Add one in the \'Add Goal\' tab.</div>', unsafe_allow_html=True)
        else:
            for g in goals:
                g_id, title, desc, g_type, priority, status, progress, deadline, created = g
                p_color = "#f87171" if priority == "high" else ("#fbbf24" if priority == "medium" else "#6b7a99")
                type_color = {"long": "var(--accent2)", "short": "var(--teal)", "monthly": "var(--amber)", "weekly": "var(--green)"}.get(g_type, "var(--text-dim)")

                with st.expander(f"  {title}  ·  {progress}%", expanded=False):
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.markdown(f"""
                        <div style="margin-bottom:10px;">
                            <span class="gb-tag">{g_type.capitalize()} term</span>
                            <span style="font-size:11px; color:{p_color}; font-weight:600; text-transform:uppercase; margin-left:8px;">{priority} priority</span>
                            {f'<span style="font-size:12px; color:var(--text-dim); margin-left:8px;">Due: {deadline}</span>' if deadline else ''}
                        </div>
                        """, unsafe_allow_html=True)
                        if desc:
                            st.markdown(f'<div style="color:var(--text-dim); font-size:13px; margin-bottom:10px;">{desc}</div>', unsafe_allow_html=True)
                        st.markdown(f"""
                        <div class="gb-goal-progress-bg">
                            <div class="gb-goal-progress-fill" style="width:{progress}%;"></div>
                        </div>
                        <div style="font-size:11px; color:var(--text-dim); margin-top:4px; text-align:right;">{progress}%</div>
                        """, unsafe_allow_html=True)
                    with col2:
                        new_progress = st.slider("Progress %", 0, 100, progress, key=f"prog_{g_id}")
                        if st.button("Update", key=f"upd_{g_id}"):
                            update_goal_progress(g_id, new_progress)
                            st.rerun()
                        if st.button("✅ Complete", key=f"done_{g_id}"):
                            update_goal_progress(g_id, 100, status="completed")
                            st.rerun()
                        if st.button("🗑️ Delete", key=f"del_{g_id}"):
                            delete_goal(g_id)
                            st.rerun()

    with tabs[1]:
        completed = get_goals(status="completed")
        if not completed:
            st.markdown('<div class="gb-card" style="text-align:center; color:var(--text-dim);">No completed goals yet.</div>', unsafe_allow_html=True)
        else:
            for g in completed:
                g_id, title, desc, g_type, priority, status, progress, deadline, created = g
                st.markdown(f"""
                <div class="gb-card-green" style="padding:14px 18px;">
                    <span style="font-size:14px; font-weight:600;">✅ {title}</span>
                    <span style="float:right; font-size:12px; color:var(--text-dim);">{created[:10]}</span>
                    {'<div style="color:var(--text-dim); font-size:12px; margin-top:4px;">' + desc + '</div>' if desc else ''}
                </div>
                """, unsafe_allow_html=True)

    with tabs[2]:
        with st.form("add_goal_form"):
            title = st.text_input("Goal Title", placeholder="e.g., Complete final year project by May 2025")
            desc = st.text_area("Description (optional)", placeholder="What does success look like?", height=80)
            col1, col2, col3 = st.columns(3)
            with col1:
                g_type = st.selectbox("Timeline", ["short", "long", "monthly", "weekly"])
            with col2:
                priority = st.selectbox("Priority", ["high", "medium", "low"])
            with col3:
                deadline = st.text_input("Deadline (YYYY-MM-DD)", placeholder="2025-12-31")
            if st.form_submit_button("Add Goal", use_container_width=True):
                if title.strip():
                    add_goal(title, desc, g_type, priority, deadline)
                    st.success(f"Goal '{title}' added!")
                    st.rerun()
                else:
                    st.warning("Please enter a goal title.")


def page_memory():
    st.markdown("## Memory")
    st.markdown("""
    <div class="gb-card" style="padding:14px 18px; margin-bottom:20px;">
        <div style="font-size:13px; color:var(--text-dim);">
            GrowBuddy's memory system stores key facts about you — automatically extracted from your journals.
            <strong style="color:var(--text);">Permanent memory</strong> persists indefinitely.
            <strong style="color:var(--text);">Temporary memory</strong> expires after 7 days.
        </div>
    </div>
    """, unsafe_allow_html=True)

    tabs = st.tabs(["🧠 Permanent Memory", "⏳ Temporary Memory", "➕ Add Memory"])

    with tabs[0]:
        memories = get_permanent_memories()
        if not memories:
            st.markdown('<div class="gb-card" style="text-align:center; color:var(--text-dim); padding:28px;">No permanent memories yet. They\'ll be extracted automatically from your journal entries.</div>', unsafe_allow_html=True)
        else:
            by_cat = {}
            for mem_id, cat, content, created in memories:
                by_cat.setdefault(cat, []).append((mem_id, content, created))

            for cat, items in sorted(by_cat.items()):
                st.markdown(f'<div class="gb-section-label" style="margin-top:16px;">{cat.capitalize()}</div>', unsafe_allow_html=True)
                for mem_id, content, created in items:
                    col1, col2 = st.columns([6, 1])
                    with col1:
                        st.markdown(f"""
                        <div class="gb-memory-item">
                            {content}
                            <div style="font-size:11px; color:var(--text-muted); margin-top:4px;">{created[:10]}</div>
                        </div>
                        """, unsafe_allow_html=True)
                    with col2:
                        if st.button("🗑️", key=f"delmem_{mem_id}", help="Delete memory"):
                            delete_permanent_memory(mem_id)
                            st.rerun()

    with tabs[1]:
        cleanup_expired_temp()
        temps = get_temp_memories()
        if not temps:
            st.markdown('<div class="gb-card" style="text-align:center; color:var(--text-dim); padding:28px;">No active temporary memories.</div>', unsafe_allow_html=True)
        else:
            for t_id, content, expires_at in temps:
                expires = expires_at[:10] if expires_at else "unknown"
                st.markdown(f"""
                <div class="gb-memory-item">
                    {content}
                    <div style="font-size:11px; color:var(--text-muted); margin-top:4px;">Expires: {expires}</div>
                </div>
                """, unsafe_allow_html=True)

    with tabs[2]:
        with st.form("add_mem_form"):
            cat = st.selectbox("Category", ["goals", "struggles", "habits", "patterns", "preferences", "achievements", "general"])
            content = st.text_area("Memory content", placeholder="e.g., 'I want to become a data scientist'", height=80)
            if st.form_submit_button("Save Memory", use_container_width=True):
                if content.strip():
                    add_permanent_memory(cat, content)
                    st.success("Memory saved!")
                    st.rerun()


def page_analytics():
    st.markdown("## Analytics")
    entries = get_all_entries()
    if len(entries) < 3:
        st.info("Add at least 3 journal entries to see analytics.")
        return

    try:
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
    except ImportError:
        import subprocess, sys
        with st.spinner("Installing Plotly into current Python environment..."):
            subprocess.check_call([sys.executable, "-m", "pip", "install", "plotly", "--quiet"])
        try:
            import plotly.graph_objects as go
            from plotly.subplots import make_subplots
            st.success("Plotly installed! Reloading...")
            st.rerun()
        except ImportError:
            st.error("Plotly installation failed. Run manually: `pip install plotly` in the same terminal you use to run Streamlit.")
            return

    recent = list(reversed(entries[:30]))
    dates = [e[0] for e in recent]
    moods = [e[1] for e in recent]
    energies = [e[2] for e in recent]
    focus_scores = [e[3] for e in recent]
    stress_levels = [e[4] for e in recent]

    chart_cfg = dict(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="DM Sans", color="#6b7a99"),
        margin=dict(l=0, r=0, t=40, b=0),
        height=260,
        xaxis=dict(gridcolor='rgba(42,50,72,0.5)', showgrid=True, tickfont=dict(size=11)),
        yaxis=dict(gridcolor='rgba(42,50,72,0.5)', showgrid=True, range=[0, 11], tickfont=dict(size=11)),
        legend=dict(bgcolor='rgba(0,0,0,0)', bordercolor='rgba(0,0,0,0)')
    )

    # Summary stats
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Avg Mood", f"{round(sum(moods)/len(moods),1)}/10")
    with col2:
        st.metric("Avg Energy", f"{round(sum(energies)/len(energies),1)}/10")
    with col3:
        st.metric("Avg Focus", f"{round(sum(focus_scores)/len(focus_scores),1)}/10")
    with col4:
        st.metric("Avg Stress", f"{round(sum(stress_levels)/len(stress_levels),1)}/10")

    st.markdown("<br>", unsafe_allow_html=True)

    # Mood & Energy chart
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=dates, y=moods, name="Mood",
                              line=dict(color="#7c6af7", width=2.5),
                              fill='tozeroy', fillcolor='rgba(124,106,247,0.07)'))
    fig1.add_trace(go.Scatter(x=dates, y=energies, name="Energy",
                              line=dict(color="#34d399", width=2)))
    fig1.update_layout(title=dict(text="Mood & Energy Trends", font=dict(size=14)), **chart_cfg)
    st.plotly_chart(fig1, use_container_width=True)

    col_a, col_b = st.columns(2)
    with col_a:
        # Focus vs Stress
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=dates, y=focus_scores, name="Focus",
                                  line=dict(color="#22d3ee", width=2)))
        fig2.add_trace(go.Scatter(x=dates, y=stress_levels, name="Stress",
                                  line=dict(color="#f87171", width=2, dash='dot')))
        fig2.update_layout(title=dict(text="Focus vs Stress", font=dict(size=13)), **chart_cfg)
        st.plotly_chart(fig2, use_container_width=True)

    with col_b:
        # Focus area distribution
        all_focus = []
        for e in entries:
            try:
                fa = json.loads(e[6])
                all_focus.extend(fa)
            except Exception:
                pass
        if all_focus:
            from collections import Counter
            counts = Counter(all_focus).most_common(8)
            labels = [c[0] for c in counts]
            values = [c[1] for c in counts]
            fig3 = go.Figure(go.Bar(
                x=values, y=labels,
                orientation='h',
                marker=dict(
                    color=values,
                    colorscale=[[0, '#2a3248'], [1, '#7c6af7']]
                )
            ))
            fig3.update_layout(
                title=dict(text="Focus Area Distribution", font=dict(size=13)),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(family="DM Sans", color="#6b7a99"),
                margin=dict(l=0, r=0, t=40, b=0),
                height=260,
                xaxis=dict(gridcolor='rgba(42,50,72,0.5)'),
                yaxis=dict(gridcolor='rgba(42,50,72,0.5)')
            )
            st.plotly_chart(fig3, use_container_width=True)


def page_settings():
    profile = get_profile()
    st.markdown("## Settings")

    tabs = st.tabs(["👤 Profile", "🤖 AI Settings", "🗃️ Database", "📤 Export"])

    with tabs[0]:
        with st.form("profile_form"):
            name = st.text_input("Your Name", value=profile["name"])
            goal = st.text_area(
                "Primary Goal",
                value=profile["goal"],
                placeholder="e.g., Get placed in a data science role by July 2025, complete my final year project...",
                height=90
            )
            col1, col2, col3 = st.columns(3)
            with col1:
                branch = st.text_input("Branch", value=profile.get("branch", "B.Tech AIDS"))
            with col2:
                college = st.text_input("College", value=profile.get("college", "LNCT, Bhopal"))
            with col3:
                year = st.text_input("Year", value=profile.get("year", "Final Year"))
            if st.form_submit_button("Save Profile", use_container_width=True):
                update_profile(name=name, goal=goal, branch=branch, college=college, year=year)
                st.success("Profile updated!")

    with tabs[1]:
        with st.form("ai_form"):
            personality = st.selectbox(
                "AI Personality Style",
                ["mentor", "therapist", "coach", "friend"],
                index=["mentor", "therapist", "coach", "friend"].index(profile.get("ai_personality", "mentor")),
                help="Controls how GrowBuddy's AI speaks to you"
            )
            st.markdown("""
            <div class="gb-card" style="margin-top:8px; font-size:13px; color:var(--text-dim);">
                <strong style="color:var(--text);">Mentor</strong> — Strategic, insightful, and honest feedback<br>
                <strong style="color:var(--text);">Therapist</strong> — Warm, reflective, and non-judgmental<br>
                <strong style="color:var(--text);">Coach</strong> — Direct, accountability-focused, action-oriented<br>
                <strong style="color:var(--text);">Friend</strong> — Casual, supportive, and genuine
            </div>
            """, unsafe_allow_html=True)
            if st.form_submit_button("Save AI Settings", use_container_width=True):
                update_profile(ai_personality=personality)
                st.success("AI settings updated!")

        st.markdown("### 🚀 Auto-Start Setup (Windows)")
        st.markdown("""
        <div class="gb-card">
            <div style="font-size:13px; color:var(--text-dim); line-height:1.8;">
                To open GrowBuddy automatically every morning:<br>
                1. Open <strong style="color:var(--text);">Task Scheduler</strong> in Windows<br>
                2. Create Basic Task → Name: <strong>GrowBuddy Morning</strong><br>
                3. Trigger: Daily at 7:00 AM<br>
                4. Action: Start program → <code>cmd.exe</code><br>
                5. Arguments: <code>/c start http://localhost:8501</code><br>
                6. Also create a startup task to run: <code>ollama serve</code>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with tabs[2]:
        conn = get_db()
        c = conn.cursor()
        c.execute("SELECT COUNT(*) FROM journals")
        j_count = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM permanent_memory")
        m_count = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM goals")
        g_count = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM chat_history")
        ch_count = c.fetchone()[0]
        conn.close()

        st.markdown(f"""
        <div class="gb-card">
            <div class="gb-section-label">Database Statistics</div>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
                <div>📓 Journal Entries: <strong style="color:var(--accent2);">{j_count}</strong></div>
                <div>🧠 Memories: <strong style="color:var(--accent2);">{m_count}</strong></div>
                <div>🎯 Goals: <strong style="color:var(--accent2);">{g_count}</strong></div>
                <div>💬 Chat Messages: <strong style="color:var(--accent2);">{ch_count}</strong></div>
            </div>
            <div style="margin-top:12px; font-size:12px; color:var(--text-muted);">Path: {DB_PATH.absolute()}</div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🧹 Clean Expired Temp Memories"):
            cleanup_expired_temp()
            st.success("Expired memories cleaned.")

    with tabs[3]:
        st.markdown('<div class="gb-section-label">Export Your Data</div>', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📥 Export Journals (JSON)", use_container_width=True):
                entries = get_all_entries()
                data = [
                    {"date": e[0], "mood": e[1], "energy": e[2], "summary": e[7]}
                    for e in entries
                ]
                st.download_button(
                    "Download journals.json",
                    data=json.dumps(data, indent=2),
                    file_name="growbuddy_journals.json",
                    mime="application/json"
                )
        with col2:
            if st.button("📥 Export Memories (JSON)", use_container_width=True):
                memories = get_permanent_memories()
                data = [{"id": m[0], "category": m[1], "content": m[2], "created": m[3]} for m in memories]
                st.download_button(
                    "Download memories.json",
                    data=json.dumps(data, indent=2),
                    file_name="growbuddy_memories.json",
                    mime="application/json"
                )


# ── Main Navigation ───────────────────────────────────────────────────────────
def main():
    init_db()

    pages = {
        "🏠  Dashboard": page_dashboard,
        "📓  Journal": page_journal,
        "💬  Chat": page_chat,
        "🎯  Goals": page_goals,
        "🧠  Memory": page_memory,
        "📊  Analytics": page_analytics,
        "⚙️  Settings": page_settings,
    }

    with st.sidebar:
        st.markdown("""
        <div style="padding: 24px 16px 16px;">
            <div style="display:flex; align-items:center; gap:10px; margin-bottom:4px;">
                <span style="font-size:22px;">🌱</span>
                <span style="font-family:'Playfair Display',serif; font-size:20px; font-weight:700; color:var(--text);">GrowBuddy</span>
            </div>
            <div style="font-size:11px; color:var(--text-muted); font-weight:500; letter-spacing:0.5px; padding-left:32px;">
                Personal Growth OS
            </div>
        </div>
        <hr style="border:none; border-top:1px solid var(--border); margin: 0 16px 12px;">
        """, unsafe_allow_html=True)

        selected = st.radio(
            "Navigation",
            list(pages.keys()),
            label_visibility="collapsed"
        )

        profile = get_profile()
        streak = profile["streak"]
        all_e = get_all_entries()
        total_entries = len(all_e)

        st.markdown(f"""
        <div style="margin-top:auto; padding:16px; border-top:1px solid var(--border); position:absolute; bottom:0; left:0; right:0;">
        """, unsafe_allow_html=True)

    pages[selected]()


if __name__ == "__main__":
    main()