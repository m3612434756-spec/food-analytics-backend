from rest_framework import serializers


class StatusSummarySerializer(serializers.Serializer):
    status = serializers.CharField()
    total = serializers.IntegerField()