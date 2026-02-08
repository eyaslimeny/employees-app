from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    RegisterView, 
    LoginView, 
    LogoutView,
    EmployeeListCreateView, 
    EmployeeDetailView,
    UserProfileView,
    ChangePasswordView
)

urlpatterns = [
    # Authentication
    path('api/auth/register/', RegisterView.as_view(), name='register'),
    path('api/auth/login/', LoginView.as_view(), name='login'),
    path('api/auth/logout/', LogoutView.as_view(), name='logout'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/auth/profile/', UserProfileView.as_view(), name='profile'),
    path('api/auth/change-password/', ChangePasswordView.as_view(), name='change_password'),
    
    # Employees CRUD
    path('api/employees/', EmployeeListCreateView.as_view(), name='employee_list'),
    path('api/employees/<int:pk>/', EmployeeDetailView.as_view(), name='employee_detail'),
]