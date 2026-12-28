from django.contrib import admin

# Register your models here.
from .models import Concert

from django.contrib import admin
from concert.models import Concert

if not admin.site.is_registered(Concert):
    admin.site.register(Concert)
