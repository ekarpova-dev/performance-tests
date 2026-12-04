"""Создание пользователя со случайными данными и получение его по ID."""

from clients.http.gateway.users.client import build_users_gateway_http_client


def main() -> None:
    client = build_users_gateway_http_client()
    try:
        created = client.create_user()
        print("Create user response:", created)
        response = client.get_user(user_id=created.user.id)
        print("Get user response:", response)
    finally:
        client.client.close()


if __name__ == "__main__":
    main()
