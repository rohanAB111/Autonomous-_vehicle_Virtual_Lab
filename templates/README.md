# SAKEC Autonomous Vehicles — Interactive Gamified Learning Platform
**Institution:** Shah & Anchor Kutchhi Engineering College (SAKEC), Chembur, Mumbai  
**Course:** Autonomous Vehicles (University of Mumbai — Final Year BE, Sem VIII)  
**Developed by:** Dr. Rohan Borgalli  

## Features
- **6 Interactive HTML5 Canvas Gamified Missions** aligned with all 6 University of Mumbai modules:
  1. SAE Autonomy Classifier & ODD Scenario Simulator
  2. Sensor Rig Builder & Weather Kalman Fusion Lab (Camera, LiDAR, mmWave Radar, V2X)
  3. CAN Bus Arbitration & FlexRay TDMA Protocol Debugger
  4. YOLO Perception (Confidence/NMS Tuner) & 2D LiDAR SLAM Arena
  5. Live 60 FPS PID Path-Tracking & Lane-Keeping Challenge
  6. DragonFly Pipeline Latency Architect & Autonomous Space Rover Mission
- **Role-Based Access:** Admin, Faculty, and Student portals.
- **Strict Quiz Engine:** 5 MCQs per module (30 total), shuffled options per attempt, **zero pre-selected answers**, server-side grading.
- **Learning Reflections:** Structured post-module reflection saved to Supabase for faculty review.
- **Dual-Mode Database:** Uses **Supabase PostgreSQL** in production (Render) and automatically falls back to local SQLite if `.env` keys are omitted during local testing.

## Default Accounts (Auto-Seeded on Startup)
| Role | Username | Password |
| :--- | :--- | :--- |
| **Admin** | `admin` | `Sakec@Admin2026` |
| **Faculty** | `dr.rohan` | `Sakec@Faculty2026` |
| **Student** | `student1` | `Sakec@Student2026` |

## Deploy on Render + Supabase (5 Minutes)
1. **Supabase:** Create a free project at supabase.com -> open **SQL Editor** -> paste and run `supabase_schema.sql`.
2. **GitHub:** Push this folder to a GitHub repository.
3. **Render:** Go to render.com -> **New +** -> **Web Service** -> connect your repo.
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
   - Environment Variables:
     - `SECRET_KEY`: any random string
     - `SUPABASE_URL`: your Supabase Project URL
     - `SUPABASE_KEY`: your Supabase `service_role` key
4. Click **Deploy Web Service**.

## Local Testing
```bash
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000` in your browser.
