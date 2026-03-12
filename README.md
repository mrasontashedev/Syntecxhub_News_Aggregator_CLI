#  News Aggregator CLI

A Python-based **News Aggregator Command Line Application** that collects the latest headlines from multiple news sources and stores them in a structured format for filtering and export.

This project was developed during my **internship at Syntecxhub** as part of building practical skills in **web scraping, data handling, and automation using Python**.

---

#  Project Overview

The application scrapes headlines from news websites such as **BBC News** and **News24**, aggregates them into a single dataset, removes duplicate entries, and allows the user to filter and export the results.

The project demonstrates how real-world data pipelines work:

1. Collect data from external sources
2. Process and clean the data
3. Store the data in a structured format
4. Allow users to query and export the results

---

#  Features

• Scrapes headlines from **multiple news websites**
• Stores collected data in a **JSON file**
• Removes **duplicate headlines automatically**
• Command Line Interface (**CLI**) for filtering results
• Export results to **CSV or Excel**
• Modular Python structure for scalability

---

#  Technologies Used

* **Python**
* **Requests** – for sending HTTP requests
* **BeautifulSoup4** – for parsing HTML
* **Pandas** – for data processing and exporting
* **JSON** – for data storage
* **Argparse** – for building the CLI interface

---

#  Project Structure

```
news_aggregator/
│
├── main.py            # Runs the CLI program
├── news_fetcher.py    # Scrapes headlines from news websites
├── storage.py         # Handles JSON storage and deduplication
├── exporter.py        # Exports data to CSV or Excel
├── utils.py           # Helper functions (filters etc.)
├── headlines.json     # Stored headlines dataset
└── requirements.txt   # Project dependencies
```

---

#  Installation

Clone the repository:

```
git clone https://github.com/yourusername/news-aggregator.git
```

Navigate to the project folder:

```
cd news-aggregator
```

Install dependencies:

```
pip install -r requirements.txt
```

---

#  Usage

Run the program:

```
python main.py
```

Filter by news source:

```
python main.py --source BBC
```

Search by keyword:

```
python main.py --keyword economy
```

Export results to CSV:

```
python main.py --export csv
```

Export results to Excel:

```
python main.py --export excel
```

---

#  Example Output

```
BBC | Global markets react to inflation
BBC | Ukraine war updates
News24 | South Africa announces new electricity plan
News24 | Government addresses economic challenges
```

---

#  Learning Outcomes

Through this project I gained experience with:

* Web scraping real-world websites
* Structuring Python applications using **modular design**
* Handling and storing data using **JSON**
* Creating **command-line tools**
* Exporting datasets for further analysis

---

#  Internship

This project was completed as part of my **internship at Syntecxhub**, where I worked on practical Python projects focused on **automation, data collection, and software development**.

---

#  Future Improvements

Possible enhancements for this project include:

* Adding more news sources
* Implementing scheduled scraping
* Building a web dashboard to visualize headlines
* Performing sentiment analysis on news articles

---

#  License

This project is open-source and available for learning and educational purposes.
