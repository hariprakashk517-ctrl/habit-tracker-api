from rest_framework import viewsets
from .models import Habit, HabitLog
from .serializers import HabitSerializer, HabitLogSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from datetime import date

class HabitViewSet(viewsets.ModelViewSet):
    serializer_class = HabitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'], url_path='complete')
    def complete(self, request, pk=None):
        habit = self.get_object()

        log, created = HabitLog.objects.get_or_create(
            habit=habit,
            date=date.today()
        )

        log.completed = True
        log.save()

        return Response({
            "message": "Habit marked as completed for today"
        })


class HabitLogViewSet(viewsets.ModelViewSet):
    serializer_class = HabitLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = HabitLog.objects.filter(habit__user=self.request.user)

        habit_id = self.request.query_params.get('habit')

        if habit_id:
            queryset = queryset.filter(habit_id=habit_id)
            
        return queryset