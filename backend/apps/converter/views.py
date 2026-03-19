from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.http import FileResponse
from django.shortcuts import get_object_or_404

from .models import ConversionJob
from .serializers import ConversionJobSerializer, ConversionJobCreateSerializer
from .tasks import convert_html_to_elementor


class ConversionJobViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing HTML to Elementor conversion jobs.
    """
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Users can only see jobs from their organization
        return ConversionJob.objects.filter(
            organization=self.request.user.organization
        ).select_related('user', 'organization')
    
    def get_serializer_class(self):
        if self.action == 'create':
            return ConversionJobCreateSerializer
        return ConversionJobSerializer
    
    def create(self, request, *args, **kwargs):
        """Upload HTML file and start conversion"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Create job
        job = serializer.save()
        
        # Start async conversion task
        convert_html_to_elementor.delay(str(job.id))
        
        # Return job details
        output_serializer = ConversionJobSerializer(job)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        """Download the generated Elementor JSON"""
        job = self.get_object()
        
        if not job.is_complete:
            return Response(
                {'error': 'Conversion not yet complete'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not job.elementor_json:
            return Response(
                {'error': 'No output available'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Return JSON content with appropriate headers
        from django.http import HttpResponse
        import json
        
        response = HttpResponse(
            job.elementor_json,
            content_type='application/json'
        )
        response['Content-Disposition'] = f'attachment; filename="{job.original_filename.rsplit(".", 1)[0]}.json"'
        return response
    
    @action(detail=True, methods=['get'])
    def status(self, request, pk=None):
        """Get current status of conversion job"""
        job = self.get_object()
        return Response({
            'id': str(job.id),
            'status': job.status,
            'error_message': job.error_message,
            'widget_count': job.widget_count,
            'section_count': job.section_count,
            'created_at': job.created_at,
            'completed_at': job.completed_at
        })
