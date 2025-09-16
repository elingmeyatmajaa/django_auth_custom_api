from django.db import models
from django.contrib.auth.models import AbstractUser

# User model
class User(AbstractUser):
    email = models.EmailField(unique=True)
    email_verified_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']


# Role model
class Role(models.Model):
    name = models.CharField(max_length=255)
    guard_name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


# Permission model
class Permission(models.Model):
    name = models.CharField(max_length=255)
    guard_name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


# Pivot: role_has_permissions
class RoleHasPermission(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)


# Pivot: model_has_roles (user → role)
class ModelHasRole(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    model_id = models.BigIntegerField()
    model_type = models.CharField(max_length=255)


# Pivot: model_has_permissions (user → permission)
class ModelHasPermission(models.Model):
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
    model_id = models.BigIntegerField()
    model_type = models.CharField(max_length=255)


# Action model
class Action(models.Model):
    name = models.CharField(max_length=255)


# Module Action
class ModuleAction(models.Model):
    module_id = models.BigIntegerField()
    action = models.ForeignKey(Action, on_delete=models.CASCADE)


# Reset Token
class PasswordResetToken(models.Model):
    email = models.CharField(max_length=255)
    token = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
