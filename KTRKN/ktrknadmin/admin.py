from django.contrib import admin
from .models import Facility
from .models import Terminal

# Register your models here.
admin.site.register(Facility)
admin.site.register(Terminal)
