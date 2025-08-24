from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

from .views import (
    CategoriaViewSet, PostViewSet, TagViewSet, 
    RecursoViewSet, ComentarioViewSet
)

# Configurar el router
router = DefaultRouter()
router.register(r'categorias', CategoriaViewSet)
router.register(r'posts', PostViewSet)
router.register(r'tags', TagViewSet)
router.register(r'recursos', RecursoViewSet)
router.register(r'comentarios', ComentarioViewSet)

app_name = 'api'

urlpatterns = [
    # URLs del router
    path('', include(router.urls)),
    
    # URLs de drf-spectacular para documentación automática
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='api:schema'), name='swagger-ui'),
    path('redoc/', SpectacularRedocView.as_view(url_name='api:schema'), name='redoc'),
    
    # URLs de autenticación de DRF
    path('auth/', include('rest_framework.urls')),
]
