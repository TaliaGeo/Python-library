import csv
def read_books(file_name):
    all_books = []
    with open(file_name, mode='r') as file:
        csv_reader = csv.DictReader(file)
        for line in csv_reader:
            all_books.append(line)
    return all_books

def show_books(book_list):
    print("\n All Books:")
    for book in book_list:
        print(f"- {book['title']} by {book['author']}")


def find_books_by_author(book_list, author_name):
    print(f"\n Books by {author_name}:")
    found = False
    for book in book_list:
        if book['author'].lower() == author_name.lower():
            print(f"- {book['title']}")
            found = True
    if not found:
        print("No books found by that author.")


def start():
    books = read_books('books.csv')
    show_books(books)

    name = input("\n Enter author's name to search: ")
    find_books_by_author(books, name)

start()
