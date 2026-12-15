from django.db import models

# Create your models here.
from django.db import models

class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    ordem = models.IntegerField(default=0)

    def __str__(self):
        return self.nome