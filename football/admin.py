from django.contrib import admin

# Register your models here.
from .models import player
from .models import club_team

admin.site.register(player)
admin.site.register(club_team)

