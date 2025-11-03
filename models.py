# blog/models.py
from django.db import models

class Pagina(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()

class Secao(models.Model):
    pagina = models.ForeignKey(Pagina, on_delete=models.CASCADE, related_name='secoes')
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
