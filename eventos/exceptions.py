from django.http import Http404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler

#para que un 404 de ruta no encontrada devuelva un mensaje en español,
# en lugar de la respuesta por defecto de DRF.

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None:
        return response
    if isinstance(exc, Http404):
        return Response({'detail': 'No encontrado.'},
                        status=status.HTTP_404_NOT_FOUND)
    return None