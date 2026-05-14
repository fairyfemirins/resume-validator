from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "supersecretkey")
app.config["UPLOAD_FOLDER"] = "uploads"
app.config["ALLOWED_EXTENSIONS"] = {"pdf", "docx", "jpg", "png"}

# Ensure upload folder exists
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in app.config["ALLOWED_EXTENSIONS"]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/post_job", methods=["GET", "POST"])
def post_job():
    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        requirements = request.form.get("requirements")
        
        # In a real app, save to database
        flash("Job posted successfully!", "success")
        return redirect(url_for("index"))
    return render_template("post_job.html")


@app.route("/apply/<job_id>", methods=["GET", "POST"])
def apply(job_id):
    if request.method == "POST":
        # Check if the post request has the file part
        if "resume" not in request.files or "documents" not in request.files:
            flash("No file selected!", "danger")
            return redirect(request.url)
        
        resume = request.files["resume"]
        documents = request.files.getlist("documents")
        
        if resume.filename == "" or any(doc.filename == "" for doc in documents):
            flash("No file selected!", "danger")
            return redirect(request.url)
        
        if resume and allowed_file(resume.filename):
            resume_filename = secure_filename(resume.filename)
            resume.save(os.path.join(app.config["UPLOAD_FOLDER"], resume_filename))
        
        for doc in documents:
            if doc and allowed_file(doc.filename):
                doc_filename = secure_filename(doc.filename)
                doc.save(os.path.join(app.config["UPLOAD_FOLDER"], doc_filename))
        
        flash("Application submitted successfully!", "success")
        return redirect(url_for("index"))
    
    # In a real app, fetch job details from database
    job = {"id": job_id, "title": "Sample Job", "description": "Sample Description"}
    return render_template("apply.html", job=job)


if __name__ == "__main__":
    app.run(debug=True)