from django.db import models
from django.contrib import admin


# Create your models here.


class ContactModel(models.Model):
    name = models.CharField(max_length=50)
    mob = models.CharField(max_length=60)
    email = models.CharField(max_length=120)
    query = models.CharField(max_length=200)



class LoginModel(models.Model):
    aid = models.CharField(max_length=120)
    passwd = models.CharField(max_length=80)


class ReviewModel(models.Model):
    name=models.CharField(max_length=70)
    profile=models.FileField(upload_to="static/profiles/")
    star=models.CharField(max_length=40)
    comments=models.CharField(max_length=500)

class VisaModel(models.Model):
    select=models.CharField(max_length=70)
    peoplenumber=models.CharField(max_length=40)
    arrivals=models.CharField(max_length=50)
    adhar = models.CharField(max_length=50)
    details = models.CharField(max_length=500)
    type = models.CharField(max_length=50)

class VisaModel(models.Model):
    select=models.CharField(max_length=70)
    peoplenumber=models.CharField(max_length=40)
    arrivals=models.CharField(max_length=50)
    adhar = models.CharField(max_length=50)
    details = models.CharField(max_length=500)
    type = models.CharField(max_length=50)
    
class HotelModel(models.Model):
    book = models.IntegerField()
