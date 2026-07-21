# 🩺 HealthLens AI

## AI-Powered Healthcare Risk Assessment System

HealthLens AI is a Flask-based web application that performs preliminary healthcare risk assessments using Body Mass Index (BMI), age, and lifestyle indicators. The application helps users understand their health risk level and provides personalized recommendations while securely storing assessment records in a local SQLite database.

---

## Features

- User-friendly health assessment form
- BMI calculation
- Health risk prediction (Low, Moderate, High)
- Personalized health recommendations
- Patient assessment history
- SQLite database integration
- Responsive Bootstrap interface

---

## Technologies Used

- Python 3
- Flask
- HTML5
- CSS3
- Bootstrap 5
- SQLite3

---

## Project Structure

```
HealthLensAI/
│── app.py
│── database.py
│── healthlens.db
│── requirements.txt
│── README.md
│
├── templates/
│   ├── index.html
│   ├── result.html
│   ├── history.html
│   ├── about.html
│   └── contact.html
│
├── static/
│   └── style.css
```

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/HealthLensAI.git
```

2. Open the project folder:

```bash
cd HealthLensAI
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the application:

```bash
python app.py
```

5. Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## How It Works

1. Enter your personal health information.
2. The application calculates your BMI.
3. It estimates your health risk level.
4. Personalized recommendations are displayed.
5. The assessment is saved to the SQLite database.
6. Previous assessments can be viewed on the History page.

---

## Sample Assessment

| Input | Example |
|-------|---------|
| Name | Gift |
| Age | 65 |
| Height | 170 cm |
| Weight | 80 kg |

**Output**

- BMI: 27.68
- BMI Category: Overweight
- Risk Level: High
- Health Score: 40/100

---

## Future Improvements

- Machine learning-based prediction model
- User authentication
- PDF report generation
- Data visualization dashboard
- Email health reports
- Cloud database integration

---

## AI Assistance

This project was developed with assistance from OpenAI ChatGPT.

AI was used to help with:

- Flask application development
- HTML and Bootstrap interface design
- Python debugging
- SQLite database integration
- Code optimization
- Project documentation

The final implementation, testing, and customization were completed by the project developer.

---

## Developer

**Gift Onovoh**

University of the People

Health Science Student

Nigeria

---

## License

This project is developed for educational and hackathon purposes.