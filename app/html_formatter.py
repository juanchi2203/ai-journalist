import re

def format_article_in_html(article):
    title_html = f"<h1>{article['headline']}<h1>"
    pub_date_html = f"<p>{article['publication_date']}</p>"
    html_summary = f"<p><strong>{article['summary']}</strong></p>"
    normalized_body = re.sub('\n\n', '</p><p>', article['body'])
    body_html = f"<p>{normalized_body}</p>"

    article_html = "".join([title_html, pub_date_html, html_summary, body_html])

    return article_html
