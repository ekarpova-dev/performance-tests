"""Сценарий получения документов тарифа и контракта по кредитному счету."""

import time
from contextlib import ExitStack
from typing import Callable, TypeVar

import grpc

from clients.grpc.gateway.accounts.client import (
    AccountsGatewayGRPCClient,
    build_accounts_gateway_grpc_client,
)
from clients.grpc.gateway.documents.client import (
    DocumentsGatewayGRPCClient,
    build_documents_gateway_grpc_client,
)
from clients.grpc.gateway.users.client import (
    UsersGatewayGRPCClient,
    build_users_gateway_grpc_client,
)
from contracts.services.gateway.accounts.rpc_open_credit_card_account_pb2 import (
    OpenCreditCardAccountResponse,
)
from contracts.services.gateway.documents.rpc_get_contract_document_pb2 import (
    GetContractDocumentResponse,
)
from contracts.services.gateway.documents.rpc_get_tariff_document_pb2 import (
    GetTariffDocumentResponse,
)
from contracts.services.gateway.users.rpc_create_user_pb2 import CreateUserResponse


DocumentResponse = TypeVar(
    "DocumentResponse", GetTariffDocumentResponse, GetContractDocumentResponse,
)


def wait_for_document(
    get_document: Callable[..., DocumentResponse], account_id: str,
) -> DocumentResponse:
    """
    Получает документ, повторяя запрос при временном отсутствии файла в хранилище.

    :param get_document: Метод клиента для получения тарифа или контракта.
    :param account_id: Идентификатор счёта, для которого нужен документ.
    :return: Protobuf-ответ с документом.
    :raises grpc.RpcError: Если файл не появился за 16 попыток или возникла другая ошибка.
    """
    for attempt in range(16):
        try:
            return get_document(account_id=account_id)
        except grpc.RpcError as error:
            missing_document = (
                error.code() == grpc.StatusCode.INTERNAL
                and "NoSuchKey" in (error.details() or "")
            )
            if not missing_document or attempt == 15:
                raise
            time.sleep(2)


def main() -> None:
    """Создаёт пользователя и кредитный счёт, получает и выводит оба документа."""
    with ExitStack() as stack:
        users_gateway_client: UsersGatewayGRPCClient = build_users_gateway_grpc_client()
        stack.callback(users_gateway_client.channel.close)
        accounts_gateway_client: AccountsGatewayGRPCClient = build_accounts_gateway_grpc_client()
        stack.callback(accounts_gateway_client.channel.close)
        documents_gateway_client: DocumentsGatewayGRPCClient = build_documents_gateway_grpc_client()
        stack.callback(documents_gateway_client.channel.close)

        # Создаём пользователя и передаём его ID для открытия кредитного счёта.
        create_user_response: CreateUserResponse = users_gateway_client.create_user()
        print("Create user response:", create_user_response)

        open_credit_card_account_response: OpenCreditCardAccountResponse = (
            accounts_gateway_client.open_credit_card_account(user_id=create_user_response.user.id)
        )
        print("Open credit card account response:", open_credit_card_account_response)

        account_id: str = open_credit_card_account_response.account.id

        # Ожидаем появления файлов тарифа и контракта для созданного счёта.
        get_tariff_document_response: GetTariffDocumentResponse = (
            wait_for_document(documents_gateway_client.get_tariff_document, account_id)
        )
        print("Get tariff document response:", get_tariff_document_response)

        get_contract_document_response: GetContractDocumentResponse = (
            wait_for_document(documents_gateway_client.get_contract_document, account_id)
        )
        print("Get contract document response:", get_contract_document_response)


if __name__ == "__main__":
    main()
