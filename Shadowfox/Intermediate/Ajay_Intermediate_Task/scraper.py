import json
import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"


def get_rating(star_tag):
    """Convert star rating class to a number."""

    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5,
    }

    classes = star_tag.get("class", [])

    for cls in classes:
        if cls in rating_map:
            return rating_map[cls]

    return 0


def scrape_books():
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/138.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(URL, headers=headers, timeout=10)
        response.raise_for_status()

    except requests.exceptions.RequestException as e:
        print(f"\nError while connecting to website:\n{e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    books = []

    articles = soup.find_all("article", class_="product_pod")

    for article in articles:
        title = article.h3.a["title"]

        price = article.find("p", class_="price_color").text.strip()

        availability = (
            article.find("p", class_="instock availability")
            .text.strip()
        )

        rating = get_rating(
            article.find("p", class_="star-rating")
        )

        books.append(
            {
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Availability": availability,
            }
        )

    return books


def save_csv(data):
    df = pd.DataFrame(data)
    df.to_csv("output.csv", index=False)


def save_json(data):
    with open("output.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def main():
    print("Scraping website...\n")

    books = scrape_books()

    if not books:
        print("No data was scraped.")
        return

    save_csv(books)
    save_json(books)

    print(f"Successfully scraped {len(books)} books.")
    print("CSV saved as output.csv")
    print("JSON saved as output.json")


if __name__ == "__main__":
    main()