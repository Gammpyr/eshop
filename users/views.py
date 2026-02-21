from rest_framework import viewsets
from rest_framework_simplejwt.views import TokenObtainPairView

from users.models import User
from users.serializers import MyTokenObtainPairSerializer, UserSerializer


class MyTokenObtainPairView(TokenObtainPairView):
    """
    Контроллер для получения токена JWT
    """

    serializer_class = MyTokenObtainPairSerializer


class UsersViewSet(viewsets.ModelViewSet):
    """
    Контроллер для работы с пользователями
    """

    queryset = User.objects.all()
    serializer_class = UserSerializer
