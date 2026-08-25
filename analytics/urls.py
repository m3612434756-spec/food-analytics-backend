from django.urls import path

from analytics.views import OverviewAPIView, TimeSeriesAPIView

urlpatterns = [
    path("overview/", OverviewAPIView.as_view()),
    path("orders/timeseries/", TimeSeriesAPIView.as_view()),
]