
# 🏋️ BMI Calculator | Python Project

A simple and user-friendly BMI (Body Mass Index) Calculator developed using Python. This project calculates BMI based on a user's weight and height and displays the corresponding BMI category.

The application includes input validation, exception handling, and a simple command-line interface for an easy user experience.

---

## 📌 About the Project

The BMI Calculator is a beginner-friendly Python application designed to calculate Body Mass Index using weight and height.

Users can enter their name, weight in kilograms, and height in centimeters. The application automatically calculates BMI, displays the result up to two decimal places, and identifies the corresponding BMI category.

This project demonstrates the practical implementation of Python fundamentals, arithmetic operations, conditional statements, functions, and exception handling.

---

## 🚀 Features

- ⚖️ Calculate Body Mass Index (BMI).
- 📏 Accept weight in kilograms (kg).
- 📐 Accept height in centimeters (cm).
- 🔢 Display BMI up to 2 decimal places.
- 📊 Show BMI health categories.
- 👤 Accept user's name.
- ✅ Validate user input.
- ⚠️ Handle invalid inputs using exception handling.
- 💻 Simple and easy-to-use command-line interface.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| Conditional Statements | BMI category identification |
| Functions | Organizing program operations |
| Exception Handling | Handling invalid inputs |
| Arithmetic Operators | BMI calculation |
| Input/Output | Taking user input and displaying results |
| VS Code / PyCharm | Development environment |

---

## 📐 BMI Formula

Body Mass Index is calculated using the following mathematical formula:

\[
BMI = \frac{Weight\ (kg)}{Height\ (m)^2}
\]

### 🧮 Calculation Example

**Input:**

| Parameter | Value |
|---|---:|
| Name | Aasif |
| Weight | 70 kg |
| Height | 175 cm |

**Calculation:**

```text
Height in meters = 175 / 100
                 = 1.75 m

BMI = Weight / (Height × Height)

BMI = 70 / (1.75 × 1.75)

BMI = 70 / 3.0625

BMI = 22.86
```

---

## 📊 BMI Categories

The application classifies BMI values using the following general adult BMI categories:

| BMI Range | Category |
|---|---|
| Below 18.5 | Underweight |
| 18.5 – 24.9 | Normal Weight |
| 25 – 29.9 | Overweight |
| 30 or above | Obesity |

---

## 📂 Project Structure

```text
BMI-Calculator/
│
├── main.py
├── README.md
└── LICENSE
```

### 📄 File Description

| File | Description |
|---|---|
| `main.py` | Main Python source code containing BMI calculation logic |
| `README.md` | Project documentation |
| `LICENSE` | MIT License information |

---

## ⚙️ Installation and Setup

### 📋 Prerequisites

Make sure the following software is installed:

- Python 3.x
- VS Code, PyCharm, or another Python IDE.
- Git (optional).

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/aasifkhancse/BMI-Calculator.git
```

### 2️⃣ Open Project Directory

```bash
cd BMI-Calculator
```

### 3️⃣ Run the Project

```bash
python main.py
```

---

## 💻 Sample Output

```text
========================================
          BMI CALCULATOR
========================================

Enter your name: Aasif
Enter your weight in kilograms (kg): 70
Enter your height in centimeters (cm): 175

--------------- BMI RESULT -------------
Name       : Aasif
Weight     : 70.00 kg
Height     : 175.00 cm
BMI        : 22.86
Category   : Normal weight
----------------------------------------

BMI is a screening measure, not a diagnosis.
========================================
```

---

## 🔄 Application Workflow

```text
          Start Application
                  |
                  v
          Enter User Name
                  |
                  v
          Enter Weight (kg)
                  |
                  v
         Enter Height (cm)
                  |
                  v
          Validate Input
                  |
          +-------+-------+
          |               |
        Valid           Invalid
          |               |
          v               v
     Calculate BMI    Show Error
          |
          v
    Identify BMI Category
          |
          v
      Display Results
          |
          v
       End Program
```

---

## 📚 Python Concepts Used

This project demonstrates the following Python programming concepts:

| Python Concept | Implementation |
|---|---|
| Variables | Store name, weight, height, and BMI |
| Data Types | String, integer, and float |
| User Input | Accept information using `input()` |
| Type Conversion | Convert input into numeric values |
| Arithmetic Operators | Calculate BMI |
| If-Else Conditions | Identify BMI categories |
| Functions | Organize calculation logic |
| Exception Handling | Handle invalid inputs using `try-except` |
| Input Validation | Validate weight and height |
| String Formatting | Display formatted BMI results |

---

## 🎯 Learning Objectives

- Understand Python programming fundamentals.
- Learn variables and data types.
- Perform mathematical calculations using Python.
- Implement conditional statements.
- Create and use functions.
- Handle runtime errors using exception handling.
- Validate user input.
- Develop a simple real-world Python application.

---

## 🔮 Future Improvements

The application can be enhanced with the following features:

- 🎨 Add a graphical user interface using Tkinter.
- 💾 Store BMI history in a database.
- 📅 Add age and unit selection.
- 📄 Generate BMI reports.
- 📊 Display BMI history using charts.
- 👥 Support multiple user profiles.
- 🔄 Add BMI calculation in pounds and feet/inches.
- 📈 Add BMI history tracking.

---

## 👨‍💻 Author

**Aasif Khan**

- GitHub Profile: [@aasifkhancse](https://github.com/aasifkhancse)
- Project Repository: [BMI Calculator](https://github.com/aasifkhancse/BMI-Calculator)

---

## 📜 License

This project is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

---

## ⚠️ Disclaimer

BMI is a general screening tool and not a medical diagnosis. The categories shown are general adult BMI classifications. BMI alone does not determine an individual's overall health.

Consult a qualified healthcare professional for individual health advice.

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ star on GitHub.

Your support is appreciated!

**Thank you for visiting my repository!** 🏋️
