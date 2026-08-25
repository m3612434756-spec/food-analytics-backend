from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from analytics.serializers import (
    StatusSummarySerializer,
    TimeSeriesSerializer,
)
from analytics.utils import get_tenant_from_header
from services.analytics_service import AnalyticsService


class OverviewAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        tenant = get_tenant_from_header(request)

        data = AnalyticsService.overview(tenant)

        serializer = StatusSummarySerializer(data, many=True)

        return Response(serializer.data)


class TimeSeriesAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        tenant = get_tenant_from_header(request)

        date_from = request.query_params.get("from")
        date_to = request.query_params.get("to")

        data = AnalyticsService.timeseries(
            tenant,
            date_from,
            date_to,
        )

        serializer = TimeSeriesSerializer(data, many=True)

        return Response(serializer.data)