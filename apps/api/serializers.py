from rest_framework import serializers
from apps.blog_posts.models import Categoria, Post, Tag, PostTag, Recurso, Comentario


class CategoriaSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Categoria"""
    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'descripcion', 'color']
        read_only_fields = ['id']


class TagSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Tag"""
    class Meta:
        model = Tag
        fields = ['id', 'nombre']
        read_only_fields = ['id']


class PostTagSerializer(serializers.ModelSerializer):
    """Serializer para el modelo PostTag"""
    tag = TagSerializer(read_only=True)
    
    class Meta:
        model = PostTag
        fields = ['id', 'post', 'tag']


class RecursoSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Recurso"""
    class Meta:
        model = Recurso
        fields = ['id', 'post', 'tipo', 'titulo', 'url', 'descripcion']
        read_only_fields = ['id']


class ComentarioSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Comentario"""
    class Meta:
        model = Comentario
        fields = ['id', 'post', 'nombre', 'email', 'contenido', 'fecha_creacion', 'aprobado']
        read_only_fields = ['id', 'fecha_creacion', 'aprobado', 'post']


class PostSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Post"""
    categoria = CategoriaSerializer(read_only=True)
    categoria_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    tags = serializers.SerializerMethodField()
    recursos = RecursoSerializer(many=True, read_only=True)
    comentarios = ComentarioSerializer(many=True, read_only=True)
    comentarios_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = [
            'id', 'titulo', 'contenido', 'resumen', 'categoria', 'categoria_id',
            'imagen_principal', 'fecha_publicacion', 'fecha_actualizacion',
            'estado', 'likes', 'vistas', 'slug', 'tags', 'recursos', 
            'comentarios', 'comentarios_count'
        ]
        read_only_fields = ['id', 'fecha_actualizacion', 'slug', 'comentarios_count']
    
    def get_comentarios_count(self, obj):
        """Obtiene el número de comentarios aprobados"""
        return obj.comentarios.filter(aprobado=True).count()
    
    def get_tags(self, obj):
        """Obtiene los tags del post a través de la relación intermedia"""
        tags = []
        for post_tag in obj.posttag_set.all():
            tags.append(TagSerializer(post_tag.tag).data)
        return tags
    
    def create(self, validated_data):
        categoria_id = validated_data.pop('categoria_id', None)
        if categoria_id:
            validated_data['categoria_id'] = categoria_id
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        categoria_id = validated_data.pop('categoria_id', None)
        if categoria_id is not None:
            validated_data['categoria_id'] = categoria_id
        return super().update(instance, validated_data)


class PostListSerializer(serializers.ModelSerializer):
    """Serializer simplificado para listar posts"""
    categoria = CategoriaSerializer(read_only=True)
    comentarios_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = [
            'id', 'titulo', 'resumen', 'categoria', 'imagen_principal',
            'fecha_publicacion', 'estado', 'likes', 'vistas', 'slug', 'comentarios_count'
        ]
        read_only_fields = ['id', 'comentarios_count']
    
    def get_comentarios_count(self, obj):
        """Obtiene el número de comentarios aprobados"""
        return obj.comentarios.filter(aprobado=True).count()


class PostDetailSerializer(PostSerializer):
    """Serializer detallado para posts individuales"""
    
    def to_representation(self, instance):
        """Incrementa las vistas al ver el post"""
        instance.vistas += 1
        instance.save(update_fields=['vistas'])
        return super().to_representation(instance)
