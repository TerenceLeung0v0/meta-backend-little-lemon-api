from rest_framework.permissions import BasePermission, SAFE_METHODS
from .constants import MANAGER_GROUP, DELIVERY_GROUP

class IsStaffUser(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)

class IsManager(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.is_staff or request.user.groups.filter(name=MANAGER_GROUP).exists()
    
class IsDeliveryCrew(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.groups.filter(name=DELIVERY_GROUP).exists()

class IsManagerOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        
        if not request.user or not request.user.is_authenticated:
            return False
        
        return request.user.is_staff and request.user.groups.filter(name=MANAGER_GROUP).exists()
