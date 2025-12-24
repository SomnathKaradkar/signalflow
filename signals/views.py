from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import OperationalSignal
from .serializers import SignalSerializer
from .utils import classify_signal

def home(request):
    return render(request, "signals/index.html")


class SignalAPI(APIView):
    def get(self, request):
        signals = OperationalSignal.objects.order_by("-created_at")
        return Response(SignalSerializer(signals, many=True).data)

    def post(self, request):
        text = request.data.get("text", "")
        category, domain, severity, keywords = classify_signal(text)

        s = OperationalSignal.objects.create(
            raw_text=text,
            category=category,
            domain=domain,
            severity=severity,
            keywords=keywords
        )

        return Response(SignalSerializer(s).data)
