# 🩺 Diabetes Prediction

Predict diabetes risk from basic health metrics using a Logistic Regression model — wrapped in a clean, interactive Streamlit app.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/scikit--learn-Model-F7931E?logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/License-MIT-green" />
</p>

---

## ✨ What it does

Enter 8 simple health metrics — pregnancies, glucose, blood pressure, skin thickness, insulin, BMI, pedigree function, and age — and get an instant prediction with a confidence score, powered by a model trained on the **Pima Indians Diabetes Dataset**.

## 🚀 Quick Start

```bash
git clone https://github.com/Zeeshan608/Diabetes-Prediction.git
cd Diabetes-Prediction
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit gives you and start predicting. 🎉

## 🧠 How it works

| Step | Detail |
|---|---|
| **Data** | `diabetes.csv` — Pima Indians Diabetes Dataset (768 records, 8 features) |
| **Preprocessing** | Features standardized with `StandardScaler` |
| **Model** | `LogisticRegression` (scikit-learn), trained in `Diabetes_Prediction_Machine_Learning_Project.ipynb` |
| **Serving** | Saved as `model.pkl`, loaded and served through `app.py` |

## 📁 Project Structure

```
Diabetes-Prediction/
├── app.py                                        # Streamlit frontend
├── model.pkl                                     # Trained Logistic Regression model
├── diabetes.csv                                  # Training dataset
├── Diabetes_Prediction_Machine_Learning_Project.ipynb   # Model training notebook
└── requirements.txt                              # Dependencies
```

## ⚠️ Note on scaling

The saved model expects **standardized** inputs, but the fitted `StandardScaler` itself wasn't persisted alongside `model.pkl`. `app.py` currently approximates it using the known statistics of the standard Pima dataset. For exact parity with the training pipeline, re-run the notebook and also save the scaler:

```python
joblib.dump(scaler, "scaler.pkl")
```

then load and use it directly in `app.py` instead of the approximation.

## 🩹 Disclaimer

This project is for **educational purposes only** and is not a substitute for professional medical advice, diagnosis, or treatment.

---

<p align="center">Made with ❤️ and scikit-learn</p>
