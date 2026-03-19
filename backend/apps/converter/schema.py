from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

convert_html_schema = extend_schema(
    tags=["Conversion"],
    summary="Convert HTML to Elementor JSON",
    description="Parse HTML and return the generated Elementor JSON payload.",
    request={
        "application/json": {
            "type": "object",
            "properties": {
                "html_content": {"type": "string", "example": "<section class='hero'><h1>Hello</h1></section>"},
                "filename": {"type": "string", "example": "sample.html"},
            },
            "required": ["html_content"],
        }
    },
    responses={
        200: OpenApiResponse(description="Conversion succeeded"),
        400: OpenApiResponse(description="Validation failed"),
        500: OpenApiResponse(description="Conversion failed"),
    },
)

convert_and_download_schema = extend_schema(
    tags=["Conversion"],
    summary="Convert HTML and download Elementor JSON",
    description="Convert HTML and return a downloadable JSON response.",
    request={
        "application/json": {
            "type": "object",
            "properties": {
                "html_content": {"type": "string"},
                "filename": {"type": "string"},
            },
            "required": ["html_content"],
        }
    },
    responses={
        200: OpenApiResponse(description="Download ready"),
        400: OpenApiResponse(description="Validation failed"),
        500: OpenApiResponse(description="Conversion failed"),
    },
)

health_check_schema = extend_schema(
    tags=["Health"],
    summary="Health check",
    description="Check API health status.",
    responses={200: OpenApiResponse(description="Service healthy")},
)
