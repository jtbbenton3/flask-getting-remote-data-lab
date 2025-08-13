import requests
import json

class GetRequester:
    def __init__(self, url):
        self.url = url

    def get_response_body(self):
        resp = requests.get(self.url, headers={"User-Agent": "python-requests"})
        resp.raise_for_status()
        return resp.content  # bytes

    def load_json(self):
        return json.loads(self.get_response_body())