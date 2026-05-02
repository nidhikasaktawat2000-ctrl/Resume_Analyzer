from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename

from nlp_utils import analyze_resume_against_job, extract_text_from_pdf


BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"
JOB_DESCRIPTION_FILE = BASE_DIR / "data" / "job_description.txt"
ALLOWED_EXTENSIONS = {"pdf"}


app = Flask(__name__)
app.config["SECRET_KEY"] = "resume-analyzer-secret-key"
app.config["UPLOAD_FOLDER"] = str(UPLOAD_FOLDER)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def load_job_description() -> str:
    if not JOB_DESCRIPTION_FILE.exists():
        return ""
    return JOB_DESCRIPTION_FILE.read_text(encoding="utf-8")


@app.route("/", methods=["GET", "POST"])
def index():
    job_description = load_job_description()

    if request.method == "POST":
        resume = request.files.get("resume")

        if not resume or resume.filename == "":
            flash("Please upload a resume PDF file.", "danger")
            return redirect(url_for("index"))

        if not allowed_file(resume.filename):
            flash("Only PDF files are supported.", "danger")
            return redirect(url_for("index"))

        UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
        filename = secure_filename(resume.filename)
        saved_path = UPLOAD_FOLDER / filename
        resume.save(saved_path)

        resume_text = extract_text_from_pdf(saved_path)
        if not resume_text.strip():
            flash("Could not extract text from the uploaded PDF.", "danger")
            return redirect(url_for("index"))

        analysis = analyze_resume_against_job(resume_text, job_description)
        return render_template(
            "result.html",
            analysis=analysis,
            uploaded_filename=filename,
            job_description=job_description,
        )

    return render_template("index.html", job_description=job_description)


if __name__ == "__main__":
    app.run(debug=True)
