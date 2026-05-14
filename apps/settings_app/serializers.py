from rest_framework import serializers
from .models import AcademySettings


class AcademySettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcademySettings
        fields = '__all__'
