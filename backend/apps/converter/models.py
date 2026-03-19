from django.db import models
from django.conf import settings
from apps.organizations.models import Organization
import uuid


class ConversionJob(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='conversion_jobs')
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='conversion_jobs')
    
    html_content = models.TextField(help_text="Raw HTML content")
    elementor_json = models.TextField(blank=True, help_text="Generated Elementor JSON")
    
    original_filename = models.CharField(max_length=255)
    file_size_bytes = models.IntegerField(help_text="Size of HTML content in bytes")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    error_message = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    widget_count = models.IntegerField(default=0)
    section_count = models.IntegerField(default=0)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['organization', '-created_at']),
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['status']),
        ]

    def __str__(self):
        return f"{self.original_filename} - {self.status}"

    @property
    def is_complete(self):
        return self.status == 'completed'

    @property
    def is_failed(self):
        return self.status == 'failed'

    @property
    def is_processing(self):
        return self.status == 'processing'
