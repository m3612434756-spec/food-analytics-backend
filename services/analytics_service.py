from repositories.order_repository import OrderRepository


class AnalyticsService:

    @staticmethod
    def overview(tenant):
        return OrderRepository.status_summary(tenant)

    @staticmethod
    def timeseries(tenant, date_from, date_to):
        return OrderRepository.orders_timeseries(
            tenant,
            date_from,
            date_to,
        )