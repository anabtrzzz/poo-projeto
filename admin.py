# blog/admin.py
from django.contrib import admin
from .models import Pagina, Secao

admin.site.register(Pagina)
admin.site.register(Secao)
