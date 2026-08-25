from django.db.models import Count
from django.db.models.functions import TruncDate

from orders.models import Order


class OrderRepository:

    @staticmethod
    def status_summary(tenant):
        return (
            Order.objects
            .filter(tenant=tenant)
            .values("status")
            .annotate(total=Count("id"))
            .order_by("status")
        )

    @staticmethod
    def orders_timeseries(tenant, date_from, date_to):
        return (
            Order.objects
            .filter(
                tenant=tenant,
                created_at__date__gte=date_from,
                created_at__date__lte=date_to,
            )
            .annotate(day=TruncDate("created_at"))
            .values("day")
            .annotate(orders=Count("id"))
            .order_by("day")
        )