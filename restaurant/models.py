from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    display_name = models.CharField(max_length=100, blank=True)
    reservation_date = models.DateField()
    reservation_slot = models.SmallIntegerField(default=10)

    def __str__(self): 
        return f"{self.user.username} ({self.display_name})"

class Menu(models.Model):
   name = models.CharField(max_length=200) 
   price = models.DecimalField(max_digits=6, decimal_places=2)
   menu_item_description = models.TextField(max_length=1000, default='') 

   def __str__(self):
      return self.name
  
   class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['name'])
        ]
