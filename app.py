import streamlit as st
import pandas as pd

st.title("📊 Класна анкета – ученици и оценки")

# Инициализация на учениците
if "students" not in st.session_state:
    st.session_state.students = {
        "Гошо": 0,
        "Пепи": 0,
        "Сали": 0,
        "Нани": 0
    }

# Инициализация на оценките
if "grades" not in st.session_state:
    st.session_state.grades = {
        "2": 0,
        "3": 0,
        "4": 0,
        "5": 0,
        "6": 0
    }

# Избор
student = st.selectbox("Избери ученик:", list(st.session_state.students.keys()))
grade = st.selectbox("Избери оценка:", list(st.session_state.grades.keys()))

# Бутон
if st.button("Запази избора"):
    st.session_state.students[student] += 1
    st.session_state.grades[grade] += 1
    st.success("Изборът е записан успешно!")

st.divider()
st.subheader("📈 Резултати")

# Графика за учениците
st.write("Активност на учениците")
students_df = pd.DataFrame.from_dict(
    st.session_state.students, orient="index", columns=["Брой"]
)
st.bar_chart(students_df)

# Графика за оценките
st.write("Разпределение на оценките")
grades_df = pd.DataFrame.from_dict(
    st.session_state.grades, orient="index", columns=["Брой"]
)
st.bar_chart(grades_df)
