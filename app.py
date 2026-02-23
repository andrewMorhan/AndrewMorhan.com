from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route("/ping")
def ping():
    return "ok", 200

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/projects")
def projects():
    return render_template("projects.html")

@app.route("/projects/portfolio")
def project_portfolio():
    return render_template("project_portfolio.html")

@app.route("/projects/pilldose")
def project_pilldose():
    code_path = os.path.join(app.root_path, "static", "code", "pilldose.ino")
    try:
        with open(code_path, "r", encoding="utf-8") as f:
            pilldose_code = f.read()
    except FileNotFoundError:
        pilldose_code = "// Missing file: static/code/pilldose.ino"

    return render_template("project_pilldose.html", pilldose_code=pilldose_code)

@app.route("/projects/traffic-nox")
def project_traffic_nox():
    return render_template("project_traffic_nox.html")

@app.route("/projects/brake-caliper")
def project_brake_caliper():
    return render_template("project_brake_caliper.html")


# ---------- WORK EXPERIENCE (Projects-style) ----------
@app.route("/work")
def work():
    # You can keep /work as your main page if you want
    return render_template("work_experience.html")

@app.route("/work-experience")
def work_experience():
    # Optional: make /work-experience also load the same page
    return render_template("work_experience.html")

@app.route("/work-experience/body-shop")
def work_body_shop():
    return render_template("work_bodyshop.html")

@app.route("/work-experience/planet-fitness")
def work_planet_fitness():
    return render_template("work_planetfitness.html")

@app.route("/work-experience/student-ambassador")
def work_student_ambassador():
    return render_template("work_student_ambassador.html")


@app.route("/classes")
def classes():
    return render_template("classes.html")

@app.route("/resume")
def resume():
    return render_template("resume.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)


