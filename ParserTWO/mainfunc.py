import json
import os
from typing import List


def fetch_file_contents(folder_path: str) -> List[str]:
    """Read and return the text contents of every file in the folder."""
    file_contents = []

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)
        with open(file_path, "r", encoding="utf-8") as file:
            file_contents.append(file.read())

    return file_contents


def append_transcript_json(file_name: str, review_content: dict, review_id: int) -> None:
    """Append a structured review to a JSON array file.

    Creates the file with an empty array if it does not exist or is empty.
    """
    data = []

    if os.path.exists(file_name) and os.path.getsize(file_name) > 0:
        with open(file_name, "r", encoding="utf-8") as json_file:
            data = json.load(json_file)

    data.append({"review_id": review_id, "review_content": review_content})

    with open(file_name, "w", encoding="utf-8") as json_file:
        json.dump(data, json_file, indent=4, ensure_ascii=False)
