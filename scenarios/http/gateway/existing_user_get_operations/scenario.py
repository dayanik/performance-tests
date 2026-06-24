import random

from locust import task, events
from locust.env import Environment

from clients.http.gateway.accounts.schema import GetAccountsResponseSchema
from clients.http.gateway.locust import GatewayHTTPTaskSet
from seeds.scenarios.existing_user_get_operations import ExistingUserGetOperationsSeedsScenario
from seeds.schema.result import SeedUserResult
from tools.locust.user import LocustBaseUser


@events.init.add_listener
def init(environment: Environment, **kwargs):
    seed = ExistingUserGetOperationsSeedsScenario()
    seed.build()
    environment.seeds = seed.load()


class GetOperationsTaskSet(GatewayHTTPTaskSet):
    seed_user: SeedUserResult

    def on_start(self):
        super().on_start()
        self.seed_user = self.user.environment.seeds.get_random_user()

    @task(weight=1)
    def get_accounts(self):
        self.accounts_gateway_client.get_accounts(
            user_id=self.seed_user.user_id
        )

    @task(weight=2)
    def get_operations(self):
        # получение account_id по случайному счету
        account_id = self.seed_user.credit_card_accounts[0].account_id
        self.operations_gateway_client.get_operations(
            account_id=account_id
        )

    @task(weight=2)
    def get_operations_summary(self):
        account_id = self.seed_user.credit_card_accounts[0].account_id
        self.operations_gateway_client.get_operations_summary(
            account_id=account_id
        )


class GetOperationsLocustUser(LocustBaseUser):
    tasks = [GetOperationsTaskSet]
