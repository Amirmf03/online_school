from django.db import models

# Create your models here.

class course(models.Model):
    name = models.CharField(max_length=100)
    active = models.BooleanField(default=True)
    lessons = models.IntegerField(default=0)
    students = models.IntegerField(default=0)
    certificate = models.BooleanField(default=True)
    price = models.IntegerField(default=0)
    reviews = models.TextField(default='')
    programmes = models.TextField(default='')
    teachers = models.CharField(max_length=100)
    # image = models.ImageField(upload_to='images/')
    capacity = models.IntegerField(default=10)

    def __str__(self):
        return self.name