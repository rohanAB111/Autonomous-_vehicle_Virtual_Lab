import json
import os
import sqlite3
from datetime import datetime, timezone
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash

load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL", "").strip()
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "").strip()
USE_SUPABASE = bool(SUPABASE_URL and SUPABASE_KEY and "YOUR_PROJECT_ID" not in SUPABASE_URL)

supabase = None
if USE_SUPABASE:
    from supabase import create_client
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

SQLITE_PATH = os.environ.get("LOCAL_DB_PATH", "local_dev.db")


def _sqlite_conn():
    conn = sqlite3.connect(SQLITE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_local_db():
    if USE_SUPABASE:
        return
    conn = _sqlite_conn()
    c = conn.cursor()
    c.executescript("""
        CREATE TABLE IF NOT EXISTS av_users (
            username TEXT PRIMARY KEY,
            full_name TEXT NOT NULL,
            role TEXT NOT NULL,
            department TEXT DEFAULT 'EXTC',
            roll_no TEXT DEFAULT '',
            password_hash TEXT NOT NULL,
            xp INTEGER DEFAULT 0,
            created_at TEXT
        );
        CREATE TABLE IF NOT EXISTS av_modules (
            module_id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            badge_name TEXT NOT NULL,
            is_unlocked INTEGER DEFAULT 1
        );
        CREATE TABLE IF NOT EXISTS av_mission_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            module_id INTEGER NOT NULL,
            score_metric TEXT DEFAULT 'Completed',
            completed_at TEXT
        );
        CREATE TABLE IF NOT EXISTS av_quiz_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            module_id INTEGER NOT NULL,
            score INTEGER NOT NULL,
            total_questions INTEGER DEFAULT 5,
            passed INTEGER NOT NULL,
            answers_json TEXT NOT NULL,
            attempted_at TEXT
        );
        CREATE TABLE IF NOT EXISTS av_reflections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            module_id INTEGER NOT NULL,
            key_takeaway TEXT NOT NULL,
            engineering_tradeoff TEXT NOT NULL,
            remaining_doubt TEXT DEFAULT '',
            submitted_at TEXT
        );
    """)
    modules = [
        (1, "Introduction & SAE Levels of Autonomy", "Autonomy Navigator", 1),
        (2, "Sensors, Sensor Fusion & V2X", "Sensor Fusion Specialist", 1),
        (3, "In-Vehicle Communication & AV OS", "Bus Protocol Engineer", 1),
        (4, "Deep Learning Perception, GNSS & SLAM", "Perception & SLAM Architect", 1),
        (5, "Planning, Routing & Feedback Control", "Motion Control Pilot", 1),
        (6, "DragonFly, Space Rovers & YOLO Pipelines", "Autonomous Systems Master", 1),
    ]
    for m in modules:
        c.execute("INSERT OR IGNORE INTO av_modules VALUES (?, ?, ?, ?)", m)
    conn.commit()
    conn.close()


def seed_default_accounts():
    init_local_db()
    defaults = [
        ("admin", "System Administrator", "admin", "EXTC", "ADMIN-01", "Sakec@Admin2026"),
        ("dr.rohan", "Dr. Rohan Borgalli", "faculty", "EXTC", "FAC-01", "Sakec@Faculty2026"),
        ("student1", "Demo Final Year Student", "student", "EXTC", "BE-EXTC-01", "Sakec@Student2026"),
    ]
    for username, full_name, role, dept, roll_no, raw_pw in defaults:
        if not get_user(username):
            create_user(username, full_name, role, dept, roll_no, raw_pw)


def get_user(username: str):
    if USE_SUPABASE:
        res = supabase.table("av_users").select("*").eq("username", username).execute()
        return res.data[0] if res.data else None
    conn = _sqlite_conn()
    row = conn.execute("SELECT * FROM av_users WHERE username = ?", (username,)).fetchone()
    conn.close()
    return dict(row) if row else None


def authenticate_user(username: str, password: str):
    user = get_user(username.strip())
    if user and check_password_hash(user["password_hash"], password):
        return user
    return None


def create_user(username: str, full_name: str, role: str, department: str, roll_no: str, password: str):
    pw_hash = generate_password_hash(password)
    if USE_SUPABASE:
        return supabase.table("av_users").insert({
            "username": username.strip(),
            "full_name": full_name.strip(),
            "role": role,
            "department": department.strip() or "EXTC",
            "roll_no": roll_no.strip(),
            "password_hash": pw_hash,
            "xp": 0,
        }).execute()
    conn = _sqlite_conn()
    conn.execute(
        "INSERT INTO av_users (username, full_name, role, department, roll_no, password_hash, xp, created_at) VALUES (?, ?, ?, ?, ?, ?, 0, ?)",
        (username.strip(), full_name.strip(), role, department.strip() or "EXTC", roll_no.strip(), pw_hash, datetime.now(timezone.utc).isoformat()),
    )
    conn.commit()
    conn.close()


def get_modules():
    if USE_SUPABASE:
        res = supabase.table("av_modules").select("*").order("module_id").execute()
        return res.data or []
    conn = _sqlite_conn()
    rows = conn.execute("SELECT * FROM av_modules ORDER BY module_id").fetchall()
    conn.close()
    return [{"module_id": r["module_id"], "title": r["title"], "badge_name": r["badge_name"], "is_unlocked": bool(r["is_unlocked"])} for r in rows]


def toggle_module_lock(module_id: int, is_unlocked: bool):
    if USE_SUPABASE:
        supabase.table("av_modules").update({"is_unlocked": is_unlocked}).eq("module_id", module_id).execute()
        return
    conn = _sqlite_conn()
    conn.execute("UPDATE av_modules SET is_unlocked = ? WHERE module_id = ?", (1 if is_unlocked else 0, module_id))
    conn.commit()
    conn.close()


def add_xp(username: str, delta: int):
    user = get_user(username)
    if not user:
        return 0
    new_xp = max(0, (user.get("xp") or 0) + delta)
    if USE_SUPABASE:
        supabase.table("av_users").update({"xp": new_xp}).eq("username", username).execute()
    else:
        conn = _sqlite_conn()
        conn.execute("UPDATE av_users SET xp = ? WHERE username = ?", (new_xp, username))
        conn.commit()
        conn.close()
    return new_xp


def log_mission_completion(username: str, module_id: int, score_metric: str = "Completed"):
    # Check if already completed to avoid infinite XP farming
    already = False
    if USE_SUPABASE:
        try:
            res = supabase.table("av_mission_logs").select("id").eq("username", username).eq("module_id", module_id).execute()
            already = bool(res.data)
            supabase.table("av_mission_logs").insert({
                "username": username,
                "module_id": module_id,
                "score_metric": score_metric,
            }).execute()
        except Exception:
            already = False
    else:
        conn = _sqlite_conn()
        row = conn.execute("SELECT id FROM av_mission_logs WHERE username = ? AND module_id = ?", (username, module_id)).fetchone()
        already = bool(row)
        conn.execute(
            "INSERT INTO av_mission_logs (username, module_id, score_metric, completed_at) VALUES (?, ?, ?, ?)",
            (username, module_id, score_metric, datetime.now(timezone.utc).isoformat()),
        )
        conn.commit()
        conn.close()
    xp_gain = 0 if already else 50
    if xp_gain:
        add_xp(username, xp_gain)
    return xp_gain


def save_quiz_attempt(username: str, module_id: int, score: int, total: int, passed: bool, answers_json: list):
    if USE_SUPABASE:
        supabase.table("av_quiz_attempts").insert({
            "username": username,
            "module_id": module_id,
            "score": score,
            "total_questions": total,
            "passed": passed,
            "answers_json": answers_json,
        }).execute()
    else:
        conn = _sqlite_conn()
        conn.execute(
            "INSERT INTO av_quiz_attempts (username, module_id, score, total_questions, passed, answers_json, attempted_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (username, module_id, score, total, 1 if passed else 0, json.dumps(answers_json), datetime.now(timezone.utc).isoformat()),
        )
        conn.commit()
        conn.close()
    xp_gain = score * 20 + (50 if passed else 0)
    add_xp(username, xp_gain)
    return xp_gain


def save_reflection(username: str, module_id: int, key_takeaway: str, engineering_tradeoff: str, remaining_doubt: str):
    if USE_SUPABASE:
        supabase.table("av_reflections").insert({
            "username": username,
            "module_id": module_id,
            "key_takeaway": key_takeaway.strip(),
            "engineering_tradeoff": engineering_tradeoff.strip(),
            "remaining_doubt": remaining_doubt.strip(),
        }).execute()
    else:
        conn = _sqlite_conn()
        conn.execute(
            "INSERT INTO av_reflections (username, module_id, key_takeaway, engineering_tradeoff, remaining_doubt, submitted_at) VALUES (?, ?, ?, ?, ?, ?)",
            (username, module_id, key_takeaway.strip(), engineering_tradeoff.strip(), remaining_doubt.strip(), datetime.now(timezone.utc).isoformat()),
        )
        conn.commit()
        conn.close()
    add_xp(username, 30)


def get_student_progress(username: str):
    if USE_SUPABASE:
        attempts = supabase.table("av_quiz_attempts").select("*").eq("username", username).order("attempted_at", desc=True).execute().data or []
        reflections = supabase.table("av_reflections").select("*").eq("username", username).order("submitted_at", desc=True).execute().data or []
        missions = []
        try:
            missions = supabase.table("av_mission_logs").select("module_id").eq("username", username).execute().data or []
        except Exception:
            missions = []
    else:
        conn = _sqlite_conn()
        attempts = [dict(r) for r in conn.execute("SELECT * FROM av_quiz_attempts WHERE username = ? ORDER BY id DESC", (username,)).fetchall()]
        reflections = [dict(r) for r in conn.execute("SELECT * FROM av_reflections WHERE username = ? ORDER BY id DESC", (username,)).fetchall()]
        missions = [dict(r) for r in conn.execute("SELECT module_id FROM av_mission_logs WHERE username = ?", (username,)).fetchall()]
        conn.close()

    best_scores = {}
    for a in attempts:
        mid = a["module_id"]
        if mid not in best_scores or a["score"] > best_scores[mid]:
            best_scores[mid] = a["score"]
    reflected_modules = {r["module_id"] for r in reflections}
    completed_missions = {m["module_id"] for m in missions}
    return best_scores, reflected_modules, completed_missions, attempts, reflections


def get_faculty_analytics():
    if USE_SUPABASE:
        students = supabase.table("av_users").select("username, full_name, roll_no, department, xp").eq("role", "student").order("xp", desc=True).execute().data or []
        attempts = supabase.table("av_quiz_attempts").select("*").order("attempted_at", desc=True).execute().data or []
        reflections = supabase.table("av_reflections").select("*").order("submitted_at", desc=True).execute().data or []
    else:
        conn = _sqlite_conn()
        students = [dict(r) for r in conn.execute("SELECT username, full_name, roll_no, department, xp FROM av_users WHERE role = 'student' ORDER BY xp DESC").fetchall()]
        attempts = [dict(r) for r in conn.execute("SELECT * FROM av_quiz_attempts ORDER BY id DESC").fetchall()]
        reflections = [dict(r) for r in conn.execute("SELECT * FROM av_reflections ORDER BY id DESC").fetchall()]
        conn.close()
    return students, attempts, reflections


def compute_autonomy_level(passed_count: int):
    level = min(5, passed_count)
    labels = {
        0: "Level 0 — Manual Driver",
        1: "Level 1 — Driver Assistance",
        2: "Level 2 — Partial Automation",
        3: "Level 3 — Conditional Automation",
        4: "Level 4 — High Automation",
        5: "Level 5 — Full Autonomy Master",
    }
    return level, labels[level]
