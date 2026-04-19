app_name = 'library'
version = '0.1.0'
is_active = True
book_count = 0

print(f"app name is {app_name}, version is {version}")


def create_book(title, year, author, genre = 'Unknown'):
    book = {
        'title': title,
        'year': year,
        'author': author,
        'genre': genre,
        'is_read': False
    }
    return book

def is_classic(book):
    if book['year'] < 1950:
        return True
    else:
        return False
    
book1 = create_book('To Kill a Mockingbird', 1960, 'Harper Lee', 'Fiction')

print(is_classic(book1))

library = []

def add_book(book):
    library.append(book)

def remove_book(title):
    for book in library:
        if book['title'] == title:
            library.remove(book)
            return
    print(f"Book with title '{title}' not found in library.")

def all_genres():
    genre = set()
    for book in library:
        genre.add(book['genre'])
    return genre