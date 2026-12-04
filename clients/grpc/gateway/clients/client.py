"""Совместимость со старым путём импорта клиента счетов."""

from clients.grpc.gateway.accounts.client import (
    AccountsGatewayGRPCClient,
    build_accounts_gateway_grpc_client,
)

__all__ = ["AccountsGatewayGRPCClient", "build_accounts_gateway_grpc_client"]
