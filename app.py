import streamlit as st
from groq import Groq
st.set_page_config(page_title = "myapp_llm", layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Laxmi K S")
st.caption("This application generates Questions and Answers for Interviews")
st.sidebar.title("🚀 AI Interview Assistant")

page = st.sidebar.radio(
    "Navigation",
    ["ℹ️ Info", "👤 My Profile"]
)
if page == "ℹ️ Info":
    st.title("🤖 AI Interview Assistant")
    st.write("Welcome to AI Interview Assistant!")
    st.info("Generate interview questions and answers based on your selected job role and difficulty level.")
  elif page == "👤 My Profile":

    st.title("✨ My Profile")

    st.markdown("""
    <div style="background-color:#172554;padding:25px;border-radius:15px;text-align:center;color:white;">
        <h1>👩‍💻</h1>
        <h2>Laxmi K S</h2>
        <p>AI & ML Student | Future AI Engineer 🚀</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🎓 Academic Information")

    st.write("**👤 Name:** Laxmi K S")
    st.write("**🆔 USN:** 1SV24AI023")
    st.write("**🏫 College:** Shridevi Institute of Engineering and Technology")
    st.write("**💻 Department:** Artificial Intelligence and Machine Learning (AI&ML)")

    st.success("Dream • Learn • Build • Innovate 🚀")
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
difficulty = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"])
mymodel = st.selectbox("Model", ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"])
num_questions = st.slider("Number of Interview Questions", min_value=1, max_value=10, value=5, step=1)
key = st.secrets['GROQ_API_KEY']
prompt = f"Generate exactly {num_questions} interview questions with detailed answers for the job role {role} at {difficulty} difficulty level. Number every question from 1 to {num_questions}. Do not stop at 5 questions. Generate all {num_questions} questions."
client = Groq(api_key = key)
if st.button("Generate"):
  response = client.chat.completions.create(
                          model = mymodel,
                          messages = [
                            {
                              "role" : "system",
                              "content" : "You are an expert and experienced Technical Interviewer"
                            },
                            {
                              "role" : "user",
                              "content" : prompt
                            } ],
    temperature = 0.3
  )
  st.write(response.choices[0].message.content)
