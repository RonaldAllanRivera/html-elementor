from django.contrib import admin
from .models import Plan, Subscription, UsageRecord


@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ['name', 'price_monthly', 'max_conversions_per_month', 'max_file_size_mb', 'max_team_members', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['organization', 'plan', 'status', 'current_period_end', 'cancel_at_period_end']
    list_filter = ['status', 'plan', 'cancel_at_period_end']
    search_fields = ['organization__name', 'stripe_subscription_id']
    readonly_fields = ['id', 'stripe_subscription_id', 'current_period_start', 'current_period_end', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Subscription Info', {
            'fields': ('id', 'organization', 'plan', 'status')
        }),
        ('Stripe', {
            'fields': ('stripe_subscription_id', 'cancel_at_period_end')
        }),
        ('Period', {
            'fields': ('current_period_start', 'current_period_end')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    actions = ['mark_as_canceled', 'mark_as_active']
    
    def mark_as_canceled(self, request, queryset):
        queryset.update(status='canceled')
        self.message_user(request, f"Marked {queryset.count()} subscriptions as canceled")
    mark_as_canceled.short_description = "Mark as Canceled"
    
    def mark_as_active(self, request, queryset):
        queryset.update(status='active')
        self.message_user(request, f"Marked {queryset.count()} subscriptions as active")
    mark_as_active.short_description = "Mark as Active"


@admin.register(UsageRecord)
class UsageRecordAdmin(admin.ModelAdmin):
    list_display = ['organization', 'period_start', 'period_end', 'conversions_count']
    list_filter = ['period_start', 'organization']
    search_fields = ['organization__name']
    readonly_fields = ['id', 'created_at', 'updated_at']
