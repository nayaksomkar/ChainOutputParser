# ParserONE

Extract structured resume data from plain-text resumes using a LangChain chain with NVIDIA NIM.

## How It Works

1. Raw resume `.txt` files are read from `resume_txt/`
2. Each resume is passed through a LangChain chain:
   - **Prompt** → instructs the LLM to extract structured fields
   - **LLM** → `ChatNVIDIA` (`openai/gpt-oss-20b`)
   - **Parser** → `PydanticOutputParser` enforces the `Resume` schema
3. Results are appended to `resume.json`

## Input Format

Resumes should be plain text files in `resume_txt/`.

```text
Aarav Sharma

Email: aarav.sharma@example.com
Phone: +91 9876543210

Professional Summary
AI and Machine Learning Engineer with 3 years of experience...

Skills
Python, Machine Learning, PyTorch, LangChain, Docker

Work Experience
Machine Learning Engineer – TechNova Solutions (2023–Present)
* Developed a customer support chatbot using LangChain.
* Improved response accuracy by 28%.

Projects
Resume Screening System
* Built an ATS-style resume ranking application.

Education
Bachelor of Technology in Computer Science
Visvesvaraya Technological University
2022

Certifications
* AWS Certified Cloud Practitioner
* Deep Learning Specialization (Coursera)
```

## Output Format

`resume.json` is an array of objects:

```json
[
  {
    "resume_id": 1,
    "resume_content": {
      "name": "Aarav Sharma",
      "email": "aarav.sharma@example.com",
      "phone": "+91 9876543210",
      "skills": ["Python", "Machine Learning", "PyTorch"],
      "experience": ["Machine Learning Engineer at TechNova..."],
      "projects": ["Resume Screening System: Built an ATS-style..."],
      "education": ["Bachelor of Technology in Computer Science, VTU, 2022"],
      "certifications": ["AWS Certified Cloud Practitioner"],
      "summary": "AI and Machine Learning Engineer with 3 years..."
    }
  }
]
```

## Schema

| Field | Type | Description |
|-------|------|-------------|
| `name` | `str` | Full name of the candidate |
| `email` | `str` | Email address |
| `phone` | `str` | Phone number |
| `skills` | `list[str]` | Technical and professional skills |
| `experience` | `list[str]` | Work experience summaries |
| `projects` | `list[str]` | Project titles and summaries |
| `education` | `list[str]` | Educational qualifications |
| `certifications` | `list[str]` | Certifications and courses |
| `summary` | `str` | Professional summary |

## Setup

```bash
uv venv
source .venv/bin/activate
uv pip install -e ..
```

Create a `.env` file in the project root:

```env
NVIDIA_API_KEY=nvapi-...
```

## Run

```bash
python main.py
```

## Files

| File | Purpose |
|------|---------|
| `parserMain.py` | Pydantic schema (`Resume`) |
| `config.py` | Prompt template and input folder path |
| `mainfunc.py` | File reading and JSON persistence utilities |
| `main.py` | LangChain chain orchestration |
