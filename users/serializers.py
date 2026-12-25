from rest_framework import serializers

from users.models import User, Payment


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = "__all__"

    def validate(self, attrs):
        if attrs.get("paid_course") and attrs.get("paid_lesson"):
            raise serializers.ValidationError("Платёж может относиться либо к курсу, либо к уроку, но не к обоим.")
        return attrs


class PaymentHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ["id", "payment_date", "paid_course", "paid_lesson", "amount", "payment_method"]


class UserWithPaymentsSerializer(serializers.ModelSerializer):
    payments = serializers.SerializerMethodField()

    def get_payments(self, obj):
        request = self.context.get("request")
        if request and request.user == obj:
            return PaymentHistorySerializer(obj.payments.all()[:5], many=True).data
        return []

    class Meta:
        model = User
        fields = ["id", "email", "phone_number", "city", "avatar", "payments"]


class UserRegisterSerializer(serializers.ModelSerializer):
    """Для регистрации: принимает пароль, хэширует его, проверяет email на уникальность."""

    class Meta:
        model = User
        fields = ["id", "email", "password", "phone_number", "city", "avatar"]
        extra_kwargs = {"password": {"write_only": True}}

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Пользователь с таким email уже существует."
            )
        return value

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.username = user.email  # username заполняем email'ом, чтобы база не ругалась
        user.save()
        return user


class UserSerializer(serializers.ModelSerializer):
    """Полный профиль — сам владелец."""

    payments = serializers.SerializerMethodField()

    def get_payments(self, obj):
        payments = obj.payments.all().order_by("-payment_date")[:5]
        return PaymentHistorySerializer(payments, many=True).data

    class Meta:
        model = User
        fields = ("id", "email", "username", "last_name", "phone_number", "city", "avatar", "payments")
        read_only_fields = ("email",)


class UserPublicSerializer(serializers.ModelSerializer):
    """Общая информация — чужой профиль."""

    class Meta:
        model = User
        fields = ("id", "email", "username", "phone_number", "city", "avatar")