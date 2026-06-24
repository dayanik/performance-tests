from locust import task

from clients.grpc.gateway.locust import GatewayGRPCSequentialTaskSet
from contracts.services.gateway.accounts.rpc_open_debit_card_account_pb2 import OpenDebitCardAccountResponse
from contracts.services.gateway.users.rpc_create_user_pb2 import CreateUserResponse
from tools.locust.user import LocustBaseUser


class IssuePhysicalCardSequentialTaskSet(GatewayGRPCSequentialTaskSet):
    user_response: CreateUserResponse
    debit_card_response: OpenDebitCardAccountResponse

    @task
    def create_user(self):
        self.user_response = self.users_gateway_client.create_user()
    
    @task
    def open_debit_card_account(self):
        self.debit_card_response = self.accounts_gateway_client.open_debit_card_account(
            user_id=self.user_response.user.id
        )
    
    @task
    def issue_physical_card(self):
        self.cards_gateway_client.issue_physical_card(
            user_id=self.user_response.user.id,
            account_id=self.debit_card_response.account.id
        )


class IssuePhysicalCardScenarioUser(LocustBaseUser):
    tasks = [IssuePhysicalCardSequentialTaskSet]
