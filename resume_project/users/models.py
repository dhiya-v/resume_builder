from django.db import models

# Create your models here.
class Resume(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    education=models.TextField()
    experience=models.TextField(blank=True,null=True)
    skills=models.TextField()

    def __str__(self):
        return self.name