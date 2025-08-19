from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet, LeaveRequestViewSet

router = DefaultRouter()
router.register("employees", EmployeeViewSet)
router.register("leaves", LeaveRequestViewSet)

urlpatterns = router.urls
