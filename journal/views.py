from rest_framework import viewsets, generics
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import EntradaDiario
from .serializers import EntradaDiarioSerializer, EntradaDiarioPublicoSerializer
from .permissions import EhDono


class EntradaDiarioViewSet(viewsets.ModelViewSet):
   
    serializer_class = EntradaDiarioSerializer
    permission_classes = [IsAuthenticated, EhDono]

    def get_queryset(self):
        return EntradaDiario.objects.filter(autor=self.request.user)

    def perform_create(self, serializer):
        serializer.save(autor=self.request.user)


class EntradasPublicasView(generics.ListAPIView):
    
    serializer_class = EntradaDiarioPublicoSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return EntradaDiario.objects.filter(publico=True)
