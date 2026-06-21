from tools.fakers import fake
from locust import User, task, between
from clients.http.gateway.accounts.client import build_accounts_gateway_locust_http_client, AccountsGatewayHTTPClient
from clients.http.gateway.users.client import build_users_gateway_locust_http_client, UsersGatewayHTTPClient
from clients.http.gateway.accounts.schema import OpenDebitCardAccountResponseSchema
from clients.http.gateway.users.schema import CreateUserResponseSchema


class OpenDebitCardAccountScenarioUser(User):
    wait_time = between(1, 3)
    user_response: CreateUserResponseSchema
    user_client: UsersGatewayHTTPClient
    account_client: AccountsGatewayHTTPClient

    def on_start(self):
        self.user_client = build_users_gateway_locust_http_client(self.environment)
        self.user_response = self.user_client.create_user()
    
    @task
    def open_debit_card(self):
        self.account_client = build_accounts_gateway_locust_http_client(self.environment)
        self.account_client.open_debit_card_account(
            user_id=self.user_response.user.id
        )
