import re
import markdown
from typing import Any
from pydantic import BaseModel

def collect_strings(obj: Any) -> list[str]:
    strings = []

    if isinstance(obj, BaseModel):
        # Use model_dump for consistency
        data = obj.model_dump()
        for value in data.values():
            strings.extend(collect_strings(value))

    elif isinstance(obj, dict):
        for value in obj.values():
            strings.extend(collect_strings(value))

    elif isinstance(obj, list):
        for item in obj:
            strings.extend(collect_strings(item))

    elif isinstance(obj, str):
        strings.append(obj)

    return strings

def markdown_to_html(markdown_list: list[str]) -> str:
    combined_markdown = "\n\n".join(markdown_list)
    html_output = markdown.markdown(combined_markdown, extensions=['extra'])
    return html_output