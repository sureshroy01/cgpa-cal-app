from flask import Flask, render_template, request

app = Flask(__name__)

def calculate_cgpa(grades, credits):
    total_points = 0
    total_credits = 0

    for g, c in zip(grades, credits):
        total_points += float(g) * float(c)
        total_credits += float(c)

    if total_credits == 0:
        return 0
    
    return round(total_points / total_credits, 2)


@app.route("/", methods=["GET", "POST"])
def index():
    cgpa = None

    if request.method == "POST":
        grades = request.form.getlist("grade")
        credits = request.form.getlist("credit")

        cgpa = calculate_cgpa(grades, credits)

    return render_template("index.html", cgpa=cgpa)


if __name__ == "__main__":
    app.run(debug=True)