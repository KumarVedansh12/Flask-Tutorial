from flask import Flask , render_template

app =Flask(__name__)

@app.route("/")
def home():
    course=[
        "Python",
        "Django",
        "Flask",
        "FastApi"
    ]
    student = {
        "name":"Vedansh",
        "course":"Flask",
        "City":"Kanpur"
    }
    return render_template("index.html", course=course, student=student)

if __name__ == "__main__":
    app.run(debug=True)