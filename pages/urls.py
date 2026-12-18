from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("tours/", views.tours, name="tours"),
    path("guides/", views.guides, name="guides"),
    path("contacts/", views.contacts, name="contacts"),
]