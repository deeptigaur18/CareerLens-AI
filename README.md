# CareerLens AI — Intelligent Resume & Job Fit Analyzer


CareerLens AI is a full-stack web application that analyzes PDF resumes against job descriptions and provides actionable career insights.


## Live Demo


https://careerlens-ai-9emp.onrender.com


## Features


- PDF resume upload and text extraction
- Dynamic ATS compatibility scoring
- Resume-to-job-description matching
- Matched and missing skill detection
- Keyword alignment analysis
- Experience and project relevance analysis
- Resume improvement recommendations
- Job role recommendations
- Personalized interview questions
- Responsive web interface
- Public cloud deployment


## Tech Stack


- Python
- Flask
- PyMuPDF
- HTML5
- CSS3
- JavaScript
- Gunicorn
- Render
- Git
- GitHub


## How It Works


```text
Resume PDF
    ↓
PDF Text Extraction
    ↓
Resume & Job Description Analysis
    ↓
Skill & Keyword Matching
    ↓
ATS Score Calculation
    ↓
Skill Gap Detection
    ↓
Job Role Recommendations
    ↓
Interview Preparation
ATS Analysis

CareerLens evaluates multiple aspects of a resume:

Metric	Description
Skills Match	Compares required and available skills
Keyword Match	Measures relevant keyword alignment
Experience	Evaluates relevant experience
Projects	Identifies relevant project evidence
ATS Score	Combines multiple matching signals

The system evaluates 40+ technical and professional skills.

Job Role Recommendations

The application recommends suitable roles based on detected skills and job requirements, including:

Backend Developer
Python Developer
Software Engineer
Frontend Developer
Data Analyst
Machine Learning Engineer
Interview Preparation

CareerLens generates role-relevant interview questions based on the technologies and requirements detected in the target job description.

Project Structure
CareerLens-AI/
├── main.py
├── index.html
├── style.css
├── script.js
├── requirements.txt
└── .gitignore
Local Setup
git clone https://github.com/YOUR_USERNAME/CareerLens-AI.git
cd CareerLens-AI
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py

Open http://127.0.0.1:5000 in your browser.

Deployment

The application is deployed using Flask, Gunicorn, and Render.

Production start command:

gunicorn main:app
Future Improvements
Semantic similarity using NLP
LLM-powered resume feedback
Advanced resume section analysis
Job description summarization
Downloadable analysis reports
User authentication and analysis history
Author

Deepti Gaur

CareerLens AI demonstrates practical experience in Python backend development, PDF processing, resume-job matching, algorithmic scoring, frontend development, and cloud deployment.
