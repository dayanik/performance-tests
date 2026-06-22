from locust import User, between, task
from clients.grpc.gateway.users.client import (
    build_users_gateway_locust_grpc_client,
    UsersGatewayGRPCClient
)
from contracts.services.gateway.users.rpc_create_user_pb2 import \
    CreateUserResponse


class GetUserScenarioUser(User):
    wait_time = between(1, 3)
    client: UsersGatewayGRPCClient
    user_response: CreateUserResponse

    def on_start(self) -> None:
        self.client = build_users_gateway_locust_grpc_client(self.environment)
        self.user_response = self.client.create_user()

    @task
    def get_user(self):
        self.client.get_user(user_id=self.user_response.user.id)
