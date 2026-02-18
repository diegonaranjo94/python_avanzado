"""
Docstring for main
"""

from news_analyzer.config import API_KEY
from news_analyzer.api_client import fetch_news
from news_analyzer.exceptions import APIKeyError
from news_analyzer.utils import get_unique_sources, get_articles_by_source, get_reading_time


response_data = None

try:
    query_input = input("Que titulares de noticias quieres ver?: ")
    response_data = fetch_news("newsapi", api_key=API_KEY, query=query_input)
except APIKeyError as e:
    print(e)

if response_data:
    for article in response_data["articles"]:
        print(article["title"])
