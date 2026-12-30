from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Heart Health | Risk Estimator",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)

@st.cache_resource
def load_artifacts():
    model = joblib.load(BASE_DIR / "Logistic_Regression_heart.pkl")
    scaler = joblib.load(BASE_DIR / "scaler.pkl")
    columns = joblib.load(BASE_DIR / "columns.pkl")
    return model, scaler, columns

try:
    model, scaler, expected_columns = load_artifacts()
except Exception as exc:
    st.error("The prediction model could not be loaded. Check that all three .pkl files are in the project folder.")
    st.exception(exc)
    st.stop()

# Lightweight visual styling; the app remains usable if custom CSS is unavailable.
st.markdown("""
<style>
    .block-container {padding-top: 2rem; padding-bottom: 3rem; max-width: 1180px;}
    .hero {padding: 1.5rem 1.7rem; border-radius: 18px; background: linear-gradient(120deg,#102a43,#176b87); color: white; margin-bottom: 1.2rem;}
    .hero h1 {color: white; margin: 0 0 .35rem 0; font-size: 2.1rem;}
    .hero p {color: #e4f1f7; margin: 0; font-size: 1rem;}
    div[data-testid="stMetric"] {background: #f4f8fb; border: 1px solid #e2eaf0; padding: 14px; border-radius: 12px;}
    .small-note {font-size: .88rem; color: #64748b;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🫀 Heart Health")
    st.caption("Machine-learning demonstration")
    st.divider()
    st.markdown("**About this project**")
    st.write("A logistic-regression model trained on the Heart Disease dataset. Enter the clinical measurements and select the reported test categories to get a model estimate.")
    st.divider()
    st.markdown("**Model details**")
    st.write("Algorithm: Logistic Regression")
    st.write(f"Input features: {len(expected_columns)}")
    st.caption("This is an educational project, not a medical device.")

st.markdown("""
<div class="hero">
  <h1>Heart Health Risk Estimator</h1>
  <p>Enter the details below to explore the model's heart-disease prediction.</p>
</div>
""", unsafe_allow_html=True)

st.warning("This tool is for learning and demonstration only. It does not diagnose heart disease, estimate stroke risk, or replace a clinician's assessment. Do not use its result to make medical decisions.")

st.subheader("Patient information")
st.caption("Use the values from the relevant report where available. Fields are grouped to make entry easier.")

with st.form("heart_prediction_form"):
    left, right = st.columns(2, gap="large")

    with left:
        st.markdown("#### 👤 Basic information")
        age = st.number_input("Age (years)", min_value=18, max_value=100, value=50, step=1)
        sex = st.selectbox("Sex", ["F", "M"], format_func=lambda x: "Female" if x == "F" else "Male")
        st.markdown("#### 🩺 Blood measurements")
        resting_bp = st.number_input("Resting blood pressure (mm Hg)", min_value=70, max_value=250, value=120, step=1, help="Blood pressure measured while resting.")
        cholesterol = st.number_input("Serum cholesterol (mg/dL)", min_value=80, max_value=700, value=200, step=1)
        fasting_bs = st.selectbox("Fasting blood sugar above 120 mg/dL?", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
        resting_ecg = st.selectbox("Resting ECG result", ["Normal", "ST", "LVH"], help="Select the category recorded in the dataset/report.")

    with right:
        st.markdown("#### ❤️ Heart and exercise measurements")
        max_hr = st.number_input("Maximum heart rate (bpm)", min_value=40, max_value=230, value=150, step=1)
        chest_pain = st.selectbox("Chest pain type", ["ATA", "NAP", "TA", "ASY"], format_func=lambda x: {"ATA":"Atypical angina (ATA)","NAP":"Non-anginal pain (NAP)","TA":"Typical angina (TA)","ASY":"Asymptomatic (ASY)"}[x])
        exercise_angina = st.selectbox("Exercise-induced angina", ["N", "Y"], format_func=lambda x: "No" if x == "N" else "Yes")
        oldpeak = st.number_input("Oldpeak (ST depression)", min_value=-3.0, max_value=7.0, value=0.0, step=0.1, help="ST depression induced by exercise relative to rest.")
        st_slope = st.selectbox("ST segment slope", ["Up", "Flat", "Down"])

    submitted = st.form_submit_button("Analyze heart-disease prediction", type="primary", use_container_width=True)

if submitted:
    raw_input = {
        "Age": age,
        "RestingBP": resting_bp,
        "Cholesterol": cholesterol,
        "FastingBS": fasting_bs,
        "MaxHR": max_hr,
        "Oldpeak": oldpeak,
        "Sex_" + sex: 1,
        "ChestPainType_" + chest_pain: 1,
        "RestingECG_" + resting_ecg: 1,
        "ExerciseAngina_" + exercise_angina: 1,
        "ST_Slope_" + st_slope: 1,
    }
    input_df = pd.DataFrame([raw_input])
    for column in expected_columns:
        if column not in input_df.columns:
            input_df[column] = 0
    input_df = input_df[expected_columns]

    scaled_input = scaler.transform(input_df)
    prediction = int(model.predict(scaled_input)[0])
    probabilities = model.predict_proba(scaled_input)[0]
    positive_index = list(model.classes_).index(1)
    probability = float(probabilities[positive_index])

    st.divider()
    st.subheader("Model output")
    metric_col, detail_col = st.columns([1, 2], gap="large")
    with metric_col:
        st.metric("Model-estimated probability for class 1", f"{probability:.1%}")
    with detail_col:
        if prediction == 1:
            st.error("The model classified this input as: Heart disease (class 1)")
        else:
            st.success("The model classified this input as: No heart disease (class 0)")
        st.caption("The probability is the model's output for the dataset label, not a clinically validated personal risk percentage.")

    with st.expander("See the values sent to the model"):
        st.dataframe(input_df, use_container_width=True, hide_index=True)

st.divider()
st.markdown("<p class='small-note'>Dataset target: <b>HeartDisease</b> (0 = no heart disease, 1 = heart disease). This project predicts heart-disease classification; it is not a stroke-prediction model.</p>", unsafe_allow_html=True)