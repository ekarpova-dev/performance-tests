"""Создание пользователя и открытие дебетового аккаунта через gRPC gateway."""

import grpc

from contracts.services.gateway.accounts.accounts_gateway_service_pb2_grpc import (
    AccountsGatewayServiceStub,
)
from contracts.services.gateway.accounts.rpc_open_debit_card_account_pb2 import (
    OpenDebitCardAccountRequest,
    OpenDebitCardAccountResponse,
)
from contracts.services.gateway.users.rpc_create_user_pb2 import (
    CreateUserRequest,
    CreateUserResponse,
)
from contracts.services.gateway.users.users_gateway_service_pb2_grpc import (
    UsersGatewayServiceStub,
)
from tools.fakers import fake


def main() -> None:
    # Оба клиента используют один канал к grpc-gateway; при выходе он закроется.
    with grpc.insecure_channel("localhost:9003") as channel:
        users_service: UsersGatewayServiceStub = UsersGatewayServiceStub(channel)
        accounts_service: AccountsGatewayServiceStub = AccountsGatewayServiceStub(channel)

        # Создаём пользователя со случайными тестовыми данными.
        create_user_request: CreateUserRequest = CreateUserRequest(
            email=fake.email(),
            last_name=fake.last_name(),
            first_name=fake.first_name(),
            middle_name=fake.middle_name(),
            phone_number=fake.phone_number(),
        )
        create_user_response: CreateUserResponse = users_service.CreateUser(
            create_user_request, timeout=30,
        )
        print("Create user response:", create_user_response)

        # Передаём ID созданного пользователя для открытия дебетового аккаунта.
        open_account_request: OpenDebitCardAccountRequest = OpenDebitCardAccountRequest(
            user_id=create_user_response.user.id,
        )
        open_account_response: OpenDebitCardAccountResponse = (
            accounts_service.OpenDebitCardAccount(open_account_request, timeout=30)
        )
        print("Open debit card account response:", open_account_response)


if __name__ == "__main__":
    main()
