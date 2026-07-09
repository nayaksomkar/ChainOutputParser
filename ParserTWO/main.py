import os

from config import folder_path, prompt
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from parserMain import TranscriptReview
from mainfunc import fetch_file_contents, append_transcript_json

load_dotenv()

api_key = os.getenv("NVIDIA_API_KEY")
if not api_key:
    raise EnvironmentError("NVIDIA_API_KEY is not set in the environment.")

llm = ChatNVIDIA(
    model="openai/gpt-oss-20b",
    api_key=api_key,
    temperature=0.8,
    top_p=1,
)

parser = PydanticOutputParser(pydantic_object=TranscriptReview)

prompt_template = ChatPromptTemplate.from_template(prompt)
chain = prompt_template | llm | parser

transcript_contents = fetch_file_contents(folder_path=folder_path)

review_id = 1
output_file = os.path.join(os.path.dirname(__file__), "transcripts.json")

for transcript_text in transcript_contents:
    result = chain.invoke(
        {
            "transcript_text": transcript_text,
            "format_instructions": parser.get_format_instructions(),
        }
    )

    review_data = result.model_dump()
    append_transcript_json(
        file_name=output_file,
        review_content=review_data,
        review_id=review_id,
    )
    review_id += 1
