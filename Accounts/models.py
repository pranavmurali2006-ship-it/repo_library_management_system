from django.db import models

# Create your models here.
class usertable(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    role=models.CharField(max_length=100)

    def __str__(self):
        return self.username

class studentTable(models.Model):
    name=models.CharField(null=True, max_length=100 , blank=True)
    age=models.IntegerField(null=True, blank=True)
    email=models.EmailField(null=True, blank=True)
    course=models.CharField(null=True, max_length=100, blank=True)

    def __str__(self):
        return self.name or self.email or 'Student'

class LibrarianTable(models.Model):
    name = models.CharField(null=True, max_length=100 , blank=True)
    qualification = models.CharField(null=True, max_length=100, blank=True)
    phone = models.CharField(null=True, max_length=15, blank=True)

    def __str__(self):
        return self.name or 'Librarian'

class book(models.Model):
    title = models.CharField(max_length=150)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    publish_date = models.DateField()

    def __str__(self):
        return self.title
