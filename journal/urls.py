from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EntradaDiarioViewSet, EntradasPublicasView

router = DefaultRouter()
router.register(r'entradas', EntradaDiarioViewSet, basename='entrada')

urlpatterns = [
    path('', include(router.urls)),
    path('entradas/publicas/', EntradasPublicasView.as_view(), name='entradas-publicas'),
]
