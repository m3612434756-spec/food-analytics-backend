import os
import sys
from pathlib import Path
from uuid import uuid4

# ریشه پروژه را به PYTHONPATH اضافه می‌کنیم
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django
django.setup()

from tenants.models import Tenant
from customers.models import Customer
from orders.models import Order


# حذف داده‌های قبلی
Order.objects.all().delete()
Customer.objects.all().delete()
Tenant.objects.all().delete()


# Tenant ها
pizza = Tenant.objects.create(
    id=uuid4(),
    name="Pizza House",
)

burger = Tenant.objects.create(
    id=uuid4(),
    name="Burger City",
)


# مشتری‌ها
ali = Customer.objects.create(
    tenant=pizza,
    name="Ali",
)

sara = Customer.objects.create(
    tenant=burger,
    name="Sara",
)


# سفارش‌ها
Order.objects.create(
    tenant=pizza,
    customer=ali,
    status=Order.Status.DELIVERED,
)

Order.objects.create(
    tenant=pizza,
    customer=ali,
    status=Order.Status.PENDING,
)

Order.objects.create(
    tenant=burger,
    customer=sara,
    status=Order.Status.DELIVERED,
)


print("=" * 40)
print("Seed completed successfully!")
print("=" * 40)
print(f"Pizza UUID : {pizza.id}")
print(f"Burger UUID: {burger.id}")