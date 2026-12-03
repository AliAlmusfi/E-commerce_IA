import time
import logging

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

    def exceptionLog(self, title:str, extra_dict:dict={}):
        current_time = time.perf_counter()
                
        log_extra = {
            **self.extra_dict,
            **extra_dict,
            "time": current_time - self.saved_time
        }
        
        self.logger.exception(
            msg = title,
            extra = log_extra
        )
        self.set_time_checkpoint(current_time)        
    
    def errorLog(self, title:str, extra_dict:dict={}):
            current_time = time.perf_counter()
                    
            log_extra = {
                **self.extra_dict,
                **extra_dict,
                "time": current_time - self.saved_time
            }
            
            self.logger.error(
                msg = title,
                extra = log_extra
            )
            self.set_time_checkpoint(current_time)
    
    def warningLog(self, title:str, extra_dict:dict={}):
            current_time = time.perf_counter()
                    
            log_extra = {
                **self.extra_dict,
                **extra_dict,
                "time": current_time - self.saved_time
            }
            
            self.logger.warning(
                msg = title,
                extra = log_extra
            )
            self.set_time_checkpoint(current_time)
    


# -------------------------------------------------------------------
from functools import wraps
def log_decorator(name:str, msg:str, extra:dict={}):
    logger = Logger(name, extra, time.perf_counter())
    
    def decorator(func:function):
    
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            logger.infoLog(msg)
            return result
        
        return wrapper
    
    return decorator







