from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrReadOnly(BasePermission):
    """
    The request is authenticated as an admin user, or is a read-only request.
    """
    def has_permission(self, request, view):
        return bool(
            request.method in SAFE_METHODS or
            request.user and request.user.is_staff
        )

class IsProductionSupervisor(BasePermission):
    """
    Allows access only to users with the 'production_supervisor' role.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'production_supervisor')

class IsMaintenanceManager(BasePermission):
    """
    Allows access only to users with the 'maintenance_manager' role.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'maintenance_manager')

class IsMaintenanceTechnician(BasePermission):
    """
    Allows access only to users with the 'maintenance_technician' role.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'maintenance_technician')

class IsOwnerOrManager(BasePermission):
    """
    Custom permission to only allow owners of an object or maintenance managers to see it.
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request,
        # so we'll always allow GET, HEAD or OPTIONS requests.
        if request.method in SAFE_METHODS:
            # Allow if user is the one who reported it, or a manager/admin
            return (
                obj.reported_by == request.user or
                request.user.role in ['maintenance_manager', 'plant_manager'] or
                request.user.is_staff
            )

        # Write permissions are only allowed to the manager.
        return request.user.role == 'maintenance_manager' or request.user.is_staff
