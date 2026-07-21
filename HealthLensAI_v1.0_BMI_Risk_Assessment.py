from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    bmi = None
    bmi_status = ""

    if request.method == "POST":

        name = request.form["name"]
        age = int(request.form["age"])
        height = float(request.form["height"])
        weight = float(request.form["weight"])

        # Calculate BMI
        height_m = height / 100
        bmi = weight / (height_m ** 2)

        # BMI Category
        if bmi < 18.5:
            bmi_status = "Underweight"
        elif bmi < 25:
            bmi_status = "Normal Weight"
        elif bmi < 30:
            bmi_status = "Overweight"
        else:
            bmi_status = "Obese"

        # Health Risk Prediction
        if bmi >= 30 or age >= 60:
            result = f"{name}, your estimated health risk is HIGH. Please consult a healthcare professional."
        elif bmi >= 25 or age >= 45:
            result = f"{name}, your estimated health risk is MODERATE. Consider improving your lifestyle."
        else:
            result = f"{name}, your estimated health risk is LOW. Keep maintaining a healthy lifestyle."

    return render_template(
        "index.html",
        result=result,
        bmi=round(bmi, 2) if bmi else None,
        bmi_status=bmi_status
    )

if __name__ == "__main__":
    app.run(debug=True)