from rest_framework import serializers
from .models import ConversionJob


class ConversionJobSerializer(serializers.ModelSerializer):
    organization_name = serializers.CharField(source='organization.name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = ConversionJob
        fields = [
            'id', 'user', 'user_email', 'organization', 'organization_name',
            'html_content', 'elementor_json', 'original_filename', 'file_size_bytes',
            'status', 'error_message', 'created_at', 'started_at', 'completed_at',
            'widget_count', 'section_count'
        ]
        read_only_fields = [
            'id', 'user', 'organization', 'status', 'error_message',
            'started_at', 'completed_at', 'widget_count', 'section_count',
            'file_size_bytes', 'elementor_json'
        ]


class ConversionJobCreateSerializer(serializers.ModelSerializer):
    html_content = serializers.CharField(
        write_only=True,
        help_text="Raw HTML content to convert"
    )
    filename = serializers.CharField(
        write_only=True,
        required=False,
        default="uploaded.html",
        help_text="Original filename"
    )
    
    class Meta:
        model = ConversionJob
        fields = ['html_content', 'filename']
    
    def validate_html_content(self, value):
        # Basic HTML validation
        if not value.strip():
            raise serializers.ValidationError("HTML content cannot be empty")
        
        # Check content size (get from user's plan)
        content_size = len(value.encode('utf-8'))
        request = self.context.get('request')
        
        if request and request.user.organization:
            subscription = getattr(request.user.organization, 'subscription', None)
            if subscription:
                max_size = subscription.plan.max_file_size_mb * 1024 * 1024
                if content_size > max_size:
                    raise serializers.ValidationError(
                        f"HTML content size exceeds plan limit of {subscription.plan.max_file_size_mb}MB"
                    )
        
        return value
    
    def create(self, validated_data):
        request = self.context.get('request')
        html_content = validated_data.pop('html_content')
        filename = validated_data.pop('filename', 'uploaded.html')
        
        return ConversionJob.objects.create(
            user=request.user,
            organization=request.user.organization,
            html_content=html_content,
            original_filename=filename,
            file_size_bytes=len(html_content.encode('utf-8'))
        )
