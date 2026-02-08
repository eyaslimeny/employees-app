from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet
from django.urls import path
router = DefaultRouter()
router.register(r'employees', EmployeeViewSet)
from .views import employee_list_create
from .views import employee_update_delete
urlpatterns = [
    path('api/employees/', employee_list_create),
    path('api/employees/<int:pk>/', employee_update_delete),
] + router.urls