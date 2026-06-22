from clients.grpc.gateway.accounts.client import AccountsGatewayGRPCClient
from clients.grpc.gateway.users.client import UsersGatewayGRPCClient
from contracts.services.gateway.users.rpc_create_user_pb2 import CreateUserResponse
from locust import User, task, between
from clients.grpc.gateway.accounts.client import build_accounts_gateway_locust_grpc_client
from clients.grpc.gateway.users.client import build_users_gateway_locust_grpc_client


class OpenDebitCardAccountScenarioUser(User):
    wait_time = between(1, 3)
    user_response: CreateUserResponse
    user_client: UsersGatewayGRPCClient
    account_client: AccountsGatewayGRPCClient

    def on_start(self):
        self.user_client = build_users_gateway_locust_grpc_client(self.environment)
        self.user_response = self.user_client.create_user()
    
    @task
    def open_debit_card(self):
        self.account_client = build_accounts_gateway_locust_grpc_client(self.environment)
        self.account_client.open_debit_card_account(
            user_id=self.user_response.user.id
        )
