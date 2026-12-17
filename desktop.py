
import os
import sys
import threading
import time
import urllib.request
import urllib.error

import webview

# Locate application files
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

os.chdir(BASE_DIR)

# Configure Django BEFORE importing its application
os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'breast_cancer.settings'
)

from django.core.wsgi import get_wsgi_application
from waitress import serve

# Initialize Django
application = get_wsgi_application()


# Start Waitress server
def start_django():
    serve(
        application,
        host='127.0.0.1',
        port=8000
    )


# Wait until the server is ready
def wait_for_server():
    url = 'http://127.0.0.1:8000/'

    for attempt in range(30):
        try:
            with urllib.request.urlopen(url, timeout=1):
                return True

        except (urllib.error.URLError, TimeoutError):
            time.sleep(1)

    return False


# Launch desktop application
def main():
    server_thread = threading.Thread(
        target=start_django,
        daemon=True
    )

    server_thread.start()

    print('Starting BreastCare Analytics...')

    if wait_for_server():

        print('Django server is ready.')

        webview.create_window(
            'BreastCare Analytics',
            'http://127.0.0.1:8000/',
            width=1350,
            height=850,
            min_size=(1000, 650),
            background_color='#f4f6f9'
        )

        webview.start()

    else:
        print('Could not start the Django server.')


if __name__ == '__main__':
    main()
