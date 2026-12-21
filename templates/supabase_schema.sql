-- SAKEC Autonomous Vehicles Gamified Learning Platform
-- Developed by Dr. Rohan Borgalli
-- Run this script once in Supabase Dashboard -> SQL Editor

CREATE TABLE IF NOT EXISTS av_users (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('admin', 'faculty', 'student')),
    department TEXT DEFAULT 'EXTC',
    roll_no TEXT DEFAULT '',
    password_hash TEXT NOT NULL,
    xp INTEGER DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS av_modules (
    module_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    badge_name TEXT NOT NULL,
    is_unlocked BOOLEAN DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS av_mission_logs (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    username TEXT NOT NULL REFERENCES av_users(username) ON DELETE CASCADE,
    module_id INTEGER NOT NULL REFERENCES av_modules(module_id),
    score_metric TEXT DEFAULT 'Completed',
    completed_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS av_quiz_attempts (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    username TEXT NOT NULL REFERENCES av_users(username) ON DELETE CASCADE,
    module_id INTEGER NOT NULL REFERENCES av_modules(module_id),
    score INTEGER NOT NULL,
    total_questions INTEGER NOT NULL DEFAULT 5,
    passed BOOLEAN NOT NULL,
    answers_json JSONB NOT NULL,
    attempted_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS av_reflections (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    username TEXT NOT NULL REFERENCES av_users(username) ON DELETE CASCADE,
    module_id INTEGER NOT NULL REFERENCES av_modules(module_id),
    key_takeaway TEXT NOT NULL,
    engineering_tradeoff TEXT NOT NULL,
    remaining_doubt TEXT DEFAULT '',
    submitted_at TIMESTAMPTZ DEFAULT NOW()
);

INSERT INTO av_modules (module_id, title, badge_name, is_unlocked) VALUES
(1, 'Introduction & SAE Levels of Autonomy', 'Autonomy Navigator', TRUE),
(2, 'Sensors, Sensor Fusion & V2X', 'Sensor Fusion Specialist', TRUE),
(3, 'In-Vehicle Communication & AV OS', 'Bus Protocol Engineer', TRUE),
(4, 'Deep Learning Perception, GNSS & SLAM', 'Perception & SLAM Architect', TRUE),
(5, 'Planning, Routing & Feedback Control', 'Motion Control Pilot', TRUE),
(6, 'DragonFly, Space Rovers & YOLO Pipelines', 'Autonomous Systems Master', TRUE)
ON CONFLICT (module_id) DO NOTHING;
