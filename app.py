import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="myapp_llm",
    layout="centered"
)

st.title("AI Interview Assistant")
st.caption("Launched by Laxmi K S")
st.caption("This application generates Questions and Answers for Interviews.")

with st.sidebar:
    st.title("Menu")

    page = st.radio(
        "Navigation",
        ["Page Info", "Profile", "Personalized Interview"]
    )

    if page == "Page Info":
        st.subheader("About the Application")
        st.write("""
        AI Interview Assistant generates interview questions
        and answers based on the selected job role and
        difficulty level.

        It also provides personalized interview preparation
        based on the student's academic and technical profile.
        """)

    elif page == "Profile":
        st.subheader("Student Profile")

        st.write("### Personal Information")
        st.write("**Name:** Laxmi K S")
        st.write("**USN:** 1SV24AI023")

        st.write("### Academic Information")
        st.write("**College:** Sridevi Institute of Engineering and Technology")
        st.write("**Degree:** Bachelor of Engineering")
        st.write("**Department:** AI & ML")
        st.write("**CGPA:** 8.98")

        st.write("### Technical Skills")
        st.write("- Python")
        st.write("- Web Development")

        st.write("### Projects")
        st.write("- HealAra")
        st.write("- NextGen Mines")
        st.write("- CRM")
        st.write("- LiverTwin")

        st.write("### Career Interest")
        st.write("- Python Developer")
        st.write("- Machine Learning Developer")
        st.write("- AI Engineer")

    elif page == "Personalized Interview":
        st.subheader("My Interview Preparation")
        st.write("Generate questions based on your personal profile and projects.")

if page != "Profile" and page != "Page Info":

    role = st.selectbox(
        "Job Role",
        ["Python Developer", "ML Developer",
         "Data Analyst", "Software Engineer",
         "Network Engineer"]
    )

    difficulty = st.selectbox(
        "Difficulty",
        ["Beginner", "Intermediate", "Advanced"]
    )

    mymodel = st.selectbox(
        "Model",
        ["openai/gpt-oss-120b",
         "openai/gpt-oss-20b",
         "qwen/qwen3.8-27b"]
    )

    no_of_questions = st.slider(
        "Number of Questions", 1, 20, 5
    )

    key = st.secrets["GROQ_API_KEY"]

    client = Groq(api_key=key)

    prompt = f"""
    You are an expert technical and HR interviewer.

    Student Information:
    Name: Laxmi K S
    USN: 1SV24AI023
    College: Sridevi Institute of Engineering and Technology
    Degree: Bachelor of Engineering
    Department: AI & ML
    CGPA: 8.98

    Technical Skills:
    Python, Web Development, Machine Learning

    Projects:
    HealAra, NextGen Mines, CRM, LiverTwin

    Selected Job Role: {role}
    Difficulty Level: {difficulty}

    Generate {no_of_questions} frequently asked interview
    questions with answers based on the student's profile.

    Include technical, HR, academic and project-related
    questions.

    Give simple, clear and professional answers.
    Do not invent any achievements or experience.
    """

    if st.button("Generate"):
        with st.spinner("Generating Questions and Answers..."):

            response = client.chat.completions.create(
                model=mymodel,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert and experienced Technical Interviewer."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3
            )

        st.subheader("Interview Questions and Answers")
        st.write(response.choices[0].message.content)
