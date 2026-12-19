from grpc import Channel
from locust.env import Environment

from clients.grpc.client import GRPCClient
from clients.grpc.gateway.client import (
    build_gateway_grpc_client,
    build_gateway_locust_grpc_client,
)
from contracts.services.gateway.operations.operations_gateway_service_pb2_grpc import (
    OperationsGatewayServiceStub,
)
from contracts.services.gateway.operations.rpc_get_operation_pb2 import (
    GetOperationRequest,
    GetOperationResponse,
)
from contracts.services.gateway.operations.rpc_get_operation_receipt_pb2 import (
    GetOperationReceiptRequest,
    GetOperationReceiptResponse,
)
from contracts.services.gateway.operations.rpc_get_operations_pb2 import (
    GetOperationsRequest,
    GetOperationsResponse,
)
from contracts.services.gateway.operations.rpc_get_operations_summary_pb2 import (
    GetOperationsSummaryRequest,
    GetOperationsSummaryResponse,
)
from contracts.services.gateway.operations.rpc_make_fee_operation_pb2 import (
    MakeFeeOperationRequest,
    MakeFeeOperationResponse,
)
from contracts.services.gateway.operations.rpc_make_top_up_operation_pb2 import (
    MakeTopUpOperationRequest,
    MakeTopUpOperationResponse,
)
from contracts.services.gateway.operations.rpc_make_cashback_operation_pb2 import (
    MakeCashbackOperationRequest,
    MakeCashbackOperationResponse,
)
from contracts.services.gateway.operations.rpc_make_transfer_operation_pb2 import (
    MakeTransferOperationRequest,
    MakeTransferOperationResponse,
)
from contracts.services.gateway.operations.rpc_make_purchase_operation_pb2 import (
    MakePurchaseOperationRequest,
    MakePurchaseOperationResponse,
)
from contracts.services.gateway.operations.rpc_make_bill_payment_operation_pb2 import (
    MakeBillPaymentOperationRequest,
    MakeBillPaymentOperationResponse,
)
from contracts.services.gateway.operations.rpc_make_cash_withdrawal_operation_pb2 import (
    MakeCashWithdrawalOperationRequest,
    MakeCashWithdrawalOperationResponse,
)
from contracts.services.operations.operation_pb2 import OperationStatus
from tools.fakers import fake


