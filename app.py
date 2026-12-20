from flask import Flask , render_template

app = Flask(__name__)

@app.route("/")
def home():
    first_name="Vedansh"
    last_name="Upadhyay"
    course=[
        "Flask",
        "Django",
        "FastApi"
    ]
    city="Kanpur"
    return render_template("index.html",
                           first_name=first_name,
                           last_name=last_name,
                           course=course,
                           city=city)

if __name__=="__main__":
    app.run(debug=True)
