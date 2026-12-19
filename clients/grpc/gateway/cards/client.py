from grpc import Channel
from locust.env import Environment  # Импорт окружения Locust
from clients.grpc.client import GRPCClient
from clients.grpc.gateway.client import (
    build_gateway_grpc_client,
    build_gateway_locust_grpc_client  # Импорт билдера для нагрузочного тестирования
)
from contracts.services.gateway.cards.cards_gateway_service_pb2_grpc import CardsGatewayServiceStub
from contracts.services.gateway.cards.rpc_issue_virtual_card_pb2 import IssueVirtualCardRequest, IssueVirtualCardResponse
from contracts.services.gateway.cards.rpc_issue_physical_card_pb2 import IssuePhysicalCardRequest, IssuePhysicalCardResponse


class CardsGatewayGRPCClient(GRPCClient):
    """
    gRPC-клиент для взаимодействия с CardsGatewayService.
    Предоставляет прямые вызовы и обёртки для выпуска виртуальных и физических карт.
    """

    def __init__(self, channel: Channel) -> None:
        """
        Инициализация клиента с указанным gRPC-каналом.

        :param channel: gRPC-канал для подключения к CardsGatewayService через gateway.
        """
        super().__init__(channel)

        self.stub: CardsGatewayServiceStub = CardsGatewayServiceStub(channel)

    def issue_virtual_card_api(self, request: IssueVirtualCardRequest) -> IssueVirtualCardResponse:
        """
        Выпускает виртуальную карту через gRPC-метод IssueVirtualCard.

        :param request: gRPC-запрос с идентификаторами пользователя и счёта.
        :return: gRPC-ответ с данными выпущенной виртуальной карты.
        """
        return self.stub.IssueVirtualCard(request)

    def issue_physical_card_api(self, request: IssuePhysicalCardRequest) -> IssuePhysicalCardResponse:
        """
        Выпускает физическую карту через gRPC-метод IssuePhysicalCard.

        :param request: gRPC-запрос с идентификаторами пользователя и счёта.
        :return: gRPC-ответ с данными выпущенной физической карты.
        """
        return self.stub.IssuePhysicalCard(request)

    def issue_virtual_card(self, user_id: str, account_id: str) -> IssueVirtualCardResponse:
        """
        Формирует запрос на выпуск виртуальной карты и передаёт его в issue_virtual_card_api.

        :param user_id: Идентификатор пользователя.
        :param account_id: Идентификатор счёта для выпуска карты.
        :return: gRPC-ответ с данными выпущенной виртуальной карты.
        """
        request: IssueVirtualCardRequest = IssueVirtualCardRequest(user_id=user_id, account_id=account_id)
        return self.issue_virtual_card_api(request)

    def issue_physical_card(self, user_id: str, account_id: str) -> IssuePhysicalCardResponse:
        """
        Формирует запрос на выпуск физической карты и передаёт его в issue_physical_card_api.

        :param user_id: Идентификатор пользователя.
        :param account_id: Идентификатор счёта для выпуска карты.
        :return: gRPC-ответ с данными выпущенной физической карты.
        """
        request: IssuePhysicalCardRequest = IssuePhysicalCardRequest(
            user_id=user_id,
            account_id=account_id
        )
        return self.issue_physical_card_api(request)


def build_cards_gateway_grpc_client() -> CardsGatewayGRPCClient:
    """
    Создаёт CardsGatewayGRPCClient с каналом из build_gateway_grpc_client.

    :return: Инициализированный клиент для выпуска карт через grpc-gateway.
    """
    return CardsGatewayGRPCClient(channel=build_gateway_grpc_client())

# Новый билдер для нагрузочного тестирования
def build_cards_gateway_locust_grpc_client(environment: Environment) -> CardsGatewayGRPCClient:
    """
    Функция создаёт экземпляр CardsGatewayGRPCClient адаптированного под Locust.

    Клиент автоматически собирает метрики и передаёт их в Locust через хуки.
    Используется исключительно в нагрузочных тестах.

    :param environment: объект окружения Locust.
    :return: экземпляр CardsGatewayGRPCClient с хуками сбора метрик.
    """
    return CardsGatewayGRPCClient(channel=build_gateway_locust_grpc_client(environment))