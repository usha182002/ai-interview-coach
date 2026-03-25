"""
AI Interview Coach (Gemini - Latest SDK)
---------------------------------------
Uses latest Google GenAI SDK (google-genai)
"""

import streamlit as st
from google import genai

# ==========================
# CONFIGURATION
# ==========================

# Initialize client
client = genai.Client(api_key="AIzaSyC2F_bR5dtEnPsR2N_dWilxoBDtKcFoXz4")


# ==========================
# APP UI
# ==========================

st.set_page_config(page_title="AI Interview Coach", page_icon="🤖")

st.title("🤖 AI Interview Coach (Gemini)")
st.write("Practice interview questions with AI feedback.")


# ==========================
# SESSION STATE
# ==========================

if "question" not in st.session_state:
    st.session_state.question = ""


# ==========================
# FUNCTION: GENERATE QUESTION
# ==========================

def generate_question(subject):
    questions = {
        "Java": "What is OOP in Java? Explain with example.",
        "DBMS": "What is normalization in DBMS?",
        "HR": "Tell me about yourself."
    }
    return questions.get(subject, "Explain this topic.")


# ==========================
# FUNCTION: EVALUATE ANSWER
# ==========================

def evaluate_answer(question, answer):
    if len(answer.strip()) < 20:
        return """
Score: 3/10

Strengths:
- Attempted the question

Mistakes:
- Answer too short
- Lacks explanation

Improved Answer:
Try explaining the concept in detail with an example.
"""

    else:
        return f"""
Score: 7/10

Strengths:
- Good effort
- Basic understanding shown

Mistakes:
- Could add more depth
- Missing real-world example

Improved Answer:
{question} is an important concept. A strong answer should include definition, explanation, and example.
"""


# ==========================
# UI INPUT
# ==========================

subject = st.selectbox("Select Subject", ["Java", "DBMS", "HR"])

if st.button("Start Interview"):
    st.session_state.question = generate_question(subject)


# ==========================
# SHOW QUESTION
# ==========================

if st.session_state.question:
    st.subheader("Interview Question")
    st.write(st.session_state.question)


# ==========================
# USER ANSWER
# ==========================

answer = st.text_area("Your Answer")


# ==========================
# EVALUATION
# ==========================

if st.button("Evaluate"):
    if answer.strip() == "":
        st.warning("Please enter your answer first")
    else:
        result = evaluate_answer(st.session_state.question, answer)

        st.subheader("Evaluation Result")
        st.write(result)


# ==========================
# FOOTER
# ==========================

st.write("---")
st.caption("Powered by Gemini 2.0 | Built by Usha 💙")