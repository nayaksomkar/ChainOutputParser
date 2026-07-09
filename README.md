# ChainOutputParser

Turn unstructured text (resumes, transcripts, reviews) into structured JSON using LangChain and LLMs.

## Project Structure

```
ChainOutputParser/
├── ParserONE/
│   ├── config.py
│   ├── main.py
│   ├── mainfunc.py
│   ├── parserMain.py
│   ├── resume.json
│   ├── resume_txt/
│   └── README.md
├── ParserTWO/
│   └── README.md
├── .gitignore
├── .python-version
└── pyproject.toml
```

## Setup

```bash
uv venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uv pip install -e .
```

Create a `.env` file:

```env
NVIDIA_API_KEY=your_key_here
```

## Run

```bash
python ParserONE/main.py
```

Output is written to `ParserONE/resume.json`.

## Modules

| Module | Purpose |
|--------|---------|
| `ParserONE` | Resume text → structured JSON extraction |
| `ParserTWO` | Video transcript → sentiment / feature extraction (planned) |
