from django.db import models
from django.contrib.auth.models import User

# Predefined choices for skin types (used in dropdowns/forms)
SKIN_TYPES = [
    ('oily', 'Oily'),
    ('dry', 'Dry'),
    ('combination', 'Combination'),
    ('sensitive', 'Sensitive'),
    ('normal', 'Normal'),
]

class Ingredient(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Remedy(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    suitable_skin_types = models.CharField(max_length=200)  # e.g. "oily,dry,normal"
    ingredients = models.ManyToManyField(Ingredient, related_name='remedies')

    def __str__(self):
        return self.name

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    skin_type = models.CharField(max_length=20, choices=SKIN_TYPES)
    allergies = models.ManyToManyField(Ingredient, blank=True, related_name='allergic_users')

    def __str__(self):
        return f"{self.user.username}'s Profile"

class CheckIn(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    streak = models.IntegerField(default=0)

    class Meta:
        unique_together = ('user', 'date')  # One check-in per user per day

    def __str__(self):
        return f"{self.user.username} - {self.date}"