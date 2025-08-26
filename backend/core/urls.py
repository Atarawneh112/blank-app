from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MachineViewSet, BreakdownReportViewSet

router = DefaultRouter()
router.register(r'machines', MachineViewSet)
router.register(r'reports', BreakdownReportViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
