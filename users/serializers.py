from rest_framework import serializers

from users.models import User, Payment


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "phone_number", "city", "avatar"]


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = "__all__"

    def validate(self, attrs):
        if attrs.get("paid_course") and attrs.get("paid_lesson"):
            raise serializers.ValidationError(
                "Платёж может относиться либо к курсу, либо к уроку, но не к обоим."
            )
        return attrs
