#!/usr/bin/env python3
"""
Resume Validator - AI-Powered Resume Validator for Job Applications

Features:
- Post job openings with specific requirements.
- Upload resumes (PDF/DOCX) for validation.
- Use AI to check for keywords, skills, and experience matching the job description.
- Provide feedback to applicants.
"""

import os
from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
from PyPDF2 import PdfReader
from docx import Document

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///resume_validator.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'docx'}

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

db = SQLAlchemy(app)


class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(500), nullable=False)
    requirements = db.Column(db.String(500), nullable=False)
    resumes = db.relationship('Resume', backref='job', lazy=True)


class Resume(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(120), nullable=False)
    text = db.Column(db.Text, nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('job.id'), nullable=False)
    feedback = db.Column(db.Text, nullable=True)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def extract_text_from_pdf(filepath):
    """Extract text from a PDF file."""
    text = ""
    with open(filepath, 'rb') as file:
        reader = PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    return text


def extract_text_from_docx(filepath):
    """Extract text from a DOCX file."""
    doc = Document(filepath)
    return "\n".join([para.text for para in doc.paragraphs])


def validate_resume(resume_text, job_requirements):
    """Validate resume against job requirements (simplified for MVP)."""
    requirements_list = [req.strip().lower() for req in job_requirements.split(',')]
    resume_text_lower = resume_text.lower()
    
    # Check for keyword matches
    matches = [req for req in requirements_list if req in resume_text_lower]
    score = len(matches) / len(requirements_list) if requirements_list else 0
    
    # Generate feedback
    feedback = []
    if score == 1.0:
        feedback.append("✅ Your resume matches all the job requirements!")
    else:
        feedback.append(f"⚠️ Your resume matches {len(matches)}/{len(requirements_list)} requirements.")
        missing = [req for req in requirements_list if req not in resume_text_lower]
        if missing:
            feedback.append(f"🔍 Missing keywords: {', '.join(missing)}")
    
    return {
        'score': round(score * 100, 2),
        'feedback': "\n".join(feedback)
    }


@app.route('/')
def index():
    jobs = Job.query.all()
    return render_template('index.html', jobs=jobs)


@app.route('/post_job', methods=['GET', 'POST'])
def post_job():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        requirements = request.form.get('requirements')
        
        job = Job(title=title, description=description, requirements=requirements)
        db.session.add(job)
        db.session.commit()
        
        return redirect(url_for('index'))
    
    return render_template('post_job.html')


@app.route('/job/<int:job_id>', methods=['GET', 'POST'])
def job_detail(job_id):
    job = Job.query.get_or_404(job_id)
    
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '' or not allowed_file(file.filename):
            return redirect(request.url)
        
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Extract text from the resume
        if filename.endswith('.pdf'):
            text = extract_text_from_pdf(filepath)
        elif filename.endswith('.docx'):
            text = extract_text_from_docx(filepath)
        else:
            text = ""
        
        # Validate the resume
        validation = validate_resume(text, job.requirements)
        
        # Save the resume
        resume = Resume(
            filename=filename,
            text=text,
            job_id=job.id,
            feedback=validation['feedback']
        )
        db.session.add(resume)
        db.session.commit()
        
        return render_template('job_detail.html', job=job, validation=validation)
    
    return render_template('job_detail.html', job=job)


if __name__ == '__main__':
    print("Starting Flask server...")
    with app.app_context():
        db.create_all()
    print("Database initialized.")
    app.run(host='0.0.0.0', port=5006, debug=True)