# catalog/views.py
from django.shortcuts import render

def home_view(request):
    # Apenas renderiza o template, os dados virão via API
    return render(request, 'home.html') # [cite: 82, 83]