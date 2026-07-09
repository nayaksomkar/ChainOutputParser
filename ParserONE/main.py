import os

from config import folder_path, prompt
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from parserMain import Resume
from mainfunc import fetch_file_contents, append_resume_json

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

parser = PydanticOutputParser(pydantic_object=Resume)

prompt_template = ChatPromptTemplate.from_template(prompt)
chain = prompt_template | llm | parser

resume_contents = fetch_file_contents(folder_path=folder_path)

resume_id = 1
output_file = os.path.join(os.path.dirname(__file__), "resume.json")

for resume_text in resume_contents:
    result = chain.invoke(
        {
            "resume_text": resume_text,
            "format_instructions": parser.get_format_instructions(),
        }
    )

    resume_data = result.model_dump()
    append_resume_json(
        file_name=output_file,
        resume_content=resume_data,
        resume_id=resume_id,
    )
    resume_id += 1
