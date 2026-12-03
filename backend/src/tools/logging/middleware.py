import uuid
from .context import set_correlation_id, set_request_start_time


class CorrelationIdMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Accept upstream ID or create a new one
        correlation_id = request.headers.get("X-Correlation-ID") or uuid.uuid4().hex
        request.correlation_id = correlation_id
        set_correlation_id(correlation_id)
        
        response = self.get_response(request)
        response["X-Correlation-ID"] = correlation_id  # Echo back in response
        return response

# ------------------------------------------------------------------------------------

import time
import logging
import json

logger = logging.getLogger(__name__)

class requestStartTimeMeasurementMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.start_time = time.perf_counter()
        set_request_start_time(request.start_time)
        
        response = self.get_response(request)
        
        response_body = None
        
        # 1. Only try to parse if the Content-Type is JSON
        content_type = response.get('Content-Type', '')

        if 'application/json' in content_type:
            try:
                response_body = json.loads(response.content.decode('utf-8'))
            except json.JSONDecodeError:
                response_body = "Failed to decode JSON"
        elif 'text/plain' in content_type:
            # Handle Prometheus metrics or other plain text
            response_body = None

        duration = time.perf_counter() - request.start_time
        # we can use it for logs later
        logger.info("Request Ended", extra={
            "response_body": response_body,
            "time": duration
        })

        return response