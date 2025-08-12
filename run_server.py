import os
import sys
import re
import subprocess
import threading
import logging

# Set environment variables to disable MongoDB logging before importing Django
os.environ['PYMONGO_MONITOR_ENABLED'] = 'false'
os.environ['DJANGO_SETTINGS_MODULE'] = 'core.settings'

# Import our MongoDB configuration to suppress heartbeat messages
import mongodb_config

def filter_output(process):
    """Filter MongoDB heartbeat messages from the output"""
    while True:
        output = process.stdout.readline()
        if output == '' and process.poll() is not None:
            break
        if output:
            # Skip MongoDB heartbeat messages
            if not re.search(r'(Server heartbeat|topologyId|\$oid|driverConnectionId|isWritablePrimary|maxBsonObjectSize)', output):
                sys.stdout.write(output)
                sys.stdout.flush()
    
    # Check for errors
    if process.returncode != 0:
        print(f"Process exited with code {process.returncode}")

def setup_logging():
    """Configure logging to suppress MongoDB messages"""
    # Disable pymongo logging
    logging.getLogger('pymongo').setLevel(logging.ERROR)
    logging.getLogger('mongoengine').setLevel(logging.ERROR)
    
    # Disable Django's debug logging
    logging.getLogger('django').setLevel(logging.INFO)
    
    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    
    # Clear existing handlers
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)
    
    # Add our own handler
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter('%(levelname)s: %(message)s'))
    root_logger.addHandler(handler)

if __name__ == "__main__":
    # Set up logging
    setup_logging()
    
    print("Starting Django server with MongoDB heartbeat messages suppressed...")
    print("Access the application at: http://127.0.0.1:8000/")
    print("Press Ctrl+C to stop the server")
    print("-" * 70)
    
    # Set environment variables for the subprocess
    env = os.environ.copy()
    env['PYTHONPATH'] = os.path.dirname(os.path.abspath(__file__))
    env['PYMONGO_MONITOR_ENABLED'] = 'false'
    env['PYTHONIOENCODING'] = 'utf-8'
    
    # Create a custom script to run Django with our MongoDB config
    with open('run_django_temp.py', 'w') as f:
        f.write("""
import mongodb_config
import os
import django
from django.core.management import execute_from_command_line

if __name__ == "__main__":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
    django.setup()
    execute_from_command_line(['manage.py', 'runserver'])
""")
    
    # Start the Django server process using our custom script
    process = subprocess.Popen(
        ["python", "run_django_temp.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        universal_newlines=True,
        bufsize=1,
        env=env
    )
    
    # Start a thread to filter the output
    output_thread = threading.Thread(target=filter_output, args=(process,))
    output_thread.daemon = True
    output_thread.start()
    
    try:
        # Wait for the process to complete
        process.wait()
    except KeyboardInterrupt:
        print("\nStopping server...")
        process.terminate()
        process.wait()
        
        # Clean up temporary file
        if os.path.exists('run_django_temp.py'):
            os.remove('run_django_temp.py')
            
        print("Server stopped")