from django.contrib import admin
from django.urls import path
from portfolio_overview import views

urlpatterns = [
    path("", views.portfolio_overview, name="portfolio_overview"),
]