# AI-Powered Resume Validator

A web-based tool for validating job applicants' resumes and supporting documents using AI. Companies can post job listings, and applicants must upload resumes along with proof of credentials (e.g., certificates, transcripts). The system uses AI to verify authenticity and generate a trust score.

## Features (MVP)
- **Job Listings:** Companies can post job openings.
- **Document Upload:** Applicants upload resumes and supporting documents.
- **AI Validation:** Check for fake degrees, verify work experience, and match skills to job requirements.
- **Trust Score:** Generate a score based on document authenticity and relevance.
- **Dashboard:** Companies can view applicant trust scores and documents.

## Technical Architecture

### Backend
- **Framework:** Flask (Python)
- **Database:** SQLite (for job listings and user data)
- **File Handling:** Werkzeug for secure file uploads
- **AI:** spaCy (NLP for resume parsing), PyPDF2 (document extraction), scikit-learn (trust score model)

### Frontend
- **Framework:** Bootstrap (HTML/CSS/JavaScript)
- **Features:**
  - Responsive design (mobile/desktop)
  - Job posting form
  - Document upload form

### Data Flow
1. Company posts a job listing.
2. Applicant uploads resume and supporting documents.
3. AI validates documents and generates a trust score.
4. Company views applicant trust scores and documents.

## Roadmap
- **User Accounts:** Companies and applicants can create profiles.
- **Automated Interviews:** AI-powered video interviews.
- **Skill Assessments:** Online tests for applicants.
- **Analytics:** Insights for companies (e.g., average trust score per job).

## License
MIT