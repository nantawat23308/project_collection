from django.db import models

# Create your models here.
class Check(models.Model):
    serial = models.CharField((""), max_length=50)
    part_number = models.CharField((""), max_length=50)
    start_date = models.DateField(null=True)
    last_operation = models.CharField(blank=True, max_length=255)    
    status_last = models.CharField(blank=True, max_length=255)
    
    def __str__(self):
        return f"{self.serial}"
    