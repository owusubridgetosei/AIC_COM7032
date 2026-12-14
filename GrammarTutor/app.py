import streamlit as st
import csv
import os
import pandas as pd 
from adaptive_learning import(
    get_knowledge_level,
    recommended_exercises,
    get_recommendation
)
from datetime import datetime
from ontology import onto
import altair as alt
st.set_page_config(
    page_title="Intelligent English Grammar Tutor",
    page_icon="\U0001F393",
    layout="wide"
)
st.title("\U0001F393 Intelligent English Grammar Tutor")
st.sidebar.header("Student Profile")

student_id = st.sidebar.text_input(
    "Enter your Student ID",
    value="",
    placeholder="e.g. Student001",
    key="global_student_id"
)
student_id = student_id.strip()
if not student_id:
    st.info("Please enter your Student ID to continue.")
    st.stop()
valid_student_ids = [
    str(sid).strip().lower()
    for student in onto.Student.instances()
    for sid in onto.studentID[student]
]
if student_id.lower() not in valid_student_ids:
    st.error("Invalid Student ID. Please enter a registered Student ID.")
    st.stop()
st.sidebar.success("Active student:" + student_id)
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "Grammar Quiz", "Adaptive Learning", "My Progress"]
)
if page == "Home":
    st.header("Welcome to your Grammar Tutor")

    st.write(
        "Build your English grammar skills through interactive "
        "assessments, personalised learning and intelligent feedback."
    )
    st.divider()
    st.subheader("Your Learning Journey")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("📝 Grammar Quiz")
        st.write("Assess your grammar knowledge and identify your learning level.")
    with col2:
        st.subheader("🧠 Adaptive Learning")
        st.write("Practise exercises tailored to your knowledge level.")
    with col3:
        st.subheader("📊 My Progress")
        st.write("Track your performance and learning improvement.")

    st.divider()
    st.info("Select Grammar Quiz from the sidebar to begin your learning journey.")

elif page == "Grammar Quiz":
    st.header("Grammar Quiz")
    exercises = list(onto.Exercise.instances())
    answers = {}

    with st.form("grammar_quiz", enter_to_submit=False):
        for exercise in exercises:
            if exercise.questionText and exercise.correctAnswer:
                answers[exercise.name] = st.text_input(
                    exercise.questionText[0],
                    key=exercise.name
                )
        submitted = st.form_submit_button("Submit Quiz")
    if submitted:
        if not all(answer.strip() for answer in answers.values()):
           st.warning("Please answer all questions before submitting.")
           st.stop()
        score = 0
        total = len(answers)
        for exercise in exercises:
            if exercise.name in answers:
                student_answer = answers[exercise.name]

                correct_answer = exercise.correctAnswer[0]

                if student_answer.strip().lower() == correct_answer.strip().lower():
                    st.success(exercise.name + ":Correct!")
                    score += 1
                else:
                    st.error(exercise.name + ": Incorrect")
                    st.write("Correct answer:", correct_answer)
                    feedback = getattr(exercise, "feedbackText", None)

                    if feedback:
                        st.info("Explanation: " + (
                             feedback if isinstance(feedback, str) else feedback[0]
                       ))
        if total > 0:
            percentage = (score / total) * 100
            st.session_state["percentage"] = percentage
            st.metric("Your Score", f"{score}/{total}")
            st.metric("Percentage", f"{percentage:.2f}%")
            filename = "student_performance.csv"
            file_exists = (
                os.path.isfile(filename) > 0
            )
            with open(filename, "a", newline="") as file:
                writer = csv.writer(file)
                if not file_exists:
                    writer.writerow([
                        "StudentID", "Score", "Total", "Percentage", "Date"
                    ])
                writer.writerow([
                    student_id,
                    score,
                    total,
                    round(percentage, 2),
                    datetime.now()
                ])
                #st.success("Student performance saved successfully!")
