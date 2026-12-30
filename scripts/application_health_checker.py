
import ssl
import certifi
import urllib.request
import sys
import time
from datetime import datetime

LOG_FILE = "application_health.log"
TIMEOUT = 5


def check_application(url):
    start_time = time.time()

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "ApplicationHealthChecker"}
        )

        context = ssl.create_default_context(
            cafile=certifi.where()
        )

        with urllib.request.urlopen(
            request,
            timeout=TIMEOUT,
            context=context
        ) as response:
            status_code = response.status

        response_time = round(time.time() - start_time, 2)
        result = "UP" if 200 <= status_code < 400 else "DOWN"

        message = (
            f"{datetime.now()} | {url} | "
            f"HTTP Status: {status_code} | "
            f"Response Time: {response_time}s | {result}"
        )

    except Exception as error:
        result = "DOWN"
        message = (
            f"{datetime.now()} | {url} | "
            f"DOWN | Error: {error}"
        )

    print(message)

    with open(LOG_FILE, "a") as log:
        log.write(message + "\n")

    return result


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python application_health_checker.py <URL>")
        sys.exit(1)

    url = sys.argv[1]

    if not url.startswith(("http://", "https://")):
        print("Please provide a valid HTTP or HTTPS URL.")
        sys.exit(1)

    status = check_application(url)
    sys.exit(0 if status == "UP" else 1)
