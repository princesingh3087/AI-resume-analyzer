# AI Resume Analyzer

An AI-powered Resume Analyzer that uses Large Language Models (LLMs) to analyze resumes and job descriptions, extract relevant information, and evaluate how well a resume matches a job.

## Features

* Resume parsing
* Job description parsing
* Extracts structured information using Pydantic
* Uses an LLM to analyze resume and job description
* Resume-to-job matching
* Calculates a resume matching score
* Identifies matched and missing skills
* Uses JSON structured output
* Supports PDF resume parsing
* Environment variables for securely storing API keys

## Technologies Used

* Python
* Groq API
* Large Language Models (LLMs)
* Pydantic
* PyMuPDF / PDF parsing
* uv
* JSON

## Project Structure

```text
AI Resume Analyzer
│
├── main.py                 # Main entry point
├── airesumeanalyzer.py     # Resume analyzer workflow
├── resume_analyzer.py      # Resume analysis logic
├── score.py                # Resume matching score
├── parsers.py              # Resume/job parsing
├── models.py               # Pydantic data models
├── prompt.py               # Prompt definitions
├── llm.py                  # LLM API calls
├── pyproject.toml          # Project dependencies
├── uv.lock                 # Locked dependencies
├── README.md               # Project documentation
├── .gitignore              # Files ignored by Git
└── .env                    # API key (not uploaded to GitHub)
```

## How It Works

The project follows this general workflow:

```text
Resume PDF
     │
     ▼
Resume Parser
     │
     ▼
Structured Resume Data
     │
     │
     ├──────────────┐
     │              │
     ▼              ▼
Job Description   Resume
     │              │
     └──────┬───────┘
            ▼
          LLM
            │
            ▼
      Resume Analysis
            │
            ▼
      Matching Score
            │
            ▼
   Matched / Missing Skills
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/ai-resume-analyzer.git
```

Move into the project directory:

```bash
cd ai-resume-analyzer
```

Create and activate a virtual environment if required.

If you are using `uv`, install the project dependencies with:

```bash
uv sync
```

## API Key Setup

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

The `.env` file is included in `.gitignore`, so your API key will not be uploaded to GitHub.

**Never share or commit your API key publicly.**

## Running the Project

Run the main program with:

```bash
uv run main.py
```

If your project uses another entry file, run that file instead:

```bash
uv run airesumeanalyzer.py
```

## Input

The analyzer can work with:

* Resume PDF
* Job description text

The resume information is extracted and converted into structured data before being analyzed.

## Output

The analyzer can provide information such as:

* Candidate details
* Skills
* Education
* Experience
* Matched skills
* Missing skills
* Resume-job matching score

## Prompt Engineering

The project uses structured prompts containing concepts such as:

* Role
* Task
* Context
* Constraints
* Output format
* Fallback behavior

This helps the LLM produce more consistent and structured results.

## Security

Sensitive files are excluded from Git using `.gitignore`.

The following files/folders should not be uploaded:

```text
.env
.venv/
__pycache__/
resumes/
```

## Future Improvements

* Add a web interface
* Add multiple resume comparison
* Improve resume scoring
* Add job recommendation
* Add skill-gap analysis
* Add downloadable analysis reports
* Add database support

## Author

Prince Singh

AI Resume Analyzer project built as part of learning and developing AI Engineering applications.
