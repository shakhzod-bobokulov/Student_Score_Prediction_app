import streamlit as st
import joblib

# Model yuklash
model = joblib.load("student_model.pkl")

st.title("🎓 Talaba bahosini prognoz qilish")

study_hours = st.slider("O‘qish soati (kuniga)", 0, 10, 5)
attendance = st.slider("Davomat (%)", 0, 100, 80)
previous_score = st.slider("Oldingi baho", 0, 100, 70)
assignments = st.slider("Topshiriqlar (%)", 0, 100, 75)

if st.button("Prognoz qilish"):
    result = model.predict(
        [[study_hours, attendance, previous_score, assignments]]
    )
    st.success(f"Prognoz qilingan yakuniy baho: {result[0]:.2f}")
    
