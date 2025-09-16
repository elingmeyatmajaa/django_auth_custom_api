from rest_framework import generics, viewsets
from .models import User, Role, Permission
from .serializers import UserSerializer, RoleSerializer, PermissionSerializer
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import ModelHasRole, ModelHasPermission, User, Role, Permission
from .serializers import AssignRoleSerializer, AssignPermissionSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .permissions import HasPermission
from rest_framework.permissions import IsAuthenticated
from .permissions import require_permission
from .utils import api_response   # ⬅️ import utils di sini
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework.exceptions import AuthenticationFailed
from .utils import api_response

# Register User
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        return api_response(
            success=True,
            code=201,
            message="User registered successfully",
            data=response.data
        )

# Role
class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer

# Permission
class PermissionViewSet(viewsets.ModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer

class CustomLoginSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # Tambah custom claim
        token['email'] = user.email
        return token

    def validate(self, attrs):
        data = super().validate(attrs)
        data['user'] = {
            "id": self.user.id,
            "email": self.user.email,
            "username": self.user.username
        }
        return data


class LoginView(TokenObtainPairView):
    serializer_class = CustomLoginSerializer
    
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        if response.status_code == 200:
            return api_response(
                success=True,
                code=200,
                message="Login successful",
                data=response.data
            )
        return api_response(
            success=False,
            code=response.status_code,
            message="Login failed",
            errors=response.data
        )
    
    
# Assign Role ke User
class AssignRoleView(APIView):
  def post(self, request):
        serializer = AssignRoleSerializer(data=request.data)
        if serializer.is_valid():
            user_id = serializer.validated_data['user_id']
            role_id = serializer.validated_data['role_id']

            ModelHasRole.objects.create(
                role_id=role_id,
                model_id=user_id,
                model_type="User"
            )
            return api_response(
                success=True,
                code=201,
                message="Role assigned to user"
            )
        return api_response(
            success=False,
            code=400,
            message="Validation error",
            errors=serializer.errors
        )


# Assign Permission ke User
class AssignPermissionView(APIView):
     def post(self, request):
        serializer = AssignPermissionSerializer(data=request.data)
        if serializer.is_valid():
            user_id = serializer.validated_data['user_id']
            permission_id = serializer.validated_data['permission_id']

            ModelHasPermission.objects.create(
                permission_id=permission_id,
                model_id=user_id,
                model_type="User"
            )
            return api_response(
                success=True,
                code=201,
                message="Permission assigned to user"
            )
        return api_response(
            success=False,
            code=400,
            message="Validation error",
            errors=serializer.errors
        )


class OnlyCreateUserView(APIView):
    permission_classes = [IsAuthenticated, require_permission("create_user")]

    def get(self, request):
        return api_response(
            success=True,
            code=200,
            message="You have create_user permission!",
            data={"user": request.user.username}
        )