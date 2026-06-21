from locust import User, between, task
from clients.http.gateway.users.client import (
    build_users_gateway_locust_http_client,
    UsersGatewayHTTPClient
)
from clients.http.gateway.users.schema import CreateUserResponseSchema


class GetUserScenarioUser(User):
    wait_time = between(1, 3)
    client: UsersGatewayHTTPClient
    user_response: CreateUserResponseSchema

    def on_start(self) -> None:
        self.client = build_users_gateway_locust_http_client(self.environment)
        self.user_response = self.client.create_user()

    @task
    def get_user(self):
        self.client.get_user(user_id=self.user_response.user.id)
