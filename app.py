import streamlit as st, pandas as pd, joblib

model = joblib.load("model.pkl")
st.title("Student Performance Predictor")

data = {
    "studytime": st.slider("Study time level", 1, 4, 2),
    "failures": st.slider("Past failures", 0, 3, 0),
    "absences": st.number_input("Absences", 0, 100, 4),
    "G1": st.slider("Period 1 marks", 0, 20, 10),
    "G2": st.slider("Period 2 marks", 0, 20, 10),
}

if st.button("Predict"):
    result = model.predict(pd.DataFrame([data]))[0]
    st.success(f"Predicted marks: {result:.1f} / 20")