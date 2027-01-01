from newsapi import NewsApiClient
from dotenv import load_dotenv, dotenv_values
def Main(news_category='technology',news_keyword='',news_country='in',news_sources=''):
    load_dotenv()
    values = dotenv_values(".env")
    api = NewsApiClient(api_key = values["KEY"])
    if news_keyword == '' and news_sources == '':
        data = api.get_top_headlines(
            category = news_category,
            country = news_country
        )
    elif news_keyword == '':
        data = api.get_top_headlines(
                    q = news_keyword,
                    category = news_category,
                    country = news_country
        )
    elif news_sources == '':
        data = api.get_top_headlines(
                    category = news_category,
                    country = news_country,
                    sources = news_sources
        )
    else:
        data = api.get_top_headlines(
                    category = news_category,
                    country = news_country,
                    sources = news_sources,
                    q = news_keyword
        )
    cleaned_data = []
    for i in data['articles']:
        dicti = {'name' : i['name'],
                'title' : i['title'],
                'url' : i['url'],
                'urlToImage' : i['urlToImage']}
        cleaned_data.append(dicti)
    return cleaned_data