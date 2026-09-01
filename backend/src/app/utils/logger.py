"""Logging configuration"""
import logging
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    """JSON log formatter"""
    def format(self, record):
        log_obj = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "logger": record.name,
        }
        if record.exc_info:
            log_obj["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_obj)

def setup_logging(name: str) -> logging.Logger:
    """Setup logging"""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # JSON formatter
    formatter = JSONFormatter()
    console_handler.setFormatter(formatter)
    
    logger.addHandler(console_handler)
    return logger
