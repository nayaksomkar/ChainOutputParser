prompt = """
You are an expert resume information extraction system.

Your task is to analyze the provided resume text and extract all relevant information.

Instructions:

- Extract information accurately.
- Use only information present in the resume.
- Do not invent missing details.
- If a field is unavailable, return an empty string or empty list.
- Extract skills as individual items.
- Extract work experiences as separate list entries.
- Extract projects as separate list entries.
- Extract education entries as separate list items.
- Extract certifications as separate list items.
- Create a concise professional summary based on the resume content.

{format_instructions}

Resume Text:

{resume_text}
"""

folder_path = r"ParserONE/resume_txt"