class OperationsGatewayGRPCClient(GRPCClient):
    """gRPC-клиент для получения операций, чеков, статистики и создания операций."""

    def __init__(self, channel: Channel) -> None:
        """
        Инициализирует клиент OperationsGatewayService.

        :param channel: Канал для обращения к сервису через grpc-gateway.
        """
        super().__init__(channel)
        self.stub: OperationsGatewayServiceStub = OperationsGatewayServiceStub(channel)

    def get_operation_api(
        self, request: GetOperationRequest,
    ) -> GetOperationResponse:
        """
        Получает данные операции через gRPC-метод GetOperation.

        :param request: Protobuf-модель GetOperationRequest с параметрами вызова.
        :return: Protobuf-модель GetOperationResponse с результатом вызова.
        """
        return self.stub.GetOperation(request)

    def get_operation_receipt_api(
        self, request: GetOperationReceiptRequest,
    ) -> GetOperationReceiptResponse:
        """
        Получает чек по операции через gRPC-метод GetOperationReceipt.

        :param request: Protobuf-модель GetOperationReceiptRequest с параметрами вызова.
        :return: Protobuf-модель GetOperationReceiptResponse с результатом вызова.
        """
        return self.stub.GetOperationReceipt(request)

    def get_operations_api(
        self, request: GetOperationsRequest,
    ) -> GetOperationsResponse:
        """
        Получает список операций счёта через gRPC-метод GetOperations.

        :param request: Protobuf-модель GetOperationsRequest с параметрами вызова.
        :return: Protobuf-модель GetOperationsResponse с результатом вызова.
        """
        return self.stub.GetOperations(request)

    def get_operations_summary_api(
        self, request: GetOperationsSummaryRequest,
    ) -> GetOperationsSummaryResponse:
        """
        Получает статистику операций счёта через gRPC-метод GetOperationsSummary.

        :param request: Protobuf-модель GetOperationsSummaryRequest с параметрами вызова.
        :return: Protobuf-модель GetOperationsSummaryResponse с результатом вызова.
        """
        return self.stub.GetOperationsSummary(request)

    def make_fee_operation_api(
        self, request: MakeFeeOperationRequest,
    ) -> MakeFeeOperationResponse:
        """
        Создаёт операцию комиссии через gRPC-метод MakeFeeOperation.

        :param request: Protobuf-модель MakeFeeOperationRequest с параметрами вызова.
        :return: Protobuf-модель MakeFeeOperationResponse с результатом вызова.
        """
        return self.stub.MakeFeeOperation(request)

    def make_top_up_operation_api(
        self, request: MakeTopUpOperationRequest,
    ) -> MakeTopUpOperationResponse:
        """
        Создаёт операцию пополнения счёта через gRPC-метод MakeTopUpOperation.

        :param request: Protobuf-модель MakeTopUpOperationRequest с параметрами вызова.
        :return: Protobuf-модель MakeTopUpOperationResponse с результатом вызова.
        """
        return self.stub.MakeTopUpOperation(request)

    def make_cashback_operation_api(
        self, request: MakeCashbackOperationRequest,
    ) -> MakeCashbackOperationResponse:
        """
        Создаёт операцию начисления кэшбэка через gRPC-метод MakeCashbackOperation.

        :param request: Protobuf-модель MakeCashbackOperationRequest с параметрами вызова.
        :return: Protobuf-модель MakeCashbackOperationResponse с результатом вызова.
        """
        return self.stub.MakeCashbackOperation(request)

    def make_transfer_operation_api(
        self, request: MakeTransferOperationRequest,
    ) -> MakeTransferOperationResponse:
        """
        Создаёт операцию перевода через gRPC-метод MakeTransferOperation.

        :param request: Protobuf-модель MakeTransferOperationRequest с параметрами вызова.
        :return: Protobuf-модель MakeTransferOperationResponse с результатом вызова.
        """
        return self.stub.MakeTransferOperation(request)

    def make_purchase_operation_api(
        self, request: MakePurchaseOperationRequest,
    ) -> MakePurchaseOperationResponse:
        """
        Создаёт операцию покупки через gRPC-метод MakePurchaseOperation.

        :param request: Protobuf-модель MakePurchaseOperationRequest с параметрами вызова.
        :return: Protobuf-модель MakePurchaseOperationResponse с результатом вызова.
        """
        return self.stub.MakePurchaseOperation(request)

    def make_bill_payment_operation_api(
        self, request: MakeBillPaymentOperationRequest,
    ) -> MakeBillPaymentOperationResponse:
        """
        Создаёт операцию оплаты по счёту через gRPC-метод MakeBillPaymentOperation.

        :param request: Protobuf-модель MakeBillPaymentOperationRequest с параметрами вызова.
        :return: Protobuf-модель MakeBillPaymentOperationResponse с результатом вызова.
        """
        return self.stub.MakeBillPaymentOperation(request)

    def make_cash_withdrawal_operation_api(
        self, request: MakeCashWithdrawalOperationRequest,
    ) -> MakeCashWithdrawalOperationResponse:
        """
        Создаёт операцию снятия наличных через gRPC-метод MakeCashWithdrawalOperation.

        :param request: Protobuf-модель MakeCashWithdrawalOperationRequest с параметрами вызова.
        :return: Protobuf-модель MakeCashWithdrawalOperationResponse с результатом вызова.
        """
        return self.stub.MakeCashWithdrawalOperation(request)

    def get_operation(self, operation_id: str) -> GetOperationResponse:
        """
        Получает данные операции, формируя запрос по идентификатору.

        :param operation_id: Идентификатор операции.
        :return: Protobuf-модель GetOperationResponse с результатом вызова.
        """
        request: GetOperationRequest = GetOperationRequest(id=operation_id)
        return self.get_operation_api(request)

    def get_operation_receipt(self, operation_id: str) -> GetOperationReceiptResponse:
        """
        Получает чек по операции, формируя запрос по идентификатору.

        :param operation_id: Идентификатор операции.
        :return: Protobuf-модель GetOperationReceiptResponse с результатом вызова.
        """
        request: GetOperationReceiptRequest = GetOperationReceiptRequest(operation_id=operation_id)
        return self.get_operation_receipt_api(request)

    def get_operations(self, account_id: str) -> GetOperationsResponse:
        """
        Получает список операций счёта, формируя запрос по идентификатору.

        :param account_id: Идентификатор счёта.
        :return: Protobuf-модель GetOperationsResponse с результатом вызова.
        """
        request: GetOperationsRequest = GetOperationsRequest(account_id=account_id)
        return self.get_operations_api(request)

    def get_operations_summary(self, account_id: str) -> GetOperationsSummaryResponse:
        """
        Получает статистику операций счёта, формируя запрос по идентификатору.

        :param account_id: Идентификатор счёта.
        :return: Protobuf-модель GetOperationsSummaryResponse с результатом вызова.
        """
        request: GetOperationsSummaryRequest = GetOperationsSummaryRequest(account_id=account_id)
        return self.get_operations_summary_api(request)

    def make_fee_operation(
        self, card_id: str, account_id: str,
    ) -> MakeFeeOperationResponse:
        """
        Создаёт операцию комиссии со случайными суммой и статусом.

        :param card_id: Идентификатор карты для операции.
        :param account_id: Идентификатор счёта для операции.
        :return: Protobuf-модель MakeFeeOperationResponse с созданной операцией.
        """
        request: MakeFeeOperationRequest = MakeFeeOperationRequest(
            status=fake.proto_enum(OperationStatus),
            amount=fake.amount(),
            card_id=card_id,
            account_id=account_id,
        )
        return self.make_fee_operation_api(request)

    def make_top_up_operation(
        self, card_id: str, account_id: str,
    ) -> MakeTopUpOperationResponse:
        """
        Создаёт операцию пополнения счёта со случайными суммой и статусом.

        :param card_id: Идентификатор карты для операции.
        :param account_id: Идентификатор счёта для операции.
        :return: Protobuf-модель MakeTopUpOperationResponse с созданной операцией.
        """
        request: MakeTopUpOperationRequest = MakeTopUpOperationRequest(
            status=fake.proto_enum(OperationStatus),
            amount=fake.amount(),
            card_id=card_id,
            account_id=account_id,
        )
        return self.make_top_up_operation_api(request)

    def make_cashback_operation(
        self, card_id: str, account_id: str,
    ) -> MakeCashbackOperationResponse:
        """
        Создаёт операцию начисления кэшбэка со случайными суммой и статусом.

        :param card_id: Идентификатор карты для операции.
        :param account_id: Идентификатор счёта для операции.
        :return: Protobuf-модель MakeCashbackOperationResponse с созданной операцией.
        """
        request: MakeCashbackOperationRequest = MakeCashbackOperationRequest(
            status=fake.proto_enum(OperationStatus),
            amount=fake.amount(),
            card_id=card_id,
            account_id=account_id,
        )
        return self.make_cashback_operation_api(request)

    def make_transfer_operation(
        self, card_id: str, account_id: str,
    ) -> MakeTransferOperationResponse:
        """
        Создаёт операцию перевода со случайными суммой и статусом.

        :param card_id: Идентификатор карты для операции.
        :param account_id: Идентификатор счёта для операции.
        :return: Protobuf-модель MakeTransferOperationResponse с созданной операцией.
        """
        request: MakeTransferOperationRequest = MakeTransferOperationRequest(
            status=fake.proto_enum(OperationStatus),
            amount=fake.amount(),
            card_id=card_id,
            account_id=account_id,
        )
        return self.make_transfer_operation_api(request)

    def make_purchase_operation(
        self, card_id: str, account_id: str,
    ) -> MakePurchaseOperationResponse:
        """
        Создаёт операцию покупки со случайными суммой и статусом и случайной категорией.

        :param card_id: Идентификатор карты для операции.
        :param account_id: Идентификатор счёта для операции.
        :return: Protobuf-модель MakePurchaseOperationResponse с созданной операцией.
        """
        request: MakePurchaseOperationRequest = MakePurchaseOperationRequest(
            status=fake.proto_enum(OperationStatus),
            amount=fake.amount(),
            card_id=card_id,
            account_id=account_id,
            category=fake.category(),
        )
        return self.make_purchase_operation_api(request)

    def make_bill_payment_operation(
        self, card_id: str, account_id: str,
    ) -> MakeBillPaymentOperationResponse:
        """
        Создаёт операцию оплаты по счёту со случайными суммой и статусом.

        :param card_id: Идентификатор карты для операции.
        :param account_id: Идентификатор счёта для операции.
        :return: Protobuf-модель MakeBillPaymentOperationResponse с созданной операцией.
        """
        request: MakeBillPaymentOperationRequest = MakeBillPaymentOperationRequest(
            status=fake.proto_enum(OperationStatus),
            amount=fake.amount(),
            card_id=card_id,
            account_id=account_id,
        )
        return self.make_bill_payment_operation_api(request)

    def make_cash_withdrawal_operation(
        self, card_id: str, account_id: str,
    ) -> MakeCashWithdrawalOperationResponse:
        """
        Создаёт операцию снятия наличных со случайными суммой и статусом.

        :param card_id: Идентификатор карты для операции.
        :param account_id: Идентификатор счёта для операции.
        :return: Protobuf-модель MakeCashWithdrawalOperationResponse с созданной операцией.
        """
        request: MakeCashWithdrawalOperationRequest = MakeCashWithdrawalOperationRequest(
            status=fake.proto_enum(OperationStatus),
            amount=fake.amount(),
            card_id=card_id,
            account_id=account_id,
        )
        return self.make_cash_withdrawal_operation_api(request)


def build_operations_gateway_grpc_client() -> OperationsGatewayGRPCClient:
    """
    Создаёт клиент операций с каналом из build_gateway_grpc_client.

    :return: Готовый OperationsGatewayGRPCClient для работы с grpc-gateway.
    """
    return OperationsGatewayGRPCClient(channel=build_gateway_grpc_client())


def build_operations_gateway_locust_grpc_client(environment: Environment) -> OperationsGatewayGRPCClient:
    """
    Создаёт клиент операций с gRPC-каналом для сбора метрик Locust.

    Канал настроен через build_gateway_locust_grpc_client и содержит
    LocustInterceptor, который передаёт метрики RPC-вызовов в Locust.

    :param environment: Окружение Locust, в которое передаются метрики вызовов.
    :return: Экземпляр OperationsGatewayGRPCClient с каналом для сбора метрик.
    """
    return OperationsGatewayGRPCClient(channel=build_gateway_locust_grpc_client(environment))
