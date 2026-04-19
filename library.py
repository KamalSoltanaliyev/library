import os
import sys
import math
import datetime
from datetime import timedelta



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

classic_books = [book["title"] for book in library if book['year'] < 1950]
author = [book["author"] for book in library]

def book_iterator(genre_filter=None):
    for book in library:
        if genre_filter is None or book['genre'] == genre_filter:
            yield book

import json
def save_library(filename = "library.json"):
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(library, file, indent=2)

try:
    with open("library.json", 'r', encoding='utf-8') as file:
        library = json.load(file)
except FileNotFoundError:
    print("No existing library found. Starting with an empty library.")


now = datetime.datetime.now()
print(f"Current date and time: {now}")

week_later = now + timedelta(days=7)
print(f"Date and time one week later: {week_later}")

class Book:
    def __init__(self, title, year, author, genre='Unknown'):
        self.title = title
        self.year = year
        self.author = author
        self.genre = genre
        self.is_read = False

    def mark_as_read(self):
        self.is_read = True

    def is_classic(self):
        if self.year < 1950:
            return True
        return False

book2 = Book('Crime and Punishment', 1949, 'Fyodor Dostoevsky', 'Dystopian')

class Ebook(Book):
    def __init__(self, title, year, author, genre='Unknown', file_format='PDF'):
        super().__init__(title, year, author, genre)
        self.file_format = file_format

class AudioBook(Book):
    def __init__(self, narrator, title, year, author, genre='Unknown', duration=0):
        super().__init__(title, year, author, genre)
        self.narrator = narrator
        self.duration = duration