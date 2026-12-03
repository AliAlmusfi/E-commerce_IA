import grpc
from context import set_correlation_id

class CorrelationInterceptor(grpc.ServerInterceptor):
    def intercept_service(self, continuation, handler_call_details):
        # Extract metadata from the gRPC call
        metadata = dict(handler_call_details.invocation_metadata or [])
        corr_id = metadata.get("x-correlation-id", "unknown")
        
        set_correlation_id(corr_id)
        
        # Continue processing the request
        response = continuation(handler_call_details)
        return response