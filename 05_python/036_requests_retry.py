# py: configure requests with retry logic using HTTPAdapter and Retry

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


def get_with_retry(url: str):
    # Configure retry strategy
    retry_strategy = Retry(
        total=3,                # total retry attempts
        backoff_factor=1,       # sleep between retries: 1s, 2s, 4s...
        status_forcelist=[429, 500, 502, 503, 504],  # retry on these codes
        allowed_methods=["GET"],  # only retry safe methods
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)
    session = requests.Session()
    session.mount("http://", adapter)
    session.mount("https://", adapter)

    response = session.get(url)
    response.raise_for_status()
    return response


def main():
    url = "https://httpbin.org/status/503"  # responds with 503
    try:
        print(f"Fetching {url} with retries...")
        resp = get_with_retry(url)
        print("Success:", resp.status_code)
    except requests.RequestException as e:
        print("Request failed after retries:", e)


if __name__ == "__main__":
    main()

