from django.contrib import admin
from .models import EntradaDiario


@admin.register(EntradaDiario)
class EntradaDiarioAdmin(admin.ModelAdmin):
    list_display = ['id', 'autor', 'titulo', 'humor', 'publico', 'criado_em']
    list_filter = ['humor', 'publico', 'criado_em']
    search_fields = ['titulo', 'conteudo', 'autor__username']
    readonly_fields = ['criado_em', 'atualizado_em']
    ordering = ['-criado_em']
