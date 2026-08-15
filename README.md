# 🩺 Diabetes Prediction Model

A machine learning web app that predicts diabetes risk from common medical metrics, built with **Random Forest Classifier** and deployed using **Streamlit**.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![scikit--learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Overview

This project predicts whether a patient is likely to have diabetes based on diagnostic measurements such as glucose level, BMI, insulin, and age. It uses the well-known **Pima Indians Diabetes Dataset** and a **Random Forest Classifier**, wrapped in an interactive Streamlit dashboard where users can adjust patient data and instantly see prediction results.

---

## ✨ Features

- 🎛️ **Interactive sidebar inputs** — Pregnancies, Glucose, Blood Pressure, Skin Thickness, Insulin, BMI, Diabetes Pedigree Function, and Age
- ⚡ **Real-time prediction** with probability score
- 📊 **Feature importance chart** showing which factors influence the model most
- 🧮 **Standardized inputs** using `StandardScaler` for consistent model performance
- 🖥️ **Clean, responsive UI** built entirely with Streamlit

---

## 🧠 Model Details

| Detail | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Estimators | 100 |
| Preprocessing | StandardScaler |
| Dataset | Pima Indians Diabetes Dataset (`diabetes.csv`) |
| Target | `Outcome` (0 = No Diabetes, 1 = Diabetes) |

---

## 📂 Project Structure

```
Diabetes-Prediction-Model/
├── app.py                      # Streamlit web app
├── Diabetes_prediction.ipynb   # Data exploration & model training notebook
├── diabetes.csv                # Dataset
├── requirements.txt            # Project dependencies
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/tafrusaidev/Diabetes-Prediction-Model.git
cd Diabetes-Prediction-Model
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

---

## 🖼️ How It Works

1. Enter patient medical data using the sidebar sliders and inputs.
2. The app scales your inputs using the same `StandardScaler` fitted on the training data.
3. The trained Random Forest model predicts the outcome and probability of diabetes.
4. Results are displayed instantly along with a feature importance chart.

---

## 📊 Dataset

The model is trained on the **Pima Indians Diabetes Dataset**, which includes the following features:

- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age
- Outcome (target variable)

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit** — Web app framework
- **scikit-learn** — Machine learning model
- **pandas / numpy** — Data handling

---

## ⚠️ Disclaimer

This project is intended for **educational and demonstration purposes only**. It is **not a medical diagnostic tool** and should not be used as a substitute for professional medical advice.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/tafrusaidev/Diabetes-Prediction-Model/issues) or submit a pull request.

---

## 📄 License

This project is licensed under the **MIT License**.

---

## 👤 Author

**Tafrus Qandeel**  
GitHub: [@tafrusaidev](https://github.com/tafrusaidev)

---

⭐ If you found this project helpful, consider giving it a star!
