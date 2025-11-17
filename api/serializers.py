# api/serializers.py
from rest_framework import serializers
from catalog.models import Autor, Editora, Livro

class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = ['nome'] # [cite: 54]

class EditoraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Editora
        fields = ['nome']

class LivroSerializer(serializers.ModelSerializer):
    # Nested Serializers: Para mostrar o nome, não o ID
    autor = AutorSerializer(read_only=True)   # [cite: 56, 58]
    editora = EditoraSerializer(read_only=True) # [cite: 56, 59]

    class Meta:
        model = Livro
        fields = '__all__' # [cite: 55]