from rest_framework import generics, permissions
from ..models import Etiqueta
from ..serializers import EtiquetaSerializer

#son las vistas para listar y crear etiquetas.

class EtiquetaListCreateView(generics.ListCreateAPIView):
    queryset = Etiqueta.objects.all().order_by('nombre')
    serializer_class = EtiquetaSerializer
    pagination_class = None          
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]