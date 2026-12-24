from django.db import models

# Create your models here.
class Registration(models.Model):
    name= models.CharField(max_length=100)
    email=models.EmailField()
    roll=models.IntegerField()
    phone=models.CharField(max_length=15)
    branch=models.CharField(max_length=20)
    year=models.IntegerField()
    password=models.CharField(max_length=100)
    confirm=models.CharField(max_length=100)
    def __str__(self):
        return self.name