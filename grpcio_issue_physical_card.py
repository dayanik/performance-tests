import grpc

from contracts.services.gateway.users.rpc_create_user_pb2 import (
    CreateUserRequest,
    CreateUserResponse
)
from contracts.services.gateway.accounts.rpc_open_credit_card_account_pb2 import (
    OpenCreditCardAccountRequest,
    OpenCreditCardAccountResponse
)
from contracts.services.gateway.cards.rpc_issue_physical_card_pb2 import (
    IssuePhysicalCardRequest,
    IssuePhysicalCardResponse
)
from contracts.services.gateway.users.users_gateway_service_pb2_grpc import (
    UsersGatewayServiceStub
)
from contracts.services.gateway.accounts.accounts_gateway_service_pb2_grpc import (
    AccountsGatewayServiceStub
)
from contracts.services.gateway.cards.cards_gateway_service_pb2_grpc import (
    CardsGatewayServiceStub
)

from tools.fakers import fake


channel = grpc.insecure_channel('192.168.64.3:9003')

users_gateway_service = UsersGatewayServiceStub(channel=channel)
accounts_gateway_service = AccountsGatewayServiceStub(channel=channel)
cards_gateway_service = CardsGatewayServiceStub(channel=channel)

user_request = CreateUserRequest(
    email=fake.email(),
    first_name=fake.first_name(),
    last_name=fake.last_name(),
    middle_name=fake.middle_name(),
    phone_number=fake.phone_number()
)
user_response: CreateUserResponse = \
    users_gateway_service.CreateUser(user_request)

credit_card_request = OpenCreditCardAccountRequest(
    user_id=user_response.user.id
)
credit_card_response: OpenCreditCardAccountResponse = \
    accounts_gateway_service.OpenCreditCardAccount(credit_card_request)

card_request = IssuePhysicalCardRequest(
    user_id=user_response.user.id,
    account_id=credit_card_response.account.id
)
card_response: IssuePhysicalCardResponse = \
    cards_gateway_service.IssuePhysicalCard(card_request)

print(card_response)
