from rest_framework import viewsets, generics
from rest_framework.permissions import AllowAny, IsAuthenticated

from users.models import User, Payment
from users.permissions import IsOwner
from users.serializers import (
    UserWithPaymentsSerializer,
    PaymentSerializer,
    UserRegisterSerializer,
    UserSerializer,
    UserPublicSerializer,
)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    http_method_names = ["get", "patch", "put", "delete", "head", "options"]

    def get_serializer_class(self):
        if self.action == "list":
            return UserWithPaymentsSerializer  # с историей для списка
        if self.action == "retrieve":
            if self.get_object() == self.request.user:
                return UserSerializer  # полный профиль — свой
            return UserPublicSerializer  # урезанный профиль — чужой
        return UserSerializer  # для update — полный

    def get_permissions(self):
        if self.action in ("update", "partial_update", "destroy"):
            self.permission_classes = [IsAuthenticated, IsOwner]
        else:
            self.permission_classes = [IsAuthenticated]
        return super().get_permissions()


class UserRegisterAPIView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [AllowAny]


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    filterset_fields = ["paid_course", "paid_lesson", "payment_method"]
    ordering_fields = ["payment_date"]
    ordering = ["-payment_date"]
