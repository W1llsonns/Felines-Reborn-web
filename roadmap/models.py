from django.db import models

# Create your models here.
class Map(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    est_release = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name