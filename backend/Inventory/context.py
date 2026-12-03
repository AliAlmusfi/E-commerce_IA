from contextvars import ContextVar

flask_corr_id_var = ContextVar("flask_corr_id", default="unknown")

def set_correlation_id(correlation_id: str):
    return flask_corr_id_var.set(correlation_id)

def get_correlation_id() -> str:
    return flask_corr_id_var.get()