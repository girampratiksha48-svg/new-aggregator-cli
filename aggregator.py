import requests
import json
import csv
import argparse
from datetime import datetime

API_KEY = "360fcd31da6245d1b87dffc61362447c"
BASE_URL = "https://newsapi.org/v2/everything"

def fetch_news(keyword,from_date=None):
    params = {
        "q": keyword,
        "apiKey": API_KEY,
        "sortBy": "publishedAt",
        "language": "en"
    }

    if from_date:
        params["from"] = from_date

    response = requests.get(BASE_URL,params=params)

    if response.status_code == 200:
        return response.json()["articles"]
    else:
        print("Error fetching news")
        return[]
    
def remove_duplicates(articles):
    seen = set()
    unique_articles = []

    for article in articles:
        title = article["title"]
        if title not in seen:
            seen.add(title)
            unique_articles.append(article)

    return unique_articles

def save_json(articles):
    with open("news_data.json","w",encoding="utf-8") as f:
       json.dump(articles, f,indent=4)
    print("Saved to news_data.json")  

def save_csv(articles):
    with open("news_data.csv","w",newline="",encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Title","Source","Published At","URL"])

        for article in articles:
            writer.writerow([
                article["title"],
                article["source"]["name"],
                article["publishedAt"],
                article["url"]
            ])
    print("Saved to news_data.csv")

def display_news(articles):
    for i, article in enumerate(articles, 1):
        print(f"\n{i}. {article['title']}")
        print(f"Source: {article['source']['name']}")
        print(f"Published: {article['publishedAt']}")
        print(f"URL: {article['url']}")
        print("-" * 50)

def main():
    parser = argparse.ArgumentParser(description="News Aggregator CLI")
    parser.add_argument("--keyword",required=True,help="Search keyword")
    parser.add_argument("--date",help="From date(YYYY-MM-DD)")
    parser.add_argument("--export",choices=["json","csv"],help="Export format")

    args = parser.parse_args()

    articles = fetch_news(args.keyword,args.date)

    if not articles:
        print("No news found.")
        return
    
    articles = remove_duplicates(articles)
    display_news(articles)

    if args.export == "json":
        save_json(articles)
    elif args.export == "csv":
        save_csv(articles)

if __name__ == "__main__":
    main()



