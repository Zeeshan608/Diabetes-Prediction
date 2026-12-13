<div align="center">

# 🩺 Diabetes Prediction

### Predict diabetes risk from basic health metrics, instantly.

A Logistic Regression model wrapped in a clean, interactive Streamlit app.

[![Live Demo](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://diabetes-prediction-804.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

### 🔗 [**Try the Live App →**](https://diabetes-prediction-804.streamlit.app/)

</div>

---

## ✨ What It Does

Enter **8 simple health metrics** and get an **instant prediction with a confidence score**, powered by a model trained on the Pima Indians Diabetes Dataset.

| Input Feature | Description |
|---|---|
| 🤰 Pregnancies | Number of times pregnant |
| 🍬 Glucose | Plasma glucose concentration |
| 💓 Blood Pressure | Diastolic blood pressure (mm Hg) |
| 📏 Skin Thickness | Triceps skin fold thickness (mm) |
| 💉 Insulin | 2-hour serum insulin (mu U/ml) |
| ⚖️ BMI | Body mass index |
| 🧬 Pedigree Function | Diabetes pedigree function |
| 🎂 Age | Age in years |

---

## 🌐 Live Demo

👉 **https://diabetes-prediction-804.streamlit.app/**

No installation needed. Open the link, enter the values, and see the prediction right away.

---

## 🚀 Quick Start (Run Locally)

```bash
# 1. Clone the repository
git clone https://github.com/Zeeshan608/Diabetes-Prediction.git

# 2. Move into the project folder
cd Diabetes-Prediction

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the app
streamlit run app.py
```

Then open the local URL that Streamlit gives you and start predicting. 🎉

---

## 🧠 How It Works

| Step | Detail |
|---|---|
| 📊 **Data** | `diabetes.csv`, the Pima Indians Diabetes Dataset (768 records, 8 features) |
| 🧹 **Preprocessing** | Features standardized with `StandardScaler` |
| 🤖 **Model** | `LogisticRegression` (scikit-learn), trained in `Diabetes_Prediction_Machine_Learning_Project.ipynb` |
| 🖥️ **Serving** | Saved as `model.pkl`, loaded and served through `app.py` |

---

## 📁 Project Structure

```
Diabetes-Prediction/
├── app.py                                              # Streamlit frontend
├── model.pkl                                           # Trained Logistic Regression model
├── diabetes.csv                                        # Training dataset
├── Diabetes_Prediction_Machine_Learning_Project.ipynb  # Model training notebook
└── requirements.txt                                    # Dependencies
```

---

## ⚠️ Note on Scaling

The saved model expects standardized inputs, but the fitted `StandardScaler` itself wasn't saved alongside `model.pkl`. `app.py` currently approximates it using the known statistics of the standard Pima dataset.

For exact parity with the training pipeline, re-run the notebook, save the scaler, and load it in `app.py`:

```python
import joblib
joblib.dump(scaler, "scaler.pkl")
```

---

## 🛣️ Future Improvements

- [ ] Save and load the fitted scaler for exact preprocessing
- [ ] Compare with other models (Random Forest, XGBoost)
- [ ] Add feature importance visualization
- [ ] Add input validation and health-range hints

---

## 🩹 Disclaimer

This project is for **educational purposes only** and is **not** a substitute for professional medical advice, diagnosis, or treatment.

---

<div align="center">

### 👨‍💻 Author

**Zeeshan**
[![GitHub](https://img.shields.io/badge/GitHub-Zeeshan608-181717?style=flat-square&logo=github)](https://github.com/Zeeshan608)

⭐ If you found this project useful, please consider giving it a star!

Made with ❤️ and scikit-learn

</div>
