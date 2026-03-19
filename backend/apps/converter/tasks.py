from celery import shared_task
from django.core.files.base import ContentFile
from django.utils import timezone
import json
import logging

from .models import ConversionJob
from .parser import HTMLParser, ElementorBuilder

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=3)
def convert_html_to_elementor(self, job_id):
    """
    Convert HTML file to Elementor JSON format.
    Based on proven conversion patterns.
    """
    try:
        job = ConversionJob.objects.get(id=job_id)
        job.status = 'processing'
        job.started_at = timezone.now()
        job.save()
        
        logger.info(f"Starting conversion for job {job_id}")
        
        # Get HTML content from database
        html_content = job.html_content
        
        # Parse HTML
        parser = HTMLParser(html_content)
        parsed_data = parser.parse()
        
        logger.info(f"Parsed HTML for job {job_id}")
        
        # Build Elementor JSON
        builder = ElementorBuilder(parsed_data)
        elementor_json = builder.build()
        
        # Validate JSON
        builder.validate(elementor_json)
        
        logger.info(f"Built Elementor JSON for job {job_id}")
        
        # Save JSON to database
        job.elementor_json = json.dumps(elementor_json, ensure_ascii=False)
        
        # Update job
        job.status = 'completed'
        job.completed_at = timezone.now()
        job.widget_count = builder.get_widget_count()
        job.section_count = builder.get_section_count()
        job.save()
        
        logger.info(f"Completed conversion for job {job_id}")
        
        # Update usage record
        update_usage_record.delay(str(job.organization.id), str(job.created_at.date()))
        
        return {
            'job_id': str(job_id),
            'status': 'completed',
            'widget_count': job.widget_count,
            'section_count': job.section_count
        }
        
    except ConversionJob.DoesNotExist:
        logger.error(f"Job {job_id} not found")
        raise
        
    except Exception as exc:
        logger.error(f"Error converting job {job_id}: {str(exc)}")
        job.status = 'failed'
        job.error_message = str(exc)
        job.save()
        raise self.retry(exc=exc, countdown=60)


@shared_task
def update_usage_record(organization_id, date_str):
    """
    Update monthly usage counter for organization.
    """
    from apps.subscriptions.models import UsageRecord
    from apps.organizations.models import Organization
    from datetime import datetime
    from dateutil.relativedelta import relativedelta
    
    try:
        org = Organization.objects.get(id=organization_id)
        date = datetime.strptime(date_str, '%Y-%m-%d').date()
        
        # Get period start (first day of month)
        period_start = date.replace(day=1)
        # Get period end (last day of month)
        period_end = (period_start + relativedelta(months=1)) - relativedelta(days=1)
        
        # Get or create usage record
        usage, created = UsageRecord.objects.get_or_create(
            organization=org,
            period_start=period_start,
            defaults={'period_end': period_end, 'conversions_count': 0}
        )
        
        # Increment count
        usage.conversions_count += 1
        usage.save()
        
        logger.info(f"Updated usage for {org.name}: {usage.conversions_count} conversions")
        
    except Exception as exc:
        logger.error(f"Error updating usage: {str(exc)}")
        raise


@shared_task
def cleanup_old_jobs():
    """
    Delete conversion jobs older than 30 days to prevent database bloat.
    """
    from datetime import timedelta
    
    cutoff_date = timezone.now() - timedelta(days=30)
    count = ConversionJob.objects.filter(created_at__lt=cutoff_date).delete()[0]
    
    logger.info(f"Cleaned up {count} old conversion jobs")
    return count
