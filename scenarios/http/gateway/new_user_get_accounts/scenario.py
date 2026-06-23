from locust import task
from clients.http.gateway.accounts.schema import OpenDepositAccountResponseSchema
from clients.http.gateway.locust import GatewayHTTPTaskSet
from clients.http.gateway.users.schema import CreateUserResponseSchema
from tools.locust.user import LocustBaseUser


class GetAccountsTaskSet(GatewayHTTPTaskSet):
    user_response: CreateUserResponseSchema | None = None
    open_deposit_response: OpenDepositAccountResponseSchema

    @task(2)
    def create_user(self):
        self.user_response = self.users_gateway_client.create_user()
    
    @task(2)
    def open_deposit_account(self):
        if not self.user_response:
            return
        response = self.accounts_gateway_client.open_deposit_account(
            user_id=self.user_response.user.id
        )
        self.open_deposit_response = response
    
    @task(6)
    def get_accounts(self):
        if not self.user_response:
            return
        self.accounts_gateway_client.get_accounts(
            user_id=self.user_response.user.id
        )


class GetAccountsScenarioUser(LocustBaseUser):
    tasks = [GetAccountsTaskSet]
