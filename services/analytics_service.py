from repositories.order_repository import OrderRepository


class AnalyticsService:

    @staticmethod
    def overview(tenant):
        return OrderRepository.status_summary(tenant)