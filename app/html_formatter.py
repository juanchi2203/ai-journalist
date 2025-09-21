import re
import markdown
from typing import Any
from pydantic import BaseModel

def format_article_in_html(article):
    title_html = f"<h1>{article['headline']}<h1>"
    pub_date_html = f"<p>{article['publication_date']}</p>"
    html_summary = f"<p><strong>{article['summary']}</strong></p>"
    normalized_body = re.sub('\n\n', '</p><p>', article['body'])
    body_html = f"<p>{normalized_body}</p>"

    article_html = "".join([title_html, pub_date_html, html_summary, body_html])

    return article_html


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