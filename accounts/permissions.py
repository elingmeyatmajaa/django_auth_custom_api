from rest_framework.permissions import BasePermission
from .models import ModelHasRole, RoleHasPermission, ModelHasPermission, Permission

class HasPermission(BasePermission):
    def __init__(self, perm_name):
        self.perm_name = perm_name

    def has_permission(self, request, view):
        user = request.user
        if not user.is_authenticated:
            return False

        # cek langsung user punya permission
        user_permissions = ModelHasPermission.objects.filter(
            model_id=user.id, model_type="User"
        ).select_related("permission")
        if any(p.permission.name == self.perm_name for p in user_permissions):
            return True


        # cek via role
        user_roles = ModelHasRole.objects.filter(model_id=user.id, model_type="User")
        for ur in user_roles:
            role_perms = RoleHasPermission.objects.filter(role_id=ur.role_id).select_related("permission")
            if any(rp.permission.name == self.perm_name for rp in role_perms):
                return True

        return False
    
def require_permission(perm_name):
    class _HasPermission(HasPermission):
        def __init__(self):
            super().__init__(perm_name)
    return _HasPermission