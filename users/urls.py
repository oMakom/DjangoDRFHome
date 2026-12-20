from rest_framework.routers import SimpleRouter

from users.views import UserViewSet, PaymentViewSet
from users.apps import UsersConfig

app_name = UsersConfig.name

router = SimpleRouter()
router.register(r"payments", PaymentViewSet)
router.register(r"", UserViewSet)

urlpatterns = []

urlpatterns += router.urls
