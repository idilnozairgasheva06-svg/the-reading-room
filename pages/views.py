from datetime import datetime
from django.shortcuts import render


def home(request):
    context = {
        "shop_name": "The Reading Room",
        "is_open": True,
        "city": "Dushanbe",
    }
    now = datetime.now().strftime("%H:%M")
    print(now, "nowww")
    if now > "22:00":
        context["is_open"] = False
    return render(request, "home.html", context)


def catalog(request):
    context = {
        "books": [
            {"title": "Hunger Games", "author": "Suzanne Collins.", "genre": "Dystopia", "price": 65, "available": True},
            {"title": "Crime and Punishment", "author": "Fyodor Dostoevsky", "genre": "Classics", "price": 80, "available": True},
            {"title": "The Little Prince", "author": "Antoine de Saint-Exupéry", "genre": "Fable", "price": 45, "available": True},
            {"title": "Game Of Thrones", "author": "George MArtin", "genre": "Dark-Fantasy", "price": 95, "available": False},
            {"title": "The Master and Margarita", "author": "Mikhail Bulgakov", "genre": "Fantasy", "price": 75, "available": True},
            {"title": "Norwegian Wood", "author": "Haruki Murakami", "genre": "Fiction", "price": 70, "available": False},
            {"title": "Les Misérables", "author": "Victor Hugo", "genre": "Historical novel", "price": 105, "available": True},
            {"title": "Gone with the Wind", "author": "Margaret Mitchell", "genre": "Family Saga", "price": 150, "available": True},
        ]
    }
    return render(request, "catalog.html", context)


def about(request):
    return render(request, "about.html")

