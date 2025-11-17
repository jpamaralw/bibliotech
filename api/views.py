# api/views.py
from rest_framework import viewsets, filters
from catalog.models import Livro
from .serializers import LivroSerializer

class LivroViewSet(viewsets.ReadOnlyModelViewSet): # [cite: 65]
    queryset = Livro.objects.all() # [cite: 69]
    serializer_class = LivroSerializer # [cite: 69]
    
    # Configuração de Filtros (Bônus para a busca funcionar melhor)
    filter_backends = [filters.SearchFilter] # [cite: 71]
    search_fields = ['titulo', 'autor__nome', 'editora__nome', 'genero', 'isbn'] # [cite: 71]