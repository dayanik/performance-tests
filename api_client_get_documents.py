from clients.http.gateway.documents.client import build_documents_gateway_http_client
from clients.http.gateway.users.client import build_users_gateway_http_client
from clients.http.gateway.accounts.client import build_accounts_gateway_http_client


doc_client = build_documents_gateway_http_client()
user_client = build_users_gateway_http_client()
account_client = build_accounts_gateway_http_client()


user = user_client.create_user()
print('User:', user, sep='\n    ', end='\n\n')

credit_card = account_client.open_debit_card_account(user.user.id)
print('Credit card', credit_card, sep='\n    ', end='\n\n')

tariff_doc = doc_client.get_tariff_document(credit_card.account.id)
print('Tariff document', tariff_doc, sep='\n    ', end='\n\n')

contract_doc = doc_client.get_contract_document(credit_card.account.id)
print('Contract document', contract_doc, sep='\n    ', end='\n\n')
