import joblib
import pandas as pd
import streamlit as st
model = joblib.load("student_model.pkl")
new_student = [[6, 85, 78, 90]]

prediction = model.predict(new_student)
print("Yangi talabani bahosi:", round(prediction[0], 2))
