import os
import re
import json
from datetime import datetime, timedelta, date
from typing import Literal
from openai import AsyncOpenAI
from app.logger import logger
from app.schemas import EditorialeSchema, CronacaSchema, IntervistaSchema, SourceExtractedDateSchema
from app.prompt_jinja import render_system_message, render_user_message
from app.html_formatter import markdown_to_html, collect_strings

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

async def generate_article(
        article_type: Literal["editoriale", "cronaca", "intervista"],
        article_source: str
):
    ''' Function that generates an article based on the provided type and source text.

    Parameters:
    - article_type: The type of article to generate. Must be one of "editoriale", "cronaca", or "intervista".
    - article_source: The source text from which to generate the article.
    Returns:
    - The generated article in HTML format.
     '''

    logger.info('Extracting source publication date to normalize source text.')
    extracted_source_date = json.loads(await _extract_source_date(article_source))

    extracted_source_date_str = extracted_source_date['publication_date']

    logger.info('Normalizing source text.')
    normalized_article_source = _normalize_source_time(article_source, extracted_source_date_str)

    article_schemas = {
        "editoriale": EditorialeSchema,
        "cronaca": CronacaSchema,
        "intervista": IntervistaSchema
    }

    schema = article_schemas[article_type]

    system_message = render_system_message(article_type)
    user_message = render_user_message(
        section=article_type,
        today=str(date.today()),
        source=normalized_article_source
    )
    prompt = [
        {"role": "system", "content": system_message},
        {"role": "user", "content": user_message}
    ]

    for msg in prompt:
        print(msg['content'])

    try:
        logger.info(f'Generating article. Section: {article_type.title()}')
        article_generation = await client.chat.completions.parse(
            messages=prompt,
            model='gpt-4.1',
            response_format=schema
        )
    except Exception as e:
        raise Exception(f"Error while generating article: {e}")

    article_bm = schema.parse_raw(article_generation.choices[0].message.content)

    markdown_list = collect_strings(article_bm)

    html_article = markdown_to_html(markdown_list)

    return html_article



async def _extract_source_date(source: str):
    '''
    Function that extracts the publication date from the source text using an LLM.
    What for?: To normalize deictic temporal expressions in the source text (e.g., "yesterday", "today", "last week") using absolute dates.
    This is important to avoid misinterpretations by the LLM when writing the article.

    Parameters:
    - source: The source text from which to extract the publication date.
    Returns:
    - The extracted publication date in 'yyyy/mm/dd' format.
    '''

    user_prompt = """Che giorno è stata pubblicata questa fonte? Risponde seguendo il pattern: 'yyyy/mm/dd'.

            Usa formato json con la chiave 'publication_date'.

            ###Fonte###
            {source}
            ###

            ###Data di pubblicazione della fonte###
            """

    user_prompt = user_prompt.format(source=source)

    messages = [{
        "role": "system",
        "content": "Sei un analista di fonti di notizie."
        },
        {
            "role": "user",
            "content": user_prompt
        }]

    try:
        date_extraction = await client.chat.completions.parse(
            messages=messages,
            model='gpt-4o-mini',
            response_format=SourceExtractedDateSchema,
            temperature=0,
            top_p=1
        )
    except Exception as e:
        raise Exception(f"Error while extracting source date: {e}")

    return date_extraction.choices[0].message.content



def _normalize_source_time(source: str, publication_date: str):
    '''
    Function that normalizes deictic temporal expressions in the source text using the extracted publication date.

    Parameters:
    - source: The source text in which to normalize deictic temporal expressions.
    - publication_date: The publication date of the source in 'yyyy/mm/dd' format.
    Returns:
    - The source text with normalized deictic temporal expressions.
    '''

    source_date = datetime.strptime(publication_date, "%Y/%m/%d")

    deictics = {
        'oggi': source_date.strftime("%d/%m/%Y"),
        'domani': (source_date + timedelta(days=1)).strftime("%d/%m/%Y"),
        'ieri': (source_date - timedelta(days=1)).strftime("%d/%m/%Y"),
        'stamattina': source_date.strftime("%d/%m/%Y"),
        'stanotte': source_date.strftime("%d/%m/%Y"),
    }

    #Si evita di normalizzare deittici che siano dentro citazioni dirette.
    quotes_pattern = r'("[^"]+"|«[^»]+»|“[^”]+”)'

    quotes = re.findall(quotes_pattern, source)
    text_without_quotes = re.sub(quotes_pattern, '%%quote%%', source)

    #Step di normalizzazione
    for deictic, date in deictics.items():
        text_without_quotes = re.sub(rf"\b{deictic}\b", date, text_without_quotes, flags=re.IGNORECASE)

    #Riinserimento delle eventuali citazioni dirette
    for quote in quotes:
        text_without_quotes = text_without_quotes.replace("%%quote%%", quote, 1)

    return text_without_quotes