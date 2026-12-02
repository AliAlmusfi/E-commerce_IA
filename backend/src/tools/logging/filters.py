from logging import Filter
from .context import get_correlation_id

class CorrelationIdFilter(Filter):
    def filter(self, record):
        record.correlation_id = get_correlation_id()
        return True