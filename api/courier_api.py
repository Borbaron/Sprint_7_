import requests
from url import Url

class CourierApiClient:
    def __init__(self):
        self.base_url = Url.BASE_URL

    def create_courier(self, courier_data):
        url = Url.COURIER_CREATE
        response = requests.post(url, data=courier_data)
        return response

    def login_courier(self, login_data):
        url = f"{self.base_url}/api/v1/courier/login"
        response = requests.post(url, data=login_data)
        return response

