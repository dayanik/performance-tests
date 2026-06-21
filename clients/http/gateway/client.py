import logging

from httpx import Client
from clients.http.event_hooks.locust_event_hook import (
    locust_request_event_hook,
    locust_response_event_hook
)
from locust.env import Environment


def build_gateway_http_client() -> Client:
    return Client(timeout=100, base_url='http://192.168.64.3:8003')


def build_gateway_locust_http_client(environment: Environment) -> Client:
    logging.getLogger('httpx').setLevel(logging.WARNING)
    
    return Client(
        timeout=100,
        base_url='http://localhost:8003',
        event_hooks={
            'request': [locust_request_event_hook],
            'response': [locust_response_event_hook(environment)]
        }
    )
