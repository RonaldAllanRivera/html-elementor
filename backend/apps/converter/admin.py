from django.contrib import admin
from .models import ConversionJob
from .tasks import convert_html_to_elementor


@admin.register(ConversionJob)
class ConversionJobAdmin(admin.ModelAdmin):
    list_display = ['id', 'original_filename', 'user', 'organization', 'status', 'created_at', 'completed_at']
    list_filter = ['status', 'created_at', 'organization']
    search_fields = ['id', 'user__username', 'organization__name', 'original_filename']
    readonly_fields = ['id', 'created_at', 'started_at', 'completed_at', 'widget_count', 'section_count', 'file_size_bytes']
    
    fieldsets = (
        ('Job Info', {
            'fields': ('id', 'user', 'organization', 'status')
        }),
        ('Content', {
            'fields': ('original_filename', 'file_size_bytes', 'html_content', 'elementor_json')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'started_at', 'completed_at')
        }),
        ('Stats', {
            'fields': ('widget_count', 'section_count', 'error_message')
        }),
    )
    
    actions = ['retry_failed_jobs']
    
    def retry_failed_jobs(self, request, queryset):
        count = 0
        for job in queryset.filter(status='failed'):
            convert_html_to_elementor.delay(str(job.id))
            count += 1
        self.message_user(request, f"Retrying {count} failed jobs")
    retry_failed_jobs.short_description = "Retry failed conversions"
