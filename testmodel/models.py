from django.db import models

class NetworkData(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    incoming_traffic = models.BigIntegerField()
    outgoing_traffic = models.BigIntegerField()


class NetworkConnection(models.Model):
    protocol = models.CharField(max_length=50)
    local_address = models.CharField(max_length=100)
    remote_address = models.CharField(max_length=100)
    status = models.CharField(max_length=50)