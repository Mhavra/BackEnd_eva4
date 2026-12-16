from rest_framework.permissions import BasePermission, SAFE_METHODS

#este sirve para que solo el dueño del evento pueda modificar o borrarlo, otros solo leen

class EsOrganizadorOReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.organizador_id == request.user.id