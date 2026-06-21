import httpx
import time

# post user
user_payload = {
    "email": f"user-{str(time.time())[-6:]}@example.com",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string",
    "phoneNumber": "string"
}
user_response = httpx.post(
    'http://192.168.64.3:8003/api/v1/users',
    json=user_payload
)
if 200 <= user_response.status_code <= 299:
    user = user_response.json()
    user_id = user['user']['id']
else:
    print(user_response.json())
    exit()


# post credit card
card_payload = {
    "userId": user_id
}
card_response = httpx.post(
    'http://192.168.64.3:8003/api/v1/accounts/open-credit-card-account', 
    json=card_payload
)
if 200 <= card_response.status_code <= 299:
    card = card_response.json()
    account_id = card['account']['id']
    card_id = card['account']['cards'][0]['id']
else:
    print(card_response.json())
    exit()


# post make purchase
purchase_payload = {
    "status": "IN_PROGRESS",
    "amount": 77.99,
    "cardId": card_id,
    "accountId": account_id,
    "category": "taxi"
}

purchase_response = httpx.post(
    'http://192.168.64.3:8003/api/v1/operations/make-purchase-operation', 
    json=purchase_payload
)
if 200 <= purchase_response.status_code <= 299:
    purchase = purchase_response.json()
    operation_id = purchase['operation']['id']
else:
    print(purchase_response.json())
    exit()


# get reciept
reciept_response = httpx.get(
    f'http://192.168.64.3:8003/api/v1/operations/operation-receipt/{operation_id}',
    timeout=3
)

if 200 <= reciept_response.status_code <= 299:
    reciept = reciept_response.json()
    print(reciept)
else:
    print(reciept_response.status_code)
    print(reciept_response.json())
