from uuid import uuid4

from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from customers.models import Customer
from orders.models import Order
from tenants.models import Tenant


class AnalyticsAPITest(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="admin",
            password="Admin@2026",
        )

        refresh = RefreshToken.for_user(self.user)

        self.token = str(refresh.access_token)

        self.tenant = Tenant.objects.create(
            id=uuid4(),
            name="Pizza House",
        )

        customer = Customer.objects.create(
            tenant=self.tenant,
            name="Ali",
        )

        Order.objects.create(
            tenant=self.tenant,
            customer=customer,
            status=Order.Status.DELIVERED,
        )

    def test_requires_jwt(self):

        response = self.client.get("/analytics/overview/")

        self.assertEqual(response.status_code, 401)

    def test_requires_tenant_header(self):

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.token}"
        )

        response = self.client.get("/analytics/overview/")

        self.assertEqual(response.status_code, 400)

    def test_overview_success(self):

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.token}",
            HTTP_X_TENANT_ID=str(self.tenant.id),
        )

        response = self.client.get("/analytics/overview/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data[0]["total"], 1)