import requests
from bs4 import BeautifulSoup
import json
import time


BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


def clean_text(text):
    """
    Remove extra spaces and new lines
    """
    return " ".join(text.strip().split())


def scrape_page(page_number):

    url = BASE_URL.format(page_number)

    headers = {
        "User-Agent": "PracticeScraper/1.0 (Educational Project)"
    }

    print(f"Collecting: {url}")

    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    response.raise_for_status()

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    books = []

    for item in soup.select("article.product_pod"):

        title = item.h3.a["title"]

        price = item.select_one(
            ".price_color"
        ).text

        availability = item.select_one(
            ".availability"
        ).text


        book = {
            "title": clean_text(title),
            "price": clean_text(price),
            "availability": clean_text(availability)
        }

        books.append(book)

    return books



def save_records(records):

    with open(
        "books.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            records,
            file,
            indent=4,
            ensure_ascii=False
        )



def main():

    all_books = []

    # Collect first 5 pages
    for page in range(1, 6):

        books = scrape_page(page)

        all_books.extend(books)

        # polite crawling delay
        time.sleep(2)


    save_records(all_books)

    print(
        f"\nSaved {len(all_books)} records"
    )



if __name__ == "__main__":
    main()
