import csv
import io
import os
import traceback
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, Response, jsonify, send_from_directory
from dotenv import load_dotenv

import db
import quiz_engine
import module_content

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "sakec-av-gamified-secret-2026")

try:
    db.seed_default_accounts()
except Exception as e:
    print(f"[Startup Warning] Could not seed default accounts: {e}")


def login_required(roles=None):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if "username" not in session:
                return redirect(url_for("login"))
            if roles and session.get("role") not in roles:
                flash("Access denied for your role.", "danger")
                return redirect(url_for("dashboard_redirect"))
            return f(*args, **kwargs)
        return wrapper
    return decorator


@app.route("/")
def index():
    return redirect(url_for("dashboard_redirect") if "username" in session else url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = db.authenticate_user(username, password)
        if user:
            session["username"] = user["username"]
            session["full_name"] = user["full_name"]
            session["role"] = user["role"]
            return redirect(url_for("dashboard_redirect"))
        flash("Invalid username or password.", "danger")
    return render_template("login.html", db_mode="Supabase" if db.USE_SUPABASE else "Local SQLite")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        full_name = request.form.get("full_name", "").strip()
        roll_no = request.form.get("roll_no", "").strip()
        department = request.form.get("department", "EXTC").strip() or "EXTC"
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not username or not full_name or not password:
            flash("Please fill in all required fields.", "danger")
        elif len(password) < 6:
            flash("Password must be at least 6 characters long.", "danger")
        elif password != confirm_password:
            flash("Passwords do not match.", "danger")
        elif db.get_user(username):
            flash(f"Username '{username}' is already taken. Please choose another.", "danger")
        else:
            try:
                db.create_user(username, full_name, "student", department, roll_no, password)
                flash("Student account created successfully! Please sign in.", "success")
                return redirect(url_for("login"))
            except Exception as e:
                flash(f"Could not create account: {e}", "danger")
    return render_template("register.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required()
def dashboard_redirect():
    role = session.get("role")
    if role == "admin":
        return redirect(url_for("admin_dashboard"))
    if role == "faculty":
        return redirect(url_for("faculty_dashboard"))
    return redirect(url_for("student_dashboard"))


@app.route("/student")
@login_required(roles=["student", "faculty", "admin"])
def student_dashboard():
    user = db.get_user(session["username"])
    modules = db.get_modules()
    best_scores, reflected_modules, completed_missions, _, _ = db.get_student_progress(session["username"])
    passed_count = sum(1 for s in best_scores.values() if s >= 3)
    level, level_label = db.compute_autonomy_level(passed_count)
    return render_template(
        "student_dashboard.html",
        user=user,
        modules=modules,
        best_scores=best_scores,
        reflected_modules=reflected_modules,
        completed_missions=completed_missions,
        level=level,
        level_label=level_label,
        passed_count=passed_count,
    )


@app.route("/api/complete_mission", methods=["POST"])
@login_required(roles=["student", "faculty", "admin"])
def api_complete_mission():
    data = request.get_json(silent=True) or {}
    module_id = int(data.get("module_id", 0))
    metric = str(data.get("metric", "Completed"))[:80]
    if module_id not in range(1, 7):
        return jsonify({"ok": False, "error": "Invalid module_id"}), 400
    xp_gain = db.log_mission_completion(session["username"], module_id, metric)
    user = db.get_user(session["username"])
    return jsonify({"ok": True, "xp_gain": xp_gain, "total_xp": user["xp"] if user else 0})


@app.route("/download_notebook/<int:module_id>")
@login_required(roles=["student", "faculty", "admin"])
def download_notebook(module_id):
    content = module_content.MODULE_CONTENT.get(module_id)
    if not content:
        flash("Notebook not found.", "danger")
        return redirect(url_for("student_dashboard"))
    nb_dir = os.path.join(app.root_path, "colab_notebooks")
    return send_from_directory(nb_dir, content["notebook_file"], as_attachment=True)


@app.route("/module/<int:module_id>", methods=["GET", "POST"])
@login_required(roles=["student", "faculty", "admin"])
def module_view(module_id):
    try:
        modules = db.get_modules()
        module = next((m for m in modules if int(m["module_id"]) == int(module_id)), None)
        if not module:
            flash("Module not found.", "danger")
            return redirect(url_for("student_dashboard"))
        if not module.get("is_unlocked", True) and session.get("role") == "student":
            flash("This module is currently locked by faculty/admin.", "warning")
            return redirect(url_for("student_dashboard"))

        quiz_session_key = f"qstate_{module_id}"
        quiz_result = None

        if request.method == "POST":
            action = request.form.get("action")
            if action == "submit_quiz":
                compact_state = session.get(quiz_session_key)
                if not compact_state:
                    flash("Quiz session refreshed. Please answer the 5 questions.", "warning")
                    return redirect(url_for("module_view", module_id=module_id))

                shuffled_quiz = quiz_engine.hydrate_quiz(module_id, compact_state)
                result, err = quiz_engine.grade_quiz(shuffled_quiz, request.form)
                if err:
                    flash(err, "danger")
                else:
                    xp_gain = db.save_quiz_attempt(
                        session["username"], module_id, result["score"], result["total"], result["passed"], result["details"]
                    )
                    result["xp_gain"] = xp_gain
                    quiz_result = result
                    session.pop(quiz_session_key, None)

            elif action == "submit_reflection":
                takeaway = request.form.get("key_takeaway", "").strip()
                tradeoff = request.form.get("engineering_tradeoff", "").strip()
                doubt = request.form.get("remaining_doubt", "").strip()
                if not takeaway or not tradeoff:
                    flash("Please fill in both Key Takeaway and Engineering Trade-off.", "danger")
                else:
                    db.save_reflection(session["username"], module_id, takeaway, tradeoff, doubt)
                    flash("Learning reflection saved! (+30 XP)", "success")
                    return redirect(url_for("module_view", module_id=module_id))

        if quiz_session_key not in session:
            # Keep only current module's compact quiz state in session cookie
            for k in list(session.keys()):
                if k.startswith("qstate_") or k.startswith("quiz_mod_"):
                    session.pop(k, None)
            session[quiz_session_key] = quiz_engine.generate_compact_quiz_state(module_id)

        hydrated_quiz = quiz_engine.hydrate_quiz(module_id, session.get(quiz_session_key, []))

        m_content = module_content.MODULE_CONTENT.get(module_id, {})
        github_repo = os.environ.get("GITHUB_REPO", "").strip().strip("/")
        nb_file = m_content.get("notebook_file", "")
        if github_repo and nb_file:
            colab_url = f"https://colab.research.google.com/github/{github_repo}/blob/main/colab_notebooks/{nb_file}"
        else:
            colab_url = "https://colab.research.google.com/#create=true"

        return render_template(
            "module_view.html",
            module=module,
            content=m_content,
            colab_url=colab_url,
            has_github_repo=bool(github_repo),
            quiz=hydrated_quiz,
            quiz_result=quiz_result,
            sim_template=f"simulators/mod{module_id}.html",
        )
    except Exception as e:
        traceback.print_exc()
        flash(f"Error loading Module {module_id}: {e}", "danger")
        return redirect(url_for("student_dashboard"))


@app.route("/faculty")
@login_required(roles=["faculty", "admin"])
def faculty_dashboard():
    students, attempts, reflections = db.get_faculty_analytics()
    modules = {m["module_id"]: m["title"] for m in db.get_modules()}
    return render_template(
        "faculty_dashboard.html",
        students=students,
        attempts=attempts[:30],
        reflections=reflections[:30],
        modules=modules,
    )


@app.route("/faculty/export_csv")
@login_required(roles=["faculty", "admin"])
def export_csv():
    students, attempts, _ = db.get_faculty_analytics()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Username", "Full Name", "Roll No", "Department", "Total XP", "Quiz Attempts"])
    attempt_counts = {}
    for a in attempts:
        attempt_counts[a["username"]] = attempt_counts.get(a["username"], 0) + 1
    for s in students:
        writer.writerow([
            s["username"], s["full_name"], s["roll_no"], s["department"], s["xp"], attempt_counts.get(s["username"], 0)
        ])
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=sakec_av_progress.csv"},
    )


@app.route("/admin", methods=["GET", "POST"])
@login_required(roles=["admin"])
def admin_dashboard():
    if request.method == "POST":
        action = request.form.get("action")
        if action == "create_user":
            try:
                db.create_user(
                    request.form["username"],
                    request.form["full_name"],
                    request.form["role"],
                    request.form.get("department", "EXTC"),
                    request.form.get("roll_no", ""),
                    request.form["password"],
                )
                flash(f"User '{request.form['username']}' created successfully.", "success")
            except Exception as e:
                flash(f"Error creating user: {e}", "danger")
        elif action == "bulk_csv":
            f = request.files.get("csv_file")
            if f:
                stream = io.StringIO(f.stream.read().decode("utf-8-sig"))
                reader = csv.DictReader(stream)
                added = 0
                for row in reader:
                    try:
                        db.create_user(
                            row["username"], row["full_name"], row.get("role", "student"),
                            row.get("department", "EXTC"), row.get("roll_no", ""), row["password"]
                        )
                        added += 1
                    except Exception:
                        pass
                flash(f"Bulk import complete: {added} accounts added.", "success")
        elif action == "toggle_module":
            mid = int(request.form["module_id"])
            new_state = request.form["new_state"] == "true"
            db.toggle_module_lock(mid, new_state)
            flash(f"Module {mid} access updated.", "success")
        return redirect(url_for("admin_dashboard"))

    modules = db.get_modules()
    students, _, _ = db.get_faculty_analytics()
    return render_template("admin_dashboard.html", modules=modules, student_count=len(students))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
