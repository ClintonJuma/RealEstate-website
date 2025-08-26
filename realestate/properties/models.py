from django.db import models # type: ignore

class Property(models.Model):
    title = models.CharField(max_length=100)  
    description = models.TextField()  
    price = models.DecimalField(max_digits=12, decimal_places=2) 
    location = models.CharField(max_length=100)  
    image = models.ImageField(upload_to='property_images/')

    def __str__(self):
        return self.title
