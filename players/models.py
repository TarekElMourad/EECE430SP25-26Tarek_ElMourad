from django.db import models

# Create your models here.
class VolleyPlayer(models.Model):
    POSITION_CHOICES = [
        ('Setter', 'Setter'),
        ('Outside Hitter', 'Outside Hitter'),
        ('Middle Blocker', 'Middle Blocker'),
        ('Opposite', 'Opposite'),
        ('Libero', 'Libero'),
    ]
    
    player_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    date_joined = models.DateField()
    position = models.CharField(max_length=20, choices=POSITION_CHOICES)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    contact_person = models.CharField(max_length=100)

    def __str__(self):
        return self.name
