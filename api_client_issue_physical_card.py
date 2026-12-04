"""Создание пользователя, открытие счета и выпуск физической карты."""

from contextlib import ExitStack

from clients.http.gateway.accounts.client import build_accounts_gateway_http_client
from clients.http.gateway.cards.client import build_cards_gateway_http_client
from clients.http.gateway.users.client import build_users_gateway_http_client


def main() -> None:
    with ExitStack() as stack:
        users_client = build_users_gateway_http_client()
        stack.enter_context(users_client.client)
        accounts_client = build_accounts_gateway_http_client()
        stack.enter_context(accounts_client.client)
        cards_client = build_cards_gateway_http_client()
        stack.enter_context(cards_client.client)

        created = users_client.create_user()
        print("Create user response:", created)
        opened = accounts_client.open_debit_card_account(user_id=created.user.id)
        print("Open debit card account response:", opened)
        response = cards_client.issue_physical_card(
            user_id=created.user.id,
            account_id=opened.account.id,
        )
        print("Issue physical card response:", response)


if __name__ == "__main__":
    main()
