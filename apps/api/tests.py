from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from apps.blog_posts.models import Categoria, Post, Tag, Comentario, Recurso


class APITestCase(APITestCase):
    """Clase base para pruebas de la API"""
    
    def setUp(self):
        """Configuración inicial para las pruebas"""
        # Crear usuario de prueba
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            is_staff=True
        )
        
        # Crear categoría de prueba
        self.categoria = Categoria.objects.create(
            nombre='Tutoriales',
            descripcion='Categoría para tutoriales',
            color='#003366'
        )
        
        # Crear post de prueba
        self.post = Post.objects.create(
            titulo='Post de Prueba',
            contenido='Contenido del post de prueba',
            resumen='Resumen del post',
            categoria=self.categoria,
            estado='publicado'
        )
        
        # Crear tag de prueba
        self.tag = Tag.objects.create(nombre='3D')
        
        # Configurar cliente API
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)


class CategoriaAPITestCase(APITestCase):
    """Pruebas para el endpoint de categorías"""
    
    def test_listar_categorias(self):
        """Prueba listar categorías"""
        url = reverse('api:categoria-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['nombre'], 'Tutoriales')
    
    def test_obtener_categoria(self):
        """Prueba obtener una categoría específica"""
        url = reverse('api:categoria-detail', args=[self.categoria.id])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['nombre'], 'Tutoriales')
    
    def test_crear_categoria(self):
        """Prueba crear una nueva categoría"""
        url = reverse('api:categoria-list')
        data = {
            'nombre': 'Nueva Categoría',
            'descripcion': 'Descripción de prueba',
            'color': '#FF5733'
        }
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Categoria.objects.count(), 2)
    
    def test_estadisticas_categorias(self):
        """Prueba obtener estadísticas de categorías"""
        url = reverse('api:categoria-estadisticas')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['total_posts'], 1)


class PostAPITestCase(APITestCase):
    """Pruebas para el endpoint de posts"""
    
    def test_listar_posts(self):
        """Prueba listar posts"""
        url = reverse('api:post-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['titulo'], 'Post de Prueba')
    
    def test_obtener_post(self):
        """Prueba obtener un post específico"""
        url = reverse('api:post-detail', args=[self.post.id])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['titulo'], 'Post de Prueba')
        self.assertEqual(response.data['comentarios_count'], 0)
    
    def test_crear_post(self):
        """Prueba crear un nuevo post"""
        url = reverse('api:post-list')
        data = {
            'titulo': 'Nuevo Post',
            'contenido': 'Contenido del nuevo post',
            'resumen': 'Resumen del nuevo post',
            'categoria_id': self.categoria.id,
            'estado': 'borrador'
        }
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Post.objects.count(), 2)
    
    def test_dar_like_post(self):
        """Prueba dar like a un post"""
        url = reverse('api:post-like', args=[self.post.id])
        response = self.client.post(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.post.refresh_from_db()
        self.assertEqual(self.post.likes, 1)
    
    def test_posts_populares(self):
        """Prueba obtener posts populares"""
        url = reverse('api:post-populares')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
    
    def test_estadisticas_posts(self):
        """Prueba obtener estadísticas de posts"""
        url = reverse('api:post-estadisticas')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['total_posts'], 1)
        self.assertEqual(response.data['posts_publicados'], 1)


class ComentarioAPITestCase(APITestCase):
    """Pruebas para el endpoint de comentarios"""
    
    def test_crear_comentario(self):
        """Prueba crear un comentario en un post"""
        url = reverse('api:post-comentar', args=[self.post.id])
        data = {
            'nombre': 'Juan Pérez',
            'email': 'juan@example.com',
            'contenido': 'Excelente post!'
        }
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Comentario.objects.count(), 1)
    
    def test_listar_comentarios(self):
        """Prueba listar comentarios"""
        # Crear un comentario primero
        Comentario.objects.create(
            post=self.post,
            nombre='María García',
            email='maria@example.com',
            contenido='Comentario de prueba',
            aprobado=True
        )
        
        url = reverse('api:comentario-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_aprobar_comentario(self):
        """Prueba aprobar un comentario"""
        comentario = Comentario.objects.create(
            post=self.post,
            nombre='Carlos López',
            email='carlos@example.com',
            contenido='Comentario pendiente',
            aprobado=False
        )
        
        url = reverse('api:comentario-aprobar', args=[comentario.id])
        response = self.client.post(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        comentario.refresh_from_db()
        self.assertTrue(comentario.aprobado)


class TagAPITestCase(APITestCase):
    """Pruebas para el endpoint de tags"""
    
    def test_listar_tags(self):
        """Prueba listar tags"""
        url = reverse('api:tag-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['nombre'], '3D')
    
    def test_crear_tag(self):
        """Prueba crear un nuevo tag"""
        url = reverse('api:tag-list')
        data = {'nombre': 'Tutorial'}
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Tag.objects.count(), 2)


class RecursoAPITestCase(APITestCase):
    """Pruebas para el endpoint de recursos"""
    
    def test_crear_recurso(self):
        """Prueba crear un nuevo recurso"""
        url = reverse('api:recurso-list')
        data = {
            'post': self.post.id,
            'tipo': 'link',
            'titulo': 'Enlace útil',
            'url': 'https://example.com',
            'descripcion': 'Descripción del recurso'
        }
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Recurso.objects.count(), 1)
    
    def test_listar_recursos(self):
        """Prueba listar recursos"""
        # Crear un recurso primero
        Recurso.objects.create(
            post=self.post,
            tipo='link',
            titulo='Enlace de prueba',
            url='https://test.com',
            descripcion='Recurso de prueba'
        )
        
        url = reverse('api:recurso-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)


class PermisosAPITestCase(APITestCase):
    """Pruebas de permisos de la API"""
    
    def setUp(self):
        """Configuración sin autenticación"""
        super().setUp()
        self.client = APIClient()  # Sin autenticación
    
    def test_acceso_publico_posts(self):
        """Prueba que los posts sean accesibles públicamente"""
        url = reverse('api:post-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_crear_post_sin_autenticacion(self):
        """Prueba que no se pueda crear un post sin autenticación"""
        url = reverse('api:post-list')
        data = {
            'titulo': 'Post sin auth',
            'contenido': 'Contenido',
            'categoria_id': self.categoria.id
        }
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_crear_comentario_sin_autenticacion(self):
        """Prueba que se pueda crear un comentario sin autenticación"""
        url = reverse('api:post-comentar', args=[self.post.id])
        data = {
            'nombre': 'Anónimo',
            'email': 'anon@example.com',
            'contenido': 'Comentario anónimo'
        }
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
