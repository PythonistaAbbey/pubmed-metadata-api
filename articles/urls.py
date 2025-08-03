from django.urls import path
from .views import fetch_articles

urlpatterns = [
    path('fetch/', fetch_articles, name='fetch_articles'),
]
