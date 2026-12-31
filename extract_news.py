from newsapi import NewsApiClient
from dotenv import load_dotenv, dotenv_values
load_dotenv()
values = dotenv_values(".env")
api = NewsApiClient(api_key = values["KEY"])

sources = api.get_sources()

data = api.get_top_headlines(
    category='technology'
)
for i in data['articles']:
    print(f"Title: {i['title']} \nURL: {i['url']}")
    print()