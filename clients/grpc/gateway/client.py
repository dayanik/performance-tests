from grpc import ( 
    Channel, 
    insecure_channel, 
    intercept_channel, 
)
from clients.grpc.interceptors.locust_interceptor import LocustInterceptor
from locust.env import Environment


def build_gateway_grpc_client() -> Channel:
    return insecure_channel("localhost:9003")


def build_gateway_locust_grpc_client(environment: Environment) -> Channel:
    channel = insecure_channel("localhost:9003")
    locust_interceptor = LocustInterceptor(environment=environment)
    return intercept_channel(channel, locust_interceptor)
