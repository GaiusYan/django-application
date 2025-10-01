from django.db import models


class User(models.Model):
    name = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(max_length=255, unique=True, null=False, default="user@gmail.com")
    password = models.CharField(max_length=100,null=False, default="123456789")
    age = models.IntegerField(default=0)
    numbers = models.IntegerField(default=0)

