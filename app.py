
import joblib
import numpy as np
import streamlit as st

st.set_page_config(page_title="Diabetes Prediction", page_icon="🩺", layout="centered")

# ---------------------------------------------------------------------------
# Load the trained model
# ---------------------------------------------------------------------------
@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

model = load_model()

# ---------------------------------------------------------------------------
# NOTE ON SCALING
# ---------------------------------------------------------------------------
# The notebook trained this model on features scaled with sklearn's
# StandardScaler, but only the model (model.pkl) was saved -- the fitted
# scaler was not. To reproduce the same scaling here, this app standardizes
# inputs using the mean/std of the standard Pima Indians Diabetes dataset
# (768 rows), which is very likely the dataset used ('diabetes.csv').
#
# For exact correctness, re-run your notebook, save the scaler too
# (joblib.dump(scaler, "scaler.pkl")), and swap the block below for:
#   scaler = joblib.load("scaler.pkl")
#   scaled = scaler.transform(input_data)
FEATURE_MEANS = np.array([3.845052, 120.894531, 69.105469, 20.536458,
                           79.799479, 31.992578, 0.471876, 33.240885])
FEATURE_STDS = np.array([3.369578, 31.972618, 19.355807, 15.952218,
                          115.244002, 7.884160, 0.331329, 11.760232])

def scale_input(raw_values: np.ndarray) -> np.ndarray:
    return (raw_values - FEATURE_MEANS) / FEATURE_STDS

# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
st.title("🩺 Diabetes Prediction")
st.write(
    "Enter the patient's health metrics below to predict the likelihood of diabetes, "
    "using a Logistic Regression model trained on the Pima Indians Diabetes dataset."
)

with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    with col1:
        pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, value=1, step=1)
        glucose = st.number_input("Glucose", min_value=0, max_value=300, value=110, step=1)
        blood_pressure = st.number_input("Blood Pressure (mm Hg)", min_value=0, max_value=200, value=70, step=1)
        skin_thickness = st.number_input("Skin Thickness (mm)", min_value=0, max_value=100, value=20, step=1)

    with col2:
        insulin = st.number_input("Insulin (mu U/ml)", min_value=0, max_value=900, value=80, step=1)
        bmi = st.number_input("BMI", min_value=0.0, max_value=70.0, value=25.0, step=0.1, format="%.1f")
        dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5, step=0.01, format="%.3f")
        age = st.number_input("Age", min_value=1, max_value=120, value=30, step=1)

    submitted = st.form_submit_button("Predict")

if submitted:
    raw_input = np.array([[pregnancies, glucose, blood_pressure, skin_thickness,
                            insulin, bmi, dpf, age]], dtype=float)

    scaled_input = scale_input(raw_input)

    prediction = model.predict(scaled_input)[0]
    probability = model.predict_proba(scaled_input)[0][1]

    st.divider()
    if prediction == 1:
        st.error(f"**Result: Likely Diabetic** (confidence: {probability:.1%})")
    else:
        st.success(f"**Result: Not Likely Diabetic** (confidence: {1 - probability:.1%})")

    st.progress(min(max(probability, 0.0), 1.0))
    st.caption(
        "This tool is for educational purposes only and is not a substitute "
        "for professional medical advice, diagnosis, or treatment."
    )

st.divider()
st.caption(
    "⚠️ Scaling note: this app approximates the original StandardScaler using "
    "known Pima Indians Diabetes dataset statistics, since the fitted scaler "
    "wasn't saved alongside the model. Save and load the actual scaler for "
    "exact parity with your training pipeline."
)