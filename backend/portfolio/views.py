from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.throttling import AnonRateThrottle
from .models import SiteProfile, Project, ContactMessage
from .serializers import SiteProfileSerializer, ProjectSerializer, ContactMessageSerializer


class SiteProfileView(APIView):
    throttle_classes = []

    def get(self, request):
        profile = SiteProfile.objects.first()
        if not profile:
            return Response({})
        return Response(SiteProfileSerializer(profile, context={"request": request}).data)


class ProjectList(generics.ListAPIView):
    serializer_class = ProjectSerializer
    queryset = Project.objects.filter(published=True).order_by("display_order", "-created_at")


class ContactSubmit(generics.CreateAPIView):
    serializer_class = ContactMessageSerializer
    queryset = ContactMessage.objects.all()
    throttle_classes = [AnonRateThrottle]
