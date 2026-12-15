from rest_framework import generics, permissions, status
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.response import Response
from ..models import Evento
from ..pagination import EventoPagination
from ..permissions import EsOrganizadorOReadOnly
from ..serializers import EventoSerializer, EventoWriteSerializer

#estas vistas son para listar, crear, obtener, actualizar 
# y eliminar eventos.


class EventoListCreateView(generics.ListCreateAPIView):
    pagination_class = EventoPagination
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['titulo', 'descripcion', 'lugar']
    ordering_fields = ['titulo', 'id']
    ordering = ['titulo']

    def get_queryset(self):
        qs = (Evento.objects
              .select_related('categoria', 'organizador')
              .prefetch_related('etiquetas'))

        categoria = self.request.query_params.get('categoria')
        if categoria is not None:
            try:
                qs = qs.filter(categoria_id=int(categoria))
            except ValueError:
                pass

        if self.request.query_params.get('mios') == '1' and self.request.user.is_authenticated:
            qs = qs.filter(organizador=self.request.user)
        return qs

    def get_serializer_class(self):
        return EventoWriteSerializer if self.request.method == 'POST' else EventoSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        s = self.get_serializer(data=request.data)
        s.is_valid(raise_exception=True)
        s.save(organizador=request.user)
        return Response(EventoSerializer(s.instance).data,
                        status=status.HTTP_201_CREATED)


class EventoDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = (Evento.objects
                .select_related('categoria', 'organizador')
                .prefetch_related('etiquetas'))

    def get_serializer_class(self):
        if self.request.method in ('PUT', 'PATCH'):
            return EventoWriteSerializer
        return EventoSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated(), EsOrganizadorOReadOnly()]

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        inst = self.get_object()
        s = self.get_serializer(inst, data=request.data, partial=partial)
        s.is_valid(raise_exception=True)
        s.save()
        return Response(EventoSerializer(inst).data)

    def destroy(self, request, *args, **kwargs):
        inst = self.get_object()
        inst.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)