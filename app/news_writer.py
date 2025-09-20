import re
import json
from datetime import datetime, timedelta, date
from typing import Literal
from openai import AsyncOpenAI
from modules.article_generator_handler.logger import logger
from modules.article_generator_handler.prompts import art_gen_pescc_messages, art_gen_sport_messages,\
art_gen_montagna_messages

client = AsyncOpenAI()

async def generate_article(
        article_type: Literal["societa", "cronaca", "sport", "cultura", "economia", "montagna", "politica"],
        article_source: str
):

    logger.info('Extracting source publication date to normalize source text.')
    extracted_source_date = json.loads(await extract_source_date(article_source))

    extracted_source_date_str = extracted_source_date['publication_date']

    logger.info('Normalizing source text.')
    normalized_article_source = normalize_source_time(article_source, extracted_source_date_str)

    article_prompts = {
        "politica": art_gen_pescc_messages,
        "economia": art_gen_pescc_messages,
        "societa": art_gen_pescc_messages,
        "cultura": art_gen_pescc_messages,
        "cronaca": art_gen_pescc_messages,
        "sport": art_gen_sport_messages
    }

    prompt = article_prompts.get(article_type, art_gen_montagna_messages)

    prompt[-1]['content'] = prompt[-1]['content'].format(
        today=str(date.today()),
        section=article_type.title(),
        source=normalized_article_source
    )

    try:
        logger.info(f'Generating article. Section: {article_type.title()}')
        article_generation = await client.chat.completions.create(
            messages=prompt,
            model='gpt-4o-mini',
            response_format={'type': 'json_object'},
            temperature=0.3,
            top_p=0
        )
    except Exception as e:
        raise Exception(f"Error while generating article: {e}")

    return article_generation.choices[0].message.content



async def extract_source_date(source: str):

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
        date_extraction = await client.chat.completions.create(
            messages=messages,
            model='gpt-4o-mini',
            response_format={'type': 'json_object'},
            temperature=0,
            top_p=1
        )
    except Exception as e:
        raise Exception(f"Error while extracting source date: {e}")

    return date_extraction.choices[0].message.content



def normalize_source_time(source: str, publication_date: str):
    '''Funzione che sostituisce con date assolute i deittici temporali che ci siano nella fonte,
    in modo tale che non esistano dei rischi di cattiva interpretazione dell'LLM al momento di scrivere l'articolo.'''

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