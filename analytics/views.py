from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from analytics.serializers import StatusSummarySerializer
from services.analytics_service import AnalyticsService
from tenants.models import Tenant


class OverviewAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        tenant = Tenant.objects.first()

        data = AnalyticsService.overview(tenant)

        serializer = StatusSummarySerializer(data, many=True)

        return Response(serializer.data)
