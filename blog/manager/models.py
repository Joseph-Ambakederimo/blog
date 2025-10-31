from django.db import models



class Manager(models.Model):
    name = models.CharField(max_length=30)
    utxt =models.TextField()
    email = models.TextField(max_length=50)



    def __str__(self):
        return self.name