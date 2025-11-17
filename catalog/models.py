# catalog/models.py
from django.db import models

#Autor 
class Autor(models.Model):
    nome = models.CharField(max_length=150) # [cite: 19]

    def __str__(self):
        return self.nome

#Editora 
class Editora(models.Model):
    nome = models.CharField(max_length=150) # [cite: 21]

    def __str__(self):
        return self.nome

#Livro 
class Livro(models.Model):
    titulo = models.CharField(max_length=200) # 
    #Relacionamentos 
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    editora = models.ForeignKey(Editora, on_delete=models.CASCADE)
    isbn = models.CharField(max_length=13, help_text="13 caracteres") # 
    genero = models.CharField(max_length=50) # 
    data_publicacao = models.DateField() # 
    def __str__(self):
        return self.titulo