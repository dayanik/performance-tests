from locust.env import Environment

from clients.http.client import HTTPClient
from httpx import Response
from clients.http.gateway.client import (
    build_gateway_http_client,
    build_gateway_locust_http_client
)
from clients.http.gateway.cards.schema import (
    IssueVirtualCardRequestSchema,
    IssueVirtualCardResponseSchema,
    IssuePhysicalCardRequestSchema,
    IssuePhysicalCardResponseSchema
)
from tools.routes import APIRoutes


class CardsGatewayHTTPClient(HTTPClient):
    def issue_virtual_card_api(
            self,
            request: IssueVirtualCardRequestSchema
        ) -> Response:
        return self.post(
            f'{APIRoutes.CARDS}/issue-virtual-card',
            json=request.model_dump(by_alias=True)
        )

    def issue_physical_card_api(
            self,
            request: IssuePhysicalCardRequestSchema
        ) -> Response:
        return self.post(
            f'{APIRoutes.CARDS}/issue-physical-card',
            json=request.model_dump(by_alias=True)
        )
    
    def issue_virtual_card(
            self,
            user_id: str,
            account_id: str
        ) -> IssueVirtualCardResponseSchema:
        request = IssueVirtualCardRequestSchema(
            userId=user_id,
            accountId=account_id
        )
        response = self.issue_virtual_card_api(request)
        return IssueVirtualCardResponseSchema.model_validate_json(response.text)

    def issue_physical_card(
            self,
            user_id: str,
            account_id: str
        ) -> IssuePhysicalCardResponseSchema:
        request = IssuePhysicalCardRequestSchema(
            userId=user_id, 
            accountId=account_id
        )
        response = self.issue_physical_card_api(request)
        return IssuePhysicalCardResponseSchema.model_validate_json(response.text)


def build_cards_gateway_http_client() -> CardsGatewayHTTPClient:
    return CardsGatewayHTTPClient(client=build_gateway_http_client())


def build_cards_gateway_locust_http_client(
        environment: Environment
    ) -> CardsGatewayHTTPClient:
    return CardsGatewayHTTPClient(
        client=build_gateway_locust_http_client(environment)
    )
