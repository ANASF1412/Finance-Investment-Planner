"""
MongoDB configuration module to suppress heartbeat messages
"""
import logging
import sys
import os
from pymongo import monitoring

# Configure logging to suppress MongoDB heartbeat messages
class HeartbeatFilter(logging.Filter):
    def filter(self, record):
        return not ('heartbeat' in record.getMessage().lower() or 
                    'topology' in record.getMessage().lower() or
                    '$oid' in record.getMessage().lower())

# Set up logging configuration
def configure_mongodb_logging():
    # Set MongoDB logger to WARNING level
    logging.getLogger('pymongo').setLevel(logging.WARNING)
    logging.getLogger('mongoengine').setLevel(logging.WARNING)
    
    # Add our custom filter to the pymongo logger
    pymongo_logger = logging.getLogger('pymongo')
    pymongo_logger.addFilter(HeartbeatFilter())
    
    # Configure a basic handler if none exists
    if not pymongo_logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter('%(levelname)s: %(message)s'))
        pymongo_logger.addHandler(handler)

# Disable the command logger
class CommandLoggerSilencer(monitoring.CommandListener):
    def started(self, event):
        pass
    
    def succeeded(self, event):
        pass
    
    def failed(self, event):
        pass

# Register the command logger silencer
monitoring.register(CommandLoggerSilencer())

# Configure logging
configure_mongodb_logging()

# Set environment variable to disable MongoDB logging
os.environ['PYMONGO_MONITOR_ENABLED'] = 'false'