from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Employee  # Make sure you're importing both

# Custom User Admin
class UserAdmin(BaseUserAdmin):
    list_display = ('email', 'name', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('name',)}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'name', 'password1', 'password2'),
        }),
    )
    search_fields = ('email', 'name')
    ordering = ('email',)
    filter_horizontal = ('groups', 'user_permissions',)

# Employee Admin
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'position', 'created_at')
    search_fields = ('name', 'email', 'position')
    list_filter = ('position', 'created_at')

# Register your models here
admin.site.register(User, UserAdmin)
admin.site.register(Employee, EmployeeAdmin)++