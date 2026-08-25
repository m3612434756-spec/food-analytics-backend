from django.test import TestCase
from tenants.models import Tenant
from customers.models import Customer
from orders.models import Order


class AnalyticsTest(TestCase):

    def test_order_status_summary(self):

        tenant = Tenant.objects.create(name="Pizza")

        customer = Customer.objects.create(
            tenant=tenant,
            name="Ali"
        )

        Order.objects.create(
            tenant=tenant,
            customer=customer,
            status=Order.Status.DELIVERED
        )

        delivered = Order.objects.filter(
            tenant=tenant,
            status=Order.Status.DELIVERED
        ).count()

        self.assertEqual(delivered, 1)