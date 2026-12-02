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

logger = logging.getLogger(__name__)

class requestStartTimeMeasurementMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.start_time = time.perf_counter()
        set_request_start_time(request.start_time)
        
        response = self.get_response(request)

        duration = time.perf_counter() - request.start_time
        # we can use it for logs later
        logger.info("Request Ended", extra={
            "response_body": response.data,
            "time": duration
        })

        return response