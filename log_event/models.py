from django.db import models

# Create your models here.
class CMDLog(models.Model):
    date_time = models.DateTimeField()
    host = models.CharField(max_length=15)
    user = models.CharField(max_length=100)
    ip = models.CharField(max_length=30)
    path = models.CharField(max_length=255)
    pid = models.CharField(max_length=15)
    command = models.TextField()

    # def __str__(self):
    #     return f"{self.date_time} - {self.user}"