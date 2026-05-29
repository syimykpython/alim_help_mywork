from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("catalog/", views.catalog),
    path("saved/", views.saved),
    path("about/", views.about),
    path("contacts/", views.contacts),
]

from django.contrib import admin
from .models import Book

admin.site.register(Book)
