from rest_framework import serializers
from .models import EntradaDiario


class EntradaDiarioSerializer(serializers.ModelSerializer):

    autor = serializers.ReadOnlyField(source='autor.username')

    class Meta:
        model = EntradaDiario
        fields = [
            'id',
            'autor',
            'titulo',
            'conteudo',
            'humor',
            'publico',
            'criado_em',
            'atualizado_em',
        ]
        read_only_fields = ['id', 'criado_em', 'atualizado_em']


class EntradaDiarioPublicoSerializer(serializers.ModelSerializer):

    autor = serializers.ReadOnlyField(source='autor.username')

    class Meta:
        model = EntradaDiario
        fields = ['id', 'autor', 'titulo', 'humor', 'criado_em']
        read_only_fields = fields
