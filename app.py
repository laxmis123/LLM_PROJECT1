import streamlit as st
from groq import Groq
st.set_page_config(page_title = "myapp_llm", layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Laxmi K S")
st.caption("This application generates Questions and Answers for Interviews")
logy")
   
st.sidebar.title("🚀 AI Interview Assistant")

st.sidebar.markdown("---")

st.sidebar.subheader("👤 My Profile")
st.sidebar.markdown("### Laxmi K S")
st.sidebar.caption("Aspiring AI Engineer")

st.sidebar.write("🆔 USN: 1SV24AI023")
st.sidebar.write("🏫 Shridevi Institute of Engineering and Technology")
st.sidebar.write("💻 Department: AI & ML")

st.sidebar.markdown("---")
st.sidebar.info("Learn Today | Lead Tomorrow 🚀")
```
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
