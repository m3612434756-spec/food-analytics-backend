from rest_framework.exceptions import ValidationError

from tenants.models import Tenant


def get_tenant_from_header(request):
    tenant_id = request.headers.get("X-Tenant-Id")

    if tenant_id is None:
        raise ValidationError(
            {"detail": "X-Tenant-Id header is required."}
        )

    try:
        return Tenant.objects.get(id=tenant_id)

    except Tenant.DoesNotExist:
        raise ValidationError(
            {"detail": "Invalid tenant."}
        )