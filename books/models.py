from django.db import models
class Book(models.Model):
    title = models.CharField(max_length=100)
    rate=models.FloatField(default=0.0)
    views = models.IntegerField(default=0)
    description = models.TextField(null=True,blank=True )
    
    def __str__(self):
     return self.title
    class Meta:
        ordering = ['rate'] 
        verbose_name = 'Book'
        verbose_name_plural = 'Books'   
       
