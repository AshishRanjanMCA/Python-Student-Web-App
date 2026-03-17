from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name")
    course = request.form.get("course")

    if name and course:
        students.append({
            "name": name,
            "course": course
        })

    return redirect(url_for("show_students"))


@app.route("/students")
def show_students():
    return render_template("students.html", students=students)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
