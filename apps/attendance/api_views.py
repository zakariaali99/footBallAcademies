from datetime import date
from rest_framework import viewsets, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Attendance
from .serializers import AttendanceSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [permissions.IsAuthenticated]


class TodayAttendanceView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        queryset = Attendance.objects.filter(date=date.today())
        group = request.query_params.get('group')
        if group:
            queryset = queryset.filter(group_id=group)
        serializer = AttendanceSerializer(queryset, many=True)
        return Response(serializer.data)
