from django.urls import path

from analytics.views import OverviewAPIView

urlpatterns = [
    path("overview/", OverviewAPIView.as_view()),
]