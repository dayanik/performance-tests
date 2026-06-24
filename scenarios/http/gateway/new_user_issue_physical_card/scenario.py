from locust import task

from clients.http.gateway.accounts.schema import OpenDebitCardAccountResponseSchema
from clients.http.gateway.locust import GatewayHTTPSequentialTaskSet
from clients.http.gateway.users.schema import CreateUserResponseSchema
from tools.locust.user import LocustBaseUser


class IssuePhysicalCardSequentialTaskSet(GatewayHTTPSequentialTaskSet):
    user_response: CreateUserResponseSchema
    debit_card_response: OpenDebitCardAccountResponseSchema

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
