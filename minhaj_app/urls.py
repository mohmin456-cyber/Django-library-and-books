from django.urls import path
from minhaj_app.views import *

urlpatterns = [
    path('book/', BookInfo, name='book'),
    path('library/', LibraryInfo, name='library'),
]
