from django.db import models

# Create your models here.
class book(models.Model):
    title = models.CharField(max_length=150)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    publish_date = models.DateField()
    isbn = models.CharField(max_length=20, unique=True)
    available_copies = models.IntegerField(default=0)
    def __str__(self):
        return self.title
    

