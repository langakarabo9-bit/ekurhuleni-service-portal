from django.db import models
from django.contrib.auth.models import User

class Issue(models.Model):
    user = models.ForeignKey(User, on_delete= models.CASCADE)
    issue_type = models.CharField(max_length = 100)
    description = models.TextField()
    location = models.CharField(max_length = 200)
    status = models.CharField(max_length = 50, default = "Reported")
# Create your models here.
