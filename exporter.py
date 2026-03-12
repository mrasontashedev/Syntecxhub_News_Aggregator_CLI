import pandas as pd


def export_csv(data):

    df = pd.DataFrame(data)

    df.to_csv("news_export.csv", index=False)

    print("EXPORTED TO news_csv.csv")


def export_excel(data):

    df = pd.DataFrame(data)

    df.to_excel("news_export.xlsx", index=False)

    print("EXPORTED TO news_export.xlsx")