from django.contrib import admin
from .models import Autor, Editora, Livro

# Registra o modelo Autor
admin.site.register(Autor)

# Registra o modelo Editora
admin.site.register(Editora)

# Registra o Livro com configurações especiais de visualização
@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'editora', 'genero', 'isbn')