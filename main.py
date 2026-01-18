from config import CATALOGUE_URL, TOTAL_PAGES
from scrapper.fetcher import fetch_page
from scrapper.parser import parse_books
from storage.csv_writer import save_to_csv
from storage.db_writer import save_to_db

def run():
    all_books = []

    for page in range(1, TOTAL_PAGES + 1):
        url = CATALOGUE_URL.format(page)
        html = fetch_page(url)
        books = parse_books(html)
        all_books.extend(books)

    save_to_csv(all_books, "books.csv")
    save_to_db(all_books, "books.db")

if __name__ == "__main__":
    run()

