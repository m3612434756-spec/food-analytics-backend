from rest_framework import serializers


class StatusSummarySerializer(serializers.Serializer):
    status = serializers.CharField()
    total = serializers.IntegerField()


class TimeSeriesSerializer(serializers.Serializer):
    day = serializers.DateField()
    orders = serializers.IntegerField()