from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'organization', 'role', 'is_active', 'date_joined']
    list_filter = ['role', 'is_active', 'organization', 'date_joined']
    search_fields = ['username', 'email', 'organization__name']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Organization', {'fields': ('organization', 'role', 'avatar')}),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Organization', {'fields': ('organization', 'role')}),
    )
    
    actions = ['change_role_to_admin', 'change_role_to_member']
    
    def change_role_to_admin(self, request, queryset):
        queryset.update(role='admin')
        self.message_user(request, f"Changed {queryset.count()} users to admin role")
    change_role_to_admin.short_description = "Change role to Admin"
    
    def change_role_to_member(self, request, queryset):
        queryset.update(role='member')
        self.message_user(request, f"Changed {queryset.count()} users to member role")
    change_role_to_member.short_description = "Change role to Member"
