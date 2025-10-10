from rest_framework.routers import DefaultRouter
from .views import Todoviewsets

router = DefaultRouter()
router.register('', Todoviewsets)

urlpatterns = router.urls