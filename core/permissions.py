
from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAuthorOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        if not getattr(obj, 'author', None):
            return request.user and request.user.is_staff
        return obj.author == request.user or request.user.is_staff


class AllowAnonymousCreate(BasePermission):
    """
    Allow anyone (including anonymous users) to create objects.
    For other operations, defer to other permission classes.
    """
    def has_permission(self, request, view):
        # Allow read and create operations for everyone
        if request.method in SAFE_METHODS or request.method == 'POST':
            return True
        # For other methods, require authentication
        return request.user and request.user.is_authenticated
