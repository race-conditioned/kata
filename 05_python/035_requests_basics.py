# py: perform basic http get and post requests with the requests library

import requests


def do_get():
    url = "https://httpbin.org/get"
    params = {"q": "python", "page": 1}
    response = requests.get(url, params=params)
    response.raise_for_status()
    print("GET status:", response.status_code)
    print("GET JSON:", response.json())


def do_post():
    url = "https://httpbin.org/post"
    data = {"username": "alice", "password": "secret"}
    response = requests.post(url, data=data)
    response.raise_for_status()
    print("POST status:", response.status_code)
    print("POST JSON:", response.json())


def main():
    do_get()
    print()
    do_post()


if __name__ == "__main__":
    main()

