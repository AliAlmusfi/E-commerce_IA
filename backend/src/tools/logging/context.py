import uuid
from contextvars import ContextVar



correlation_id_var = ContextVar("correlation_id", default="unknown")


def set_correlation_id(correlation_id: str):
    correlation_id_var.set(correlation_id)

def get_correlation_id() -> str:
    return correlation_id_var.get()


# ------------------------------------------------------------------------


request_start_time_var = ContextVar("request_start_time", default="0")

def set_request_start_time(request_start_time: float):
    request_start_time_var.set(request_start_time)

def get_request_start_time() -> float:
    return request_start_time_var.get()
