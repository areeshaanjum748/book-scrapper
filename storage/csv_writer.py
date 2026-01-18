import csv
from scrapper.models import Book

def save_to_csv(books: list[Book], filename: str) -> None:
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Price", "Availability", "Rating"])

        for book in books:
            writer.writerow([
                book.title,
                book.price,
                book.availability,
                book.rating
            ]
            )

    print(f"Data successfully saved in the {filename}")