from django.contrib import admin
from .models import Ingredient, Remedy, Profile, CheckIn

admin.site.register(Ingredient)
admin.site.register(Remedy)
admin.site.register(Profile)
admin.site.register(CheckIn)