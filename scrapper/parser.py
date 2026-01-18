from bs4 import BeautifulSoup
from scrapper.models import Book

def parse_books(html: str) -> list[Book]:
    soup = BeautifulSoup(html, "lxml")
    books = []

    for article in soup.select("article.product_pod"):
        title = article.h3.a["title"]
        price = article.select_one(".price_color").text.strip()
        availability = article.select_one(".availability").text.strip()
        rating = article.p["class"][1]

        books.append(
            Book(
                title=title,
                price=price,
                availability=availability,
                rating=rating            
            )
        )

    print("Data successfully parsed!")

    return books

