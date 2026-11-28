# AI Resume Assistant

A beginner-friendly GenAI app that compares a resume with a job description. Upload a text-based PDF resume, paste a job description, and get suggestions for tailoring the resume.

## Features

- Upload a resume as a PDF
- Paste a job description
- Compare them using the Llama 3.2 model through Ollama
- Show skills and experience that may need more evidence

## Built with

- Python
- Streamlit
- Ollama and Llama 3.2
- pypdf

## Run it locally

1. Install Python and Ollama.
2. In Ollama, make sure the `llama3.2` model is available.
3. Open a terminal in this project folder and install the packages:

   `python -m pip install streamlit requests pypdf`

4. Start the app:

   `python -m streamlit run app.py`

## Notes

The app sends resume text to Ollama running locally on your computer. It works best with PDFs that contain selectable text; scanned image PDFs may not extract correctly. AI suggestions can be wrong, so verify every claim and only include skills and achievements that are true.