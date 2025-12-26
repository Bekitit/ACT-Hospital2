from django.db import models

from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    working_hours = models.CharField(max_length=100)
    consultation_fee = models.CharField(max_length=100)
    image_url = models.CharField(max_length=1000, null= True)

    def __str__(self):
        return self.name
# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null= True)

    def __str__(self):
        return self.name

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null= True)

    def __str__(self):
        return self.name    