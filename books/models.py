from django.db import models
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    def clean(self):
        if len(self.name)<2:
            raise ValidationError("Category name must be at least 2 characters long")
    class Meta:
        ordering = ['name'] 
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'      

class Book(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    categories = models.ManyToManyField(Category)
    title = models.CharField(max_length=100)
    rate=models.FloatField(default=0.0)
    views = models.IntegerField(default=0)
    description = models.TextField(null=True,blank=True )
    
    def __str__(self):
     return self.title
    def clean(self):
        if len(self.title)<10:
            raise ValidationError("Book title must be at least 10 characters long")
    class Meta:
        ordering = ['rate'] 
        verbose_name = 'Book'
        verbose_name_plural = 'Books'   
       
     

class ISBN(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE)
    isbn_number = models.CharField(max_length=13, unique=True)
    author_title = models.CharField(max_length=100)
    book_title = models.CharField(max_length=100)    

    def __str__(self):
        return self.isbn_number
    class Meta:
        ordering = ['isbn_number'] 
        verbose_name = 'ISBN'
        verbose_name_plural = 'ISBNs'       
