import logging
from pythonjsonlogger import jsonlogger
from context import get_correlation_id
import socket

# 1. The Filter to inject Correlation ID
class FlaskCorrelationFilter(logging.Filter):
    def filter(self, record):
        record.correlation_id = get_correlation_id()
        record.container_id = socket.gethostname()
        return True

def init_logging():
    # 2. The Formatter (Configured exactly like Django)
    formatter = jsonlogger.JsonFormatter(
        rename_fields={"asctime": "timestamp", "levelname": "level"},
        datefmt="%Y-%m-%dT%H:%M:%S%z",
    )

    # 3. The Handler
    handler = logging.StreamHandler()
    handler.setFormatter(formatter)
    handler.addFilter(FlaskCorrelationFilter())

    # 4. Apply to Root Logger
    root_logger = logging.getLogger()
    # Clear existing handlers to avoid duplicate logs if Flask reloads
    root_logger.handlers = [] 
    root_logger.addHandler(handler)
    root_logger.setLevel(logging.INFO)


import time

class Logger:
    def __init__(self, name:str, extra_dict:dict={}, request_start_time:float=None):
        self.logger = logging.getLogger(name)
        self.extra_dict = extra_dict
        self.saved_time = request_start_time if request_start_time is not None else time.perf_counter()

    def set_time_checkpoint(self, wanted_time:float=None):
        self.saved_time =  wanted_time if wanted_time is not None else time.perf_counter()

    def set_extra_dict(self, dict:dict):
        self.extra_dict = dict
    
    def infoLog(self, title:str, extra_dict:dict={}):
        current_time = time.perf_counter()
        
        log_extra = {
            **self.extra_dict,
            **extra_dict,
            "time": current_time - self.saved_time
        }
        
        self.logger.info(
            msg = title,
            extra = log_extra
        )
        self.set_time_checkpoint(current_time)

