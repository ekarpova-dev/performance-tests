"""Создание пользователя, дебетового счёта и операции пополнения через API-клиенты."""

from contextlib import ExitStack

from clients.grpc.gateway.accounts.client import (
    AccountsGatewayGRPCClient,
    build_accounts_gateway_grpc_client,
)
from clients.grpc.gateway.operations.client import (
    OperationsGatewayGRPCClient,
    build_operations_gateway_grpc_client,
)
from clients.grpc.gateway.users.client import (
    UsersGatewayGRPCClient,
    build_users_gateway_grpc_client,
)
from contracts.services.gateway.accounts.rpc_open_debit_card_account_pb2 import (
    OpenDebitCardAccountResponse,
)
from contracts.services.gateway.operations.rpc_make_top_up_operation_pb2 import (
    MakeTopUpOperationResponse,
)
from contracts.services.gateway.users.rpc_create_user_pb2 import CreateUserResponse


def main() -> None:
    """Создаёт пользователя и дебетовый счёт, выполняет пополнение и выводит ответы."""
    with ExitStack() as stack:
        users_client: UsersGatewayGRPCClient = build_users_gateway_grpc_client()
        stack.callback(users_client.channel.close)
        accounts_client: AccountsGatewayGRPCClient = build_accounts_gateway_grpc_client()
        stack.callback(accounts_client.channel.close)
        operations_client: OperationsGatewayGRPCClient = build_operations_gateway_grpc_client()
        stack.callback(operations_client.channel.close)

        # Создаём пользователя для открытия счёта.
        create_user_response: CreateUserResponse = users_client.create_user()
        print("Create user response:", create_user_response)

        # Передаём ID созданного пользователя для открытия дебетового счёта.
        open_debit_card_account_response: OpenDebitCardAccountResponse = (
            accounts_client.open_debit_card_account(user_id=create_user_response.user.id)
        )
        print("Open debit card account response:", open_debit_card_account_response)

        # Пополняем счёт с помощью первой карты из ответа; сумму и статус генерирует клиент.
        make_top_up_operation_response: MakeTopUpOperationResponse = (
            operations_client.make_top_up_operation(
                card_id=open_debit_card_account_response.account.cards[0].id,
                account_id=open_debit_card_account_response.account.id,
            )
        )
        print("Make top up operation response:", make_top_up_operation_response)


if __name__ == "__main__":
    main()
