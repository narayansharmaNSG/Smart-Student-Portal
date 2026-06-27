from django.db import models
class Student(models.Model):
    name=models.CharField(max_length=100)
    roll_number=models.IntegerField()
    email=models.EmailField()
    course=models.CharField(max_length=100)
    phone=models.CharField(max_length=15)
    def __str__(self):
        return self.name

# Create your models here.
