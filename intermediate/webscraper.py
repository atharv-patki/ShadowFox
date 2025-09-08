import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    url = "http://quotes.toscrape.com"
    response = requests.get(url)

    if response.status_code != 200:
        print("Failed to retrieve the page")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.find_all("div", class_="quote")

    print("Extracted Quotes:\n")
    for idx, quote in enumerate(quotes, 1):
        text = quote.find("span", class_="text").get_text()
        author = quote.find("small", class_="author").get_text()
        tags = [tag.get_text() for tag in quote.find_all("a", class_="tag")]

        print(f"{idx}. {text}")
        print(f"   Author: {author}")
        print(f"   Tags: {', '.join(tags)}\n")

if __name__ == "__main__":
    scrape_quotes()
