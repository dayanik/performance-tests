from locust import task, events
from locust.env import Environment

from clients.grpc.gateway.locust import GatewayGRPCTaskSet
from seeds.scenarios.existing_user_issue_virtual_card import ExistingUserIssueVirtualCardSeedsScenario
from seeds.schema.result import SeedUserResult
from tools.locust.user import LocustBaseUser


@events.init.add_listener
def init(environment: Environment, **kwargs):
    seeds_scenario = ExistingUserIssueVirtualCardSeedsScenario()
    seeds_scenario.build()
    environment.seeds = seeds_scenario.load()


class IssueVirtualCardTaskSet(GatewayGRPCTaskSet):
    user_seed: SeedUserResult

    def on_start(self):
        super().on_start()
        self.user_seed = self.user.environment.seeds.get_random_user()
    
    @task(weight=2)
    def get_accounts(self):
        self.accounts_gateway_client.get_accounts(
            user_id=self.user_seed.user_id
        )
    
    @task(weight=1)
    def issue_virtual_card(self):
        self.cards_gateway_client.issue_virtual_card(
            user_id=self.user_seed.user_id,
            account_id=self.user_seed.debit_card_accounts[0].account_id
        )


class IssueVirtualCardUser(LocustBaseUser):
    tasks = [IssueVirtualCardTaskSet]
