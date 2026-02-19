from django.db import models
from django.db import models

class Book(models.Model):
    bookname = models.CharField(max_length=255)
    bookauthor = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image_url = models.URLField(max_length=500)

    def __str__(self):
        return self.bookname

