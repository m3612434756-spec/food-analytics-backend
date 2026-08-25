from django.db.models import Count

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