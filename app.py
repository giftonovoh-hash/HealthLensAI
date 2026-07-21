from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        # Get form data
        name = request.form["name"]
        age = int(request.form["age"])
        height = float(request.form["height"])
        weight = float(request.form["weight"])

        # Calculate BMI
        height_m = height / 100
        bmi = weight / (height_m ** 2)

        # Determine BMI category
        if bmi < 18.5:
            bmi_status = "Underweight"
        elif bmi < 25:
            bmi_status = "Normal Weight"
        elif bmi < 30:
            bmi_status = "Overweight"
        else:
            bmi_status = "Obese"

        # Determine health risk
        if bmi >= 30 or age >= 60:
            risk_level = "HIGH"
            health_score = 40
            result = f"{name}, your estimated health risk is HIGH."

        elif bmi >= 25 or age >= 45:
            risk_level = "MODERATE"
            health_score = 70
            result = f"{name}, your estimated health risk is MODERATE."

        else:
            risk_level = "LOW"
            health_score = 95
            result = f"{name}, your estimated health risk is LOW."

        # Save assessment to database
        connection = sqlite3.connect("healthlens.db")
        cursor = connection.cursor()

        cursor.execute("""
        INSERT INTO patients
        (name, age, bmi, bmi_status, risk_level, health_score)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            name,
            age,
            round(bmi, 2),
            bmi_status,
            risk_level,
            health_score
        ))

        connection.commit()
        connection.close()

        # Show results
        return render_template(
            "result.html",
            result=result,
            bmi=round(bmi, 2),
            bmi_status=bmi_status,
            health_score=health_score,
            risk_level=risk_level
        )

    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")
@app.route("/history")
def history():

    connection = sqlite3.connect("healthlens.db")
    cursor = connection.cursor()

    cursor.execute("""
    SELECT name, age, bmi, bmi_status, risk_level, health_score
    FROM patients
    ORDER BY rowid DESC
    """)

    patients = cursor.fetchall()

    connection.close()

    return render_template("history.html", patients=patients)

if __name__ == "__main__":
    app.run(debug=True)