from httpx import Client


def build_gateway_http_client() -> Client:
    """Создает HTTP-клиент для локального сервиса http-gateway."""
    return Client(base_url="http://localhost:8003")
