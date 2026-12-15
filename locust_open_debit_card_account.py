from locust import User, between, task

from clients.http.gateway.accounts.client import (
    AccountsGatewayHTTPClient,
    build_accounts_gateway_locust_http_client,
)
from clients.http.gateway.users.client import (
    UsersGatewayHTTPClient,
    build_users_gateway_locust_http_client,
)
from clients.http.gateway.users.schema import CreateUserResponseSchema


class OpenDebitCardAccountScenarioUser(User):
    host = "localhost"
    # Пауза между запросами для каждого виртуального пользователя (в секундах)
    wait_time = between(1, 3)

    users_gateway_client: UsersGatewayHTTPClient
    accounts_gateway_client: AccountsGatewayHTTPClient
    create_user_response: CreateUserResponseSchema

    def on_start(self) -> None:
        """
        Инициализируем API-клиенты с метриками Locust и создаём пользователя.
        """
        self.users_gateway_client = build_users_gateway_locust_http_client(self.environment)
        self.accounts_gateway_client = build_accounts_gateway_locust_http_client(self.environment)
        self.create_user_response = self.users_gateway_client.create_user()

    @task
    def open_debit_card_account(self) -> None:
        """
        Открываем дебетовый счёт для пользователя, созданного в on_start.
        """
        self.accounts_gateway_client.open_debit_card_account(
            user_id=self.create_user_response.user.id
        )

    def on_stop(self) -> None:
        """Закрываем HTTP-клиенты при остановке виртуального пользователя."""
        self.users_gateway_client.client.close()
        self.accounts_gateway_client.client.close()
