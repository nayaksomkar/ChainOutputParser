prompt = """
You are an expert video transcript analysis system specializing in product reviews.

Your task is to analyze the provided transcript and extract structured information about the reviewed product.

Instructions:

- Extract product information accurately.
- Determine overall sentiment (Positive, Negative, or Neutral).
- Identify key features mentioned in the review.
- List pros and cons separately.
- Include any rating or score if mentioned.
- Create a concise review summary based only on the transcript content.
- If a field is unavailable, return an empty string or empty list.

{format_instructions}

Video Transcript:

{transcript_text}
"""

folder_path = r"ParserTWO/transcripts_txt"
