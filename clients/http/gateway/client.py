import logging

from httpx import Client
from clients.http.event_hooks.locust_event_hook import (
    locust_request_event_hook,
    locust_response_event_hook
)
from locust.env import Environment

from config import settings


def build_gateway_http_client() -> Client:
    return Client(
        timeout=settings.gateway_http_client.timeout,
        base_url=settings.gateway_http_client.client_url
    )


def build_gateway_locust_http_client(environment: Environment) -> Client:
    logging.getLogger('httpx').setLevel(logging.WARNING)
    
    return Client(
        timeout=settings.gateway_http_client.timeout,
        base_url=settings.gateway_http_client.client_url,
        event_hooks={
            'request': [locust_request_event_hook],
            'response': [locust_response_event_hook(environment)]
        }
    )
