import streamlit as st
from src.advisor import (
    AVAILABLE_SKILLS,
    get_career_suggestions,
    get_recommended_courses,
    get_interview_questions
)

st.set_page_config(page_title="Career Compass AI", page_icon="🚀")

st.title("🚀 Career Compass AI")
st.write("Discover career paths based on your skills.")

skills = st.multiselect(
    "Select your skills",
    AVAILABLE_SKILLS
)

if st.button("Generate Career Advice"):

    st.success("Career Suggestions")

    suggestions = get_career_suggestions(skills)
    if suggestions:
        for suggestion in suggestions:
            st.write(suggestion)
    else:
        st.info("No specific career suggestions found for the selected skills. Try selecting more skills!")

    st.divider()

    st.subheader("📚 Recommended Courses")
    for course in get_recommended_courses():
        st.write(f"- {course}")

    st.divider()

    st.subheader("🎯 Interview Questions")
    for i, question in enumerate(get_interview_questions(), 1):
        st.write(f"{i}. {question}")
