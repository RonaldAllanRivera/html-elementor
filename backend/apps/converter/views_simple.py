from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.http import HttpResponse
import json

from .parser import HTMLParser, ElementorBuilder
from .schema import convert_html_schema, convert_and_download_schema, health_check_schema


@api_view(['POST'])
@permission_classes([AllowAny])
@convert_html_schema
def convert_html(request):
    """
    Simple conversion endpoint - no auth required.
    
    POST /api/convert/
    {
        "html_content": "<html>...</html>",
        "filename": "optional.html"
    }
    
    Returns Elementor JSON immediately (synchronous).
    """
    html_content = request.data.get('html_content', '')
    filename = request.data.get('filename', 'converted.html')
    
    if not html_content or not html_content.strip():
        return Response(
            {'error': 'html_content is required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        # Parse HTML
        parser = HTMLParser(html_content)
        parsed_data = parser.parse()
        
        # Build Elementor JSON
        builder = ElementorBuilder(parsed_data)
        elementor_json = builder.build()
        
        # Validate
        builder.validate(elementor_json)
        
        return Response({
            'success': True,
            'filename': filename.rsplit('.', 1)[0] + '.json',
            'elementor_json': elementor_json,
            'stats': {
                'widget_count': builder.get_widget_count(),
                'section_count': builder.get_section_count()
            }
        })
        
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
@permission_classes([AllowAny])
@convert_and_download_schema
def convert_and_download(request):
    """
    Convert and return JSON file for download.
    
    POST /api/convert/download/
    {
        "html_content": "<html>...</html>",
        "filename": "optional.html"
    }
    
    Returns JSON file with Content-Disposition header.
    """
    html_content = request.data.get('html_content', '')
    filename = request.data.get('filename', 'converted.html')
    
    if not html_content or not html_content.strip():
        return Response(
            {'error': 'html_content is required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        # Parse HTML
        parser = HTMLParser(html_content)
        parsed_data = parser.parse()
        
        # Build Elementor JSON
        builder = ElementorBuilder(parsed_data)
        elementor_json = builder.build()
        
        # Validate
        builder.validate(elementor_json)
        
        # Return as downloadable file
        json_filename = filename.rsplit('.', 1)[0] + '.json'
        response = HttpResponse(
            json.dumps(elementor_json, ensure_ascii=False, indent=2),
            content_type='application/json'
        )
        response['Content-Disposition'] = f'attachment; filename="{json_filename}"'
        
        return response
        
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([AllowAny])
@health_check_schema
def health_check(request):
    """Simple health check endpoint"""
    return Response({
        'status': 'ok',
        'service': 'HTML to Elementor Converter',
        'version': '1.0.0'
    })
