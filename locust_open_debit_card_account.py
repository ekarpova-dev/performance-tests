from locust import HttpUser, between, task

from tools.fakers import fake  # генератор случайных данных


class OpenDebitCardAccountScenarioUser(HttpUser):
    # Пауза между запросами для каждого виртуального пользователя (в секундах)
    wait_time = between(1, 3)

    # ID пользователя, для которого будем открывать дебетовые счета
    user_id: str

    def on_start(self) -> None:
        """
        Метод on_start вызывается один раз при запуске каждой сессии виртуального пользователя.
        Здесь мы создаем нового пользователя, отправляя POST-запрос к /api/v1/users.
        """
        request = {
            "email": fake.email(),
            "lastName": fake.last_name(),
            "firstName": fake.first_name(),
            "middleName": fake.middle_name(),
            "phoneNumber": fake.phone_number()
        }
        response = self.client.post("/api/v1/users", json=request)

        response.raise_for_status()
        self.user_id = response.json()["user"]["id"]

    @task
    def open_debit_card_account(self) -> None:
        """
        Открываем дебетовый счёт для пользователя, созданного в on_start.
        """
        self.client.post(
            "/api/v1/accounts/open-debit-card-account",
            json={"userId": self.user_id}
        )
