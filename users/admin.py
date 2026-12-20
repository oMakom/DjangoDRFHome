from django.contrib import admin

from users.models import User, Payment


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "username", "first_name", "last_name", "avatar", "phone_number")
    list_filter = ("username", "email")
    search_fields = ("username", "email")


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("user", "payment_date", "paid_course", "paid_lesson", "amount", "payment_method")
