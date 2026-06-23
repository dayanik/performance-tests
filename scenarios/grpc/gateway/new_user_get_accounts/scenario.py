from locust import task
from clients.grpc.gateway.locust import GatewayGRPCTaskSet
from contracts.services.gateway.accounts.rpc_open_deposit_account_pb2 import OpenDepositAccountResponse
from contracts.services.gateway.users.rpc_create_user_pb2 import CreateUserResponse
from tools.locust.user import LocustBaseUser


class GetAccountsTaskSet(GatewayGRPCTaskSet):
    user_response: CreateUserResponse | None = None
    open_deposit_response: OpenDepositAccountResponse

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
