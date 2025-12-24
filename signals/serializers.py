from rest_framework import serializers
from .models import OperationalSignal

class SignalSerializer(serializers.ModelSerializer):
    class Meta:
        model = OperationalSignal
        fields = "__all__"
