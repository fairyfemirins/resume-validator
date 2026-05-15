# Resume Validator: Design Decisions & Rationale

## Overview
This document explains the design decisions behind **Resume Validator**, a minimal open-source tool for posting job openings and validating resumes against job requirements.

## Tech Stack Choices
### 1. **Backend: Flask + SQLite (Python)**
   - **Why?** Lightweight, easy to deploy, and integrates well with SQLite for local storage.
   - **Alternatives Considered:** Django (overkill for MVP), FastAPI (less mature for simple projects).

### 2. **Frontend: HTML/CSS/JS + Bootstrap**
   - **Why?** Simple, no build step, and works out of the box with Flask.
   - **Alternatives Considered:** React/Vue (unnecessary complexity for MVP).

### 3. **Resume Parsing: PyPDF2 + python-docx**
   - **Why?** Lightweight libraries for extracting text from PDF and DOCX files.
   - **Alternatives Considered:**
     - **pdfminer.six:** More complex setup.
     - **Apache Tika:** Requires Java and heavier dependencies.

## Key Design Decisions
### 1. **Keyword-Based Validation**
   - **How?** Uses a **simplified keyword matching algorithm** to compare resumes against job requirements.
   - **Limitations:** Does not account for context, grammar, or advanced semantic analysis.
   - **Future Work:** Integrate NLP libraries (e.g., spaCy) for more accurate validation.

### 2. **No User Authentication (MVP)**
   - **Why?** Simplifies the MVP and focuses on core functionality.
   - **Future Work:** Add user authentication for job posters and applicants.

### 3. **File-Based Storage**
   - **Why?** Simplifies the MVP by storing resumes as files.
   - **Future Work:** Add cloud storage (e.g., AWS S3) for scalability.

## Challenges & Workarounds
### 1. **Resume Parsing Errors**
   - **Issue:** Some PDFs/DOCX files may not parse correctly.
   - **Workaround:** Added error handling and fallback to raw text extraction.

### 2. **Port Conflicts**
   - **Issue:** Flask server failed to start due to port 5000/5001/5002/5003/5004/5005 being in use.
   - **Workaround:** Switched to port 5006.

### 3. **File Upload Limitations**
   - **Issue:** The browser tool does not support file inputs directly.
   - **Workaround:** Tested the `/job/<id>` endpoint using `curl`.

## License
MIT