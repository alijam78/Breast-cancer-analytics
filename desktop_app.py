
import os
import sys
import threading
import time
import urllib.request
import urllib.error

import webview
import django

from django.core.management import call_command


# Locate application files
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Set the working directory
os.chdir(BASE_DIR)

# Configure Django
os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'breast_cancer.settings'
)

django.setup()


# Start Django server
def start_django():
    call_command(
        'runserver',
        '127.0.0.1:8000',
        use_reloader=False,
        verbosity=1
    )


# Check whether Django server is ready
def wait_for_server():
    url = 'http://127.0.0.1:8000/'

    for attempt in range(30):
        try:
            urllib.request.urlopen(url, timeout=1)
            return True

        except (urllib.error.URLError, TimeoutError):
            time.sleep(1)

    return False


# Launch desktop application
if __name__ == '__main__':

    server_thread = threading.Thread(
        target=start_django,
        daemon=True
    )

    server_thread.start()

    print("Starting Breast Cancer Analytics...")

    if wait_for_server():

        print("Django server is ready.")

        webview.create_window(
            'Breast Cancer Predictive Analytics System',
            'http://127.0.0.1:8000/',
            width=1200,
            height=800,
            min_size=(900, 600)
        )

        webview.start()

    else:
        print("Could not start the Django server.")
        input("Press Enter to close...")
