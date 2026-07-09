# ParserTWO

Extract structured product review data from plain-text video transcripts using a LangChain chain with NVIDIA NIM.

## How It Works

1. Raw transcript `.txt` files are read from `transcripts_txt/`
2. Each transcript is passed through a LangChain chain:
   - **Prompt** → instructs the LLM to extract structured fields
   - **LLM** → `ChatNVIDIA` (`openai/gpt-oss-20b`)
   - **Parser** → `PydanticOutputParser` enforces the `TranscriptReview` schema
3. Results are appended to `transcripts.json`

## Input Format

Transcripts should be plain text files in `transcripts_txt/`.

```text
Review Transcript: Dell XPS 16 (2024)

What is up everyone, today we are checking out the Dell XPS 16, a sleek Windows laptop...

The XPS 16 has a gorgeous 16-inch OLED display with a 4K resolution. The colors pop...

Overall, I would rate this laptop 9 out of 10 for its stunning display and build quality.
```

## Output Format

`transcripts.json` is an array of objects:

```json
[
  {
    "review_id": 1,
    "review_content": {
      "product_name": "Dell XPS 16 (2024)",
      "brand": "Dell",
      "category": "Laptop",
      "overall_sentiment": "Positive",
      "key_features": ["16-inch OLED display", "4K resolution"],
      "pros": ["Gorgeous display", "Premium build quality"],
      "cons": ["Runs warm under load"],
      "rating": "9/10",
      "summary": "A sleek Windows laptop with a stunning OLED display..."
    }
  }
]
```

## Schema

| Field | Type | Description |
|-------|------|-------------|
| `product_name` | `str` | Name of the product being reviewed |
| `brand` | `str` | Brand or manufacturer of the product |
| `category` | `str` | Product category (e.g., laptop, phone) |
| `overall_sentiment` | `str` | Overall sentiment: Positive, Negative, or Neutral |
| `key_features` | `list[str]` | Key features mentioned in the review |
| `pros` | `list[str]` | Positive aspects highlighted |
| `cons` | `list[str]` | Negative aspects or drawbacks mentioned |
| `rating` | `str` | Any rating or score given (e.g., 4/5, 8.5/10) |
| `summary` | `str` | Concise review summary |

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
| `parserMain.py` | Pydantic schema (`TranscriptReview`) |
| `config.py` | Prompt template and input folder path |
| `mainfunc.py` | File reading and JSON persistence utilities |
| `main.py` | LangChain chain orchestration |
