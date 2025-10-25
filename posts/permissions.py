from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):


    def has_object_permission(self, request, view, obj):
        # чтение всегда разрешено (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True

        # остальные методы только владельцу
        return obj.author == request.user