elif page == "Adaptive Learning":
    st.header("Personalised Learning")
    if os. path.exists("student_performance.csv"):
        df = pd.read_csv("student_performance.csv")
        student_data = df[df["StudentID"] == student_id]

        if not student_data.empty:
            latest = student_data.iloc[-1]
            percentage = float(latest["Percentage"])
            level = get_knowledge_level(percentage)
            
            st.metric("Latest Score", f"{percentage:.2f}%")
            st.metric("Knowledge Level", level)
            st.info(get_recommendation (level))
            with st.expander("Why was this level recommended?"):
                st.write(f"Your latest assessment score is {percentage:.2f}%.")

                if level == "Advanced":
                    st.write("You scored 80% or above.")
                elif level == "Intermediate":
                    st.write("You scored between 50% and below 80%.")
                else:
                    st.write("You scored below 50%.")

                st.write(f"Based on your performance, the tutor recommends {level.lower()} grammar exercises to support your learning.")
            st.subheader("Recommended Exercises")
            exercises = recommended_exercises(level)
            if exercises:
                practice_key = "practice_" + student_id + level

                if practice_key not in st.session_state:
                    st.session_state[practice_key] = {}

                answers = st.session_state[practice_key]
                index = len(answers)
                submitted = False

                if index < len(exercises):
                    exercise = exercises[index]

                    st.write(f"Question {index + 1} of {len(exercises)}")
                    

                    with st.form("adaptive_quiz"):
                        answer = st.text_input(
                            exercise.questionText[0],
                            key=practice_key + str(index)
                        )

                        next_question = st.form_submit_button(
                            "Submit Quiz" if index == len(exercises) - 1
                            else "Next Question"
                        )

                    if next_question:
                        if answer.strip():
                            answers[exercise.name] = answer
                            if len(answers) == len(exercises):
                                submitted = True
                            else:
                                st.rerun()

                else:
                   st.success("All questions completed.")
                   submitted = st.button("Submit Practice")
                if submitted:
                    score = 0
                    for exercise in exercises:
                        student_answer = answers[exercise.name]
                        correct_answer = exercise.correctAnswer[0]
                        if student_answer.strip().lower() == correct_answer.strip().lower():
                            st.success(f"{exercise.name} Correct!")
                            score += 1
                        else:
                            st.error(f"{exercise.name}: Incorrect")
                            st.write("Correct answer:", correct_answer)
                            feedback = getattr(exercise, "feedbackText", None)

                            if feedback:
                                st.info("Explanation: " + (
                                    feedback if isinstance(feedback, str) else feedback[0]
                               ))

                    st.metric("Practice Score", f"{score}/{len(exercises)}")
                    total = len(exercises)
                    practice_percentage = (score / total) * 100

                    filename = "practice_performance.csv"
                    file_exists = os.path.isfile(filename) and os.path.getsize(filename) > 0

                    with open(filename, "a", newline="") as file:
                        writer = csv.writer(file)

                        if not file_exists:
                            writer.writerow([
                                "StudentID", "Score", "Total",
                                "Percentage", "Level", "Date"
                            ])

                        writer.writerow([
                            student_id, score, total,
                            round(practice_percentage, 2),
                            level,
                            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        ])
                        #st.success("Practice results saved successfully!")
                        answers.clear()

            else:
                st.info("No exercises available for this level yet.")  
        else:
            st.warning("Please complete the grammar quiz first.")
    else:
        st.warning("No performance records available")
elif page == "My Progress":
    st.header("Student Performance Dashboard")
    filename = "student_performance.csv"
    if os.path.isfile(filename) and os.path.getsize(filename) > 0:
        df = pd.read_csv(filename)
        student_data = df[df["StudentID"] == student_id]
        if not student_data.empty:
            col1, col2, col3 = st.columns(3)
            col1.metric(
                "Total Attempts",
                len(student_data)
            )
            col2.metric(
                "Average Score",
                f"{student_data['Percentage'].mean():.2f}%"
            )
            col3.metric(
                "Best Score",
                f"{student_data['Percentage'].max():.2f}%"
            )
            st.subheader("Learning Progress")
            chart_data = student_data.copy()
            chart_data["Attempt"] = range(1, len(chart_data) + 1)

            chart_data = student_data.copy()
            chart_data["Attempt"] = range(1, len(chart_data) + 1)

            chart = alt.Chart(chart_data).mark_line(
                point=True,
                color="#0F766E"
            ).encode(
                x=alt.X("Attempt:O", title="Attempt"),
                y=alt.Y("Percentage:Q", scale=alt.Scale(domain=[0, 100])),
                tooltip=["Attempt", "Percentage"]
            )

            st.altair_chart(chart, use_container_width=True)
            st.subheader("Performance History")
            display_data = student_data.copy()
            display_data["Date"] = pd.to_datetime(
                display_data["Date"], format="ISO8601"
            ).dt.strftime("%d/%m/%Y - %H:%M:%S")
            st.dataframe(display_data, hide_index=True)
        else:
            st.warning("No records found for this student.")
    st.divider()
    st.subheader("Practice Performance History")

    filename = "practice_performance.csv"

    if os.path.isfile(filename) and os.path.getsize(filename) > 0:
        practice_df = pd.read_csv(filename)

        practice_data = practice_df[
            practice_df["StudentID"] == student_id
        ].copy()

        if not practice_data.empty:
            practice_data["Attempt"] = range(
                1, len(practice_data) + 1
            )

            st.metric(
                "Practice Attempts",
                len(practice_data)
            )

            st.metric(
                "Latest Practice Score",
                f"{practice_data['Percentage'].iloc[-1]:.2f}%"
            )

            practice_chart = alt.Chart(practice_data).mark_bar(
                color="#0F766E",
                size=50
            ).encode(
                x=alt.X("Attempt:O", title="Attempt"),
                y=alt.Y("Percentage:Q", scale=alt.Scale(domain=[0, 100])),
                tooltip=["Attempt", "Percentage", "Level"]
            )

            st.altair_chart(practice_chart, use_container_width=True)

            practice_display = practice_data.copy()

            practice_display["Date"] = pd.to_datetime(
                practice_display["Date"], format="mixed"
            ).dt.strftime("%d/%m/%Y - %H:%M:%S")

            st.dataframe(practice_display, hide_index=True)
        else:
            st.info("No practice records for this student.")

    else:
        st.info("No practice records available yet.")
    