# 📚 BiblioTech - Sistema de Catálogo de Livros

Sistema Full Stack desenvolvido com **Django REST Framework** no back-end e **DataTables.js + Bootstrap 5** no front-end. O projeto simula o gerenciamento de acervo de uma biblioteca, expondo uma API RESTful que é consumida via AJAX por uma interface moderna.

## 🚀 Tecnologias Utilizadas

- **Back-end:** Python, Django, Django REST Framework (API ViewSets & Serializers).
- **Front-end:** HTML5, Bootstrap 5, jQuery, DataTables.js (AJAX Consumption).
- **Banco de Dados:** SQLite (Desenvolvimento).

## ⚙️ Funcionalidades

- **Painel Administrativo:** Cadastro completo de Autores, Editoras e Livros com relacionamentos (ForeignKey).
- **API RESTful:** Endpoint `/api/livros/` retornando JSON com dados aninhados (Nested Serializers).
- **Front-end Dinâmico:**
    - Tabela interativa com busca em tempo real.
    - Paginação automática.
    - Ordenação por colunas.
    - Consumo assíncrono de dados.

## 🔧 Como Rodar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/SEU_USUARIO/bibliotech.git](https://github.com/SEU_USUARIO/bibliotech.git)
   cd bibliotech