# Resume Validator - AI-Powered Resume Validation for Job Applications

A minimal open-source tool for posting job openings and validating resumes against job requirements.

## Features
- Post job openings with specific requirements.
- Upload resumes (PDF/DOCX) for validation.
- Use AI to check for keywords, skills, and experience matching the job description.
- Provide feedback to applicants on how to improve their resumes.

## Tech Stack
- **Backend:** Python + Flask + SQLite
- **Frontend:** HTML/CSS/JS + Bootstrap
- **Resume Parsing:** PyPDF2, python-docx

## Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/fairyfemirins/resume-validator.git
   cd resume-validator
   ```

2. Install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Run the server:
   ```bash
   python app.py
   ```

4. Open `http://localhost:5006` in your browser.

## Usage
1. **Post a Job:** Click "Post a Job" and fill in the job details.
2. **Upload a Resume:** Click "Upload Resume" on a job posting and upload a PDF/DOCX file.
3. **View Feedback:** See the match score and suggestions for improvement.

## License
MIT