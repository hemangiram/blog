from django.db import models



class jeem(models.Model):
    jeem_name=models.CharField(max_length=100)
    jeem_email=models.EmailField(max_length=100)
    jeem_subject=models.CharField(max_length=100)
    jeem_message=models.TextField()

# Create your models here.
