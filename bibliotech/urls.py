# bibliotech/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api import views as api_views
from catalog import views as catalog_views # Importe a view do front-end

router = DefaultRouter()
router.register(r'livros', api_views.LivroViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', catalog_views.home_view, name='home'), # Rota raiz aponta para a home [cite: 86]
]