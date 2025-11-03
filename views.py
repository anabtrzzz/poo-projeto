# blog/views.py
from django.shortcuts import render
from .models import Pagina

def home(request):
    pagina = Pagina.objects.first()  # pega a primeira página
    return render(request, 'blog/home.html', {'pagina': pagina})
