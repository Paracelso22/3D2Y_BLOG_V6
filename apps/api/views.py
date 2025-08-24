from django.shortcuts import render
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, Count, Sum
from django.utils import timezone
from datetime import timedelta

from apps.blog_posts.models import Categoria, Post, Tag, Recurso, Comentario
from .serializers import (
    CategoriaSerializer, PostSerializer, PostListSerializer, PostDetailSerializer,
    TagSerializer, RecursoSerializer, ComentarioSerializer
)


class CategoriaViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Categoria"""
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre', 'descripcion']
    ordering_fields = ['nombre']
    ordering = ['nombre']
    
    @action(detail=True, methods=['get'])
    def posts(self, request, pk=None):
        """Obtiene todos los posts de una categoría específica"""
        categoria = self.get_object()
        posts = Post.objects.filter(categoria=categoria, estado='publicado')
        serializer = PostListSerializer(posts, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def estadisticas(self, request):
        """Obtiene estadísticas de las categorías"""
        categorias = Categoria.objects.annotate(
            total_posts=Count('post'),
            posts_publicados=Count('post', filter=Q(post__estado='publicado'))
        )
        data = []
        for categoria in categorias:
            data.append({
                'id': categoria.id,
                'nombre': categoria.nombre,
                'total_posts': categoria.total_posts,
                'posts_publicados': categoria.posts_publicados
            })
        return Response(data)


class PostViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Post"""
    queryset = Post.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['categoria', 'estado', 'fecha_publicacion']
    search_fields = ['titulo', 'contenido', 'resumen']
    ordering_fields = ['fecha_publicacion', 'titulo', 'likes', 'vistas']
    ordering = ['-fecha_publicacion']
    
    def get_serializer_class(self):
        """Retorna el serializer apropiado según la acción"""
        if self.action == 'list':
            return PostListSerializer
        elif self.action == 'retrieve':
            return PostDetailSerializer
        return PostSerializer
    
    def get_queryset(self):
        """Filtra los posts según el estado y otros criterios"""
        queryset = Post.objects.select_related('categoria').prefetch_related('posttag_set__tag', 'recursos', 'comentarios')
        
        # Si no es admin, solo mostrar posts publicados
        if not self.request.user.is_staff:
            queryset = queryset.filter(estado='publicado')
        
        return queryset
    
    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        """Incrementa los likes de un post"""
        post = self.get_object()
        post.likes += 1
        post.save(update_fields=['likes'])
        return Response({'likes': post.likes})
    
    @action(detail=True, methods=['post'], permission_classes=[])
    def comentar(self, request, pk=None):
        """Crea un nuevo comentario en el post"""
        post = self.get_object()
        serializer = ComentarioSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save(post=post)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def populares(self, request):
        """Obtiene los posts más populares"""
        posts = self.get_queryset().order_by('-likes', '-vistas')[:10]
        serializer = PostListSerializer(posts, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def recientes(self, request):
        """Obtiene los posts más recientes"""
        posts = self.get_queryset().order_by('-fecha_publicacion')[:10]
        serializer = PostListSerializer(posts, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def estadisticas(self, request):
        """Obtiene estadísticas generales del blog"""
        total_posts = Post.objects.count()
        posts_publicados = Post.objects.filter(estado='publicado').count()
        total_likes = Post.objects.aggregate(total=Sum('likes'))['total'] or 0
        total_vistas = Post.objects.aggregate(total=Sum('vistas'))['total'] or 0
        
        # Posts de la última semana
        una_semana_atras = timezone.now() - timedelta(days=7)
        posts_semana = Post.objects.filter(fecha_publicacion__gte=una_semana_atras).count()
        
        return Response({
            'total_posts': total_posts,
            'posts_publicados': posts_publicados,
            'total_likes': total_likes,
            'total_vistas': total_vistas,
            'posts_semana': posts_semana
        })


class TagViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Tag"""
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre']
    ordering_fields = ['nombre']
    ordering = ['nombre']
    
    @action(detail=True, methods=['get'])
    def posts(self, request, pk=None):
        """Obtiene todos los posts que tienen un tag específico"""
        tag = self.get_object()
        posts = Post.objects.filter(
            posttag__tag=tag, 
            estado='publicado'
        ).distinct()
        serializer = PostListSerializer(posts, many=True)
        return Response(serializer.data)


class RecursoViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Recurso"""
    queryset = Recurso.objects.all()
    serializer_class = RecursoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['post', 'tipo']
    search_fields = ['titulo', 'descripcion']


class ComentarioViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Comentario"""
    queryset = Comentario.objects.all()
    serializer_class = ComentarioSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['post', 'aprobado']
    ordering_fields = ['fecha_creacion']
    ordering = ['-fecha_creacion']
    
    def get_queryset(self):
        """Filtra comentarios según permisos"""
        queryset = Comentario.objects.select_related('post')
        
        # Si no es admin, solo mostrar comentarios aprobados
        if not self.request.user.is_staff:
            queryset = queryset.filter(aprobado=True)
        
        return queryset
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def aprobar(self, request, pk=None):
        """Aprueba un comentario (solo para staff)"""
        if not request.user.is_staff:
            return Response(
                {'error': 'No tienes permisos para aprobar comentarios'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        comentario = self.get_object()
        comentario.aprobado = True
        comentario.save(update_fields=['aprobado'])
        return Response({'aprobado': True})
