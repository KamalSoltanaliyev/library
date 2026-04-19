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