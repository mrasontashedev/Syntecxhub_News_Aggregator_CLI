def filter_articles(articles, source=None, keyword=None):

    results = []

    for article in articles:

        if source and article["source"].lower() != source.lower():
            continue

        if keyword and keyword.lower() not in article["headline"].lower():
            continue

        results.append(article)

    return results