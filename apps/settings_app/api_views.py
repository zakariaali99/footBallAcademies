from rest_framework import permissions
from rest_framework.generics import RetrieveUpdateAPIView
from .models import AcademySettings
from .serializers import AcademySettingsSerializer


class AcademySettingsView(RetrieveUpdateAPIView):
    queryset = AcademySettings.objects.all()
    serializer_class = AcademySettingsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return AcademySettings.get_settings()
