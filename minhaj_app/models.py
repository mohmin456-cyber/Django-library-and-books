from django.db import models

class BookModel(models.Model):
    title = models.CharField(max_length=250)
    author = models.CharField(max_length=250)
    category = models.CharField(max_length=250)
    published_date = models.DateField()

    def __str__(self):
        return self.name
    
class LibraryModel(models.Model):
    name = models.CharField(max_length=250)
    location = models.CharField(max_length=250)
    total_books = models.IntegerField()
    
    def __str__(self):
        return self.name
    
    