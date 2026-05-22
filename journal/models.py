from django.db import models
from django.contrib.auth.models import User


class EntradaDiario(models.Model):
    
    HUMOR_CHOICES = [
        ('feliz',   '😊 Feliz'),
        ('neutro',  '😐 Neutro'),
        ('triste',  '😢 Triste'),
        ('animado', '🤩 Animado'),
        ('ansioso', '😰 Ansioso'),
    ]

    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='entradas',
        verbose_name='Autor',
    )
    titulo = models.CharField('Título', max_length=120)
    conteudo = models.TextField('Conteúdo')
    humor = models.CharField(
        'Humor',
        max_length=10,
        choices=HUMOR_CHOICES,
        default='neutro',
    )
    publico = models.BooleanField(
        'Público',
        default=False,
        help_text='Marque para tornar esta entrada visível para todos.',
    )
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)
    atualizado_em = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        verbose_name = 'Entrada do Diário'
        verbose_name_plural = 'Entradas do Diário'
        ordering = ['-criado_em']

    def __str__(self):
        return f'[{self.autor.username}] {self.titulo}'
