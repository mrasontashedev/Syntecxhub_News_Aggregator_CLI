import argparse

from news_fetcher import fetch_all
from storage import save_data, load_data
from exporter import export_csv, export_excel
from utils import filter_articles


def main():

    parser = argparse.ArgumentParser(description="News Aggregator CLI")

    parser.add_argument("--source", help="Filter by source")
    parser.add_argument("--keyword", help="Search keyword")
    parser.add_argument("--export", choices=["csv", "excel"], help="Export format")

    args = parser.parse_args()

    print("Fetching news...")

    news = fetch_all()

    save_data(news)

    stored_news = load_data()

    results = filter_articles(stored_news, args.source, args.keyword)

    print("\nHeadlines:\n")

    for article in results:
        print(f"{article['source']} | {article['headline']}")

    if args.export == "csv":
        export_csv(results)

    if args.export == "excel":
        export_excel(results)


if __name__ == "__main__":
    main()

    #Commands to run
        #filter News by source 
            #python main.py --source ("source")
        
        #Searching for key word
            #python main.py --keyword ("Keyword")
        
        #Exporting to csv
            #python main.py --export csv

        #Exporting to excel
            #python main.py --export excel