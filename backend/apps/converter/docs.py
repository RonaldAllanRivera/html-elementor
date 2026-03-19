from drf_spectacular.utils import extend_schema_view

from .schema import convert_and_download_schema, convert_html_schema, health_check_schema

converter_api_docs = extend_schema_view(
    convert_html=convert_html_schema,
    convert_and_download=convert_and_download_schema,
    health_check=health_check_schema,
)
