from django.urls import path
from .views import CadastroView, PerfilView, LogoutView

urlpatterns = [
    path('',        CadastroView.as_view(), name='cadastro'),
    path('perfil/', PerfilView.as_view(),   name='perfil'),
    path('logout/', LogoutView.as_view(),   name='logout'),
]
