from flask import Flask, request, jsonify, send_from_directory
import os
import fitz
import re

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Latest uploaded resume text
resume_text = ""


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/style.css")
def style():
    return send_from_directory(".", "style.css")


@app.route("/script.js")
def script():
    return send_from_directory(".", "script.js")


@app.route("/upload", methods=["POST"])
def upload_resume():

    global resume_text

    if "resume" not in request.files:
        return jsonify({
            "success": False,
            "message": "No resume uploaded."
        })

    file = request.files["resume"]

    if file.filename == "":
        return jsonify({
            "success": False,
            "message": "Please select a resume."
        })

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({
            "success": False,
            "message": "Only PDF files are supported."
        })

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        "current_resume.pdf"
    )

    file.save(filepath)

    try:

        document = fitz.open(filepath)

        extracted_text = ""

        for page in document:
            extracted_text += page.get_text()

        document.close()

        resume_text = extracted_text

        if not resume_text.strip():
            return jsonify({
                "success": False,
                "message": "Could not extract text from this PDF."
            })

        return jsonify({
            "success": True,
            "message": "Resume uploaded and analyzed successfully.",
            "filename": file.filename,
            "characters": len(resume_text)
        })

    except Exception as error:

        return jsonify({
            "success": False,
            "message": f"Could not read PDF: {str(error)}"
        })


@app.route("/analyze", methods=["POST"])
def analyze():

    global resume_text

    data = request.get_json()

    job_description = data.get(
        "job_description",
        ""
    )

    if not resume_text.strip():

        return jsonify({
            "success": False,
            "message": "Please upload your resume first."
        })

    if not job_description.strip():

        return jsonify({
            "success": False,
            "message": "Please enter a job description."
        })

    # Common technical and professional skills
    skills = [
        "python",
        "java",
        "c++",
        "c",
        "javascript",
        "typescript",
        "html",
        "css",
        "react",
        "angular",
        "node.js",
        "node",
        "flask",
        "django",
        "fastapi",
        "sql",
        "mysql",
        "postgresql",
        "mongodb",
        "nosql",
        "git",
        "github",
        "docker",
        "kubernetes",
        "aws",
        "azure",
        "gcp",
        "rest api",
        "api",
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "data analysis",
        "pandas",
        "numpy",
        "tensorflow",
        "pytorch",
        "power bi",
        "excel",
        "linux",
        "communication",
        "problem solving",
        "teamwork"
    ]

    resume_lower = resume_text.lower()
    job_lower = job_description.lower()

    matched_skills = []
    missing_skills = []

    for skill in skills:

        resume_has_skill = skill in resume_lower
        job_needs_skill = skill in job_lower

        if job_needs_skill and resume_has_skill:
            matched_skills.append(skill.title())

        elif job_needs_skill and not resume_has_skill:
            missing_skills.append(skill.title())

    # Remove duplicates
    matched_skills = list(dict.fromkeys(matched_skills))
    missing_skills = list(dict.fromkeys(missing_skills))

    # Calculate ATS score
    total_required = len(matched_skills) + len(missing_skills)

    if total_required > 0:
        skill_score = (
            len(matched_skills) / total_required
        ) * 100
    else:
        skill_score = 50

    # Keyword matching
    job_words = set(
        re.findall(
            r"\b[a-zA-Z][a-zA-Z0-9+#.-]{2,}\b",
            job_lower
        )
    )

    resume_words = set(
        re.findall(
            r"\b[a-zA-Z][a-zA-Z0-9+#.-]{2,}\b",
            resume_lower
        )
    )

    important_words = [
        word
        for word in job_words
        if word in resume_words
    ]

    keyword_score = min(
        len(important_words) * 2,
        100
    )

    # Final ATS score
    score = round(
        (skill_score * 0.7) +
        (keyword_score * 0.3)
    )

    score = max(0, min(score, 100))

    # Strengths
    strengths = []

    if len(matched_skills) >= 5:
        strengths.append(
            "Strong technical skill alignment with the job."
        )
    elif len(matched_skills) > 0:
        strengths.append(
            "Your resume contains several relevant skills."
        )
    else:
        strengths.append(
            "Resume analysis completed successfully."
        )

    if len(resume_text) >= 1000:
        strengths.append(
            "Resume contains substantial professional content."
        )

    if "project" in resume_lower:
        strengths.append(
            "Projects are mentioned in your resume."
        )

    if "github" in resume_lower:
        strengths.append(
            "GitHub experience or projects are mentioned."
        )

    # Recommendations
    recommendations = []

    if missing_skills:
        recommendations.append(
            "Consider adding experience with: "
            + ", ".join(missing_skills[:5])
        )

    if "project" not in resume_lower:
        recommendations.append(
            "Add 2-3 relevant technical projects."
        )

    if "github" not in resume_lower:
        recommendations.append(
            "Add a public GitHub profile or project links."
        )

    if len(resume_text) < 1000:
        recommendations.append(
            "Add more detailed descriptions of your work and projects."
        )

    if not recommendations:
        recommendations.append(
            "Your resume has good alignment. "
            "Focus on measurable achievements."
        )

    return jsonify({

        "success": True,

        "result": {

            "score": score,

            "matched_skills": matched_skills,

            "missing_skills": missing_skills,

            "strengths": strengths,

            "recommendations": recommendations

        }

    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )