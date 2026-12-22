import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from books.models import Book

BOOKS = [
    ("O'tkan kunlar", "Abdulla Qodiriy", 400, "Roman", "1925-01-01"),
    ("Mehrobdan chayon", "Abdulla Qodiriy", 280, "Roman", "1929-01-01"),
    ("Kecha va kunduz", "Cho'lpon", 300, "Roman", "1936-01-01"),
    ("Sarob", "Abdulla Qahhor", 350, "Roman", "1937-01-01"),
    ("Shum bola", "G'afur G'ulom", 200, "Qissa", "1936-01-01"),
    ("Ikki eshik orasi", "O'tkir Hoshimov", 600, "Roman", "1986-01-01"),
    ("Dunyoning ishlari", "O'tkir Hoshimov", 250, "Qissa", "1982-01-01"),
    ("Sariq devni minib", "Xudoyberdi To'xtaboyev", 270, "Sarguzasht", "1968-01-01"),
    ("Yulduzli tunlar", "Pirimqul Qodirov", 540, "Tarixiy", "1978-01-01"),
    ("Ulug'bek xazinasi", "Odil Yoqubov", 420, "Tarixiy", "1974-01-01"),
]

# isbn va sanalar namunaviy
for i, (title, author, pages, genre, date) in enumerate(BOOKS, 1):
    Book.objects.get_or_create(
        isbn=f"97800000000{i:02d}",
        defaults={"title": title, "author": author, "pages": pages,
                  "genre": genre, "published_date": date},
    )

print("Kitoblar soni:", Book.objects.count())