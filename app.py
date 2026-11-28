import requests
import streamlit as st
from pypdf import PdfReader

st.title("AI Resume Assistant")
st.write("Compare your resume with a job description.")

uploaded_resume = st.file_uploader("Upload a resume PDF", type=["pdf"])

if uploaded_resume:
    reader = PdfReader(uploaded_resume)
    resume = "\n".join(page.extract_text() or "" for page in reader.pages)

    if not resume.strip():
        st.warning("I couldn't read text from this PDF. Try another PDF or paste the resume text below.")
        resume = st.text_area("Paste your resume text here")
else:
    resume = st.text_area("Paste your resume here")

job_description = st.text_area("Paste the job description here")

if st.button("Analyze"):
    if not resume.strip() or not job_description.strip():
        st.warning("Please provide both a resume and a job description.")
    else:
        prompt = f"""
Compare the resume with the job description.

RESUME:
{resume}

JOB DESCRIPTION:
{job_description}

Use the resume as the only evidence about the candidate.
Treat the job description as the employer's requirements.
Assess only requirements stated in the job description.
For each requirement, If a skill appears in the resume's Skills section, mark it as "Listed" even if no project demonstrates it. Only list requirements that appear in the job description. from the resume that support your decision.
If you cannot find supporting words, mark it "Not clearly shown".
Do notNever provide example percentages, counts, or achievements. If a metric would help, tell the user to add only a real, verifiable number. experience, skills, achievements, or numbers.
Suggest adding a skill or experience only if it is true for the candidate.

Use these headings:
1. Match assessment
2. Requirements shown, with resume evidence
3. Requirements not clearly shown
4. Resume improvement suggestions
"""

        with st.spinner("Analyzing..."):
            try:
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": "llama3.2",
                        "prompt": prompt,
                        "stream": False,
                    },
                    timeout=120,
                )

                if response.ok:
                    st.subheader("Analysis")
                    st.write(response.json()["response"])
                else:
                    st.error(f"Ollama returned an error: {response.text}")

            except requests.exceptions.RequestException:
                st.error("Could not connect to Ollama. Make sure Ollama is running.")