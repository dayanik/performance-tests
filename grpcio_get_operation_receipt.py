import grpc

from contracts.services.gateway.accounts.accounts_gateway_service_pb2_grpc import AccountsGatewayServiceStub
from contracts.services.gateway.accounts.rpc_open_debit_card_account_pb2 import (
    OpenDebitCardAccountRequest,
    OpenDebitCardAccountResponse
)
from contracts.services.gateway.operations.operations_gateway_service_pb2_grpc import OperationsGatewayServiceStub
from contracts.services.gateway.operations.rpc_make_top_up_operation_pb2 import (
    MakeTopUpOperationRequest,
    MakeTopUpOperationResponse
)
from contracts.services.gateway.operations.rpc_get_operation_receipt_pb2 import (
    GetOperationReceiptRequest,
    GetOperationReceiptResponse
)
from contracts.services.gateway.users.rpc_create_user_pb2 import CreateUserRequest, CreateUserResponse
from contracts.services.gateway.users.users_gateway_service_pb2_grpc import UsersGatewayServiceStub

from contracts.services.operations.operation_pb2 import OperationStatus

from tools.fakers import fake


channel = grpc.insecure_channel("192.168.64.3:9003")

# Инициализируем stubs (gRPC-клиенты)
users_gateway_service = UsersGatewayServiceStub(channel)
accounts_gateway_service = AccountsGatewayServiceStub(channel)
operations_gateway_service = OperationsGatewayServiceStub(channel)

# 1. Создаём нового пользователя
create_user_request = CreateUserRequest(
    email=fake.email(),
    last_name=fake.last_name(),
    first_name=fake.first_name(),
    middle_name=fake.middle_name(),
    phone_number=fake.phone_number()
)
create_user_response: CreateUserResponse = users_gateway_service.CreateUser(create_user_request)
print('Create user response:', create_user_response)

# 2. Открываем дебетовый счет
debit_card_request = OpenDebitCardAccountRequest(user_id=create_user_response.user.id)
debit_card_response: OpenDebitCardAccountResponse = accounts_gateway_service.OpenDebitCardAccount(debit_card_request)
print('Open debit card response:', debit_card_response)

# 3. Пополняем счет
to_up_operation_request = MakeTopUpOperationRequest(
    status=OperationStatus.OPERATION_STATUS_IN_PROGRESS,
    amount=fake.amount(),
    card_id=debit_card_response.account.cards[0].id,
    account_id=debit_card_response.account.id
)
to_up_operation_response: MakeTopUpOperationResponse = operations_gateway_service.MakeTopUpOperation(to_up_operation_request)
print('To up operation response:', to_up_operation_response)

# 4. Получение чека
reciept_request = GetOperationReceiptRequest(
    operation_id=to_up_operation_response.operation.id
)
reciept_response: GetOperationReceiptResponse = operations_gateway_service.GetOperationReceipt(reciept_request)
print('Get reciept response', reciept_response)
