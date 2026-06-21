from tools.fakers import fake
from locust import HttpUser, task, between


class OpenDebitCardAccountScenarioUser(HttpUser):
    wait_time = between(1, 3)
    user_data: dict

    def on_start(self):
        request = {
            "email": fake.email(),
            "lastName": fake.last_name(),
            "firstName": fake.first_name(),
            "middleName": fake.middle_name(),
            "phoneNumber": fake.phone_number()
        }
        self.user_data = self.client.post('/api/v1/users', json=request).json()
    
    @task
    def open_debit_card(self):
        self.client.post(
            '/api/v1/accounts/open-debit-card-account',
            json={'user_id': self.user_data['user']['id']}
        )
