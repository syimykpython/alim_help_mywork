from django.shortcuts import render
from .models import Book

def home(request):
    return render(request, "books/home.html")

def catalog(request):
    books = Book.objects.all()
    return render(request, "books/catalog.html", {"books": books})

def saved(request):
    books = Book.objects.all()[:4]
    return render(request, "books/saved.html", {"books": books})

def about(request):
    return render(request, "books/about.html")

def contacts(request):
    return render(request, "books/contacts.html")