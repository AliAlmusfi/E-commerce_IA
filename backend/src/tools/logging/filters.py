from logging import Filter
from .context import get_correlation_id
import socket

class CorrelationIdFilter(Filter):
    def filter(self, record):
        record.correlation_id = get_correlation_id()
        record.container_id = socket.gethostname()
        return True