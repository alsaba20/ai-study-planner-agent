import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="AI Study Planner Agent", page_icon="🎓")

st.title("🎓 AI Study Planner Agent")
st.write("Smart assistant for university students.")

st.header("📚 Enter Your Study Task")

subject = st.text_input("Subject Name")
task = st.text_input("Task Name")
deadline = st.date_input("Deadline")
difficulty = st.slider("Difficulty Level", 1, 10)
hours = st.number_input("Study Hours Needed", 1, 20)

if st.button("Generate Study Plan"):

    days_left = (deadline - date.today()).days

    if difficulty >= 8 or days_left <= 2:
        priority = "High Priority"
        recommendation = "Start studying immediately."
    elif difficulty >= 5:
        priority = "Medium Priority"
        recommendation = "Study soon and stay consistent."
    else:
        priority = "Low Priority"
        recommendation = "You can study later."

    st.success("Study Plan Generated Successfully!")

    st.subheader("📊 AI Recommendation")

    st.write("Subject:", subject)
    st.write("Task:", task)
    st.write("Priority:", priority)
    st.write("Recommendation:", recommendation)

    st.write(f"Study {subject} for around {hours} hours before the deadline.")