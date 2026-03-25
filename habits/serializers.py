from rest_framework import serializers
from .models import Habit, HabitLog
from datetime import date, timedelta

class HabitSerializer(serializers.ModelSerializer):
    streak = serializers.SerializerMethodField()
    class Meta:
        model = Habit
        fields = '__all__'
        read_only_fields = ['user']

    def get_streak(self, obj):
        logs = obj.logs.filter(completed=True).order_by('-date')

        streak = 0
        today = date.today()

        for log in logs:
            if log.date == today:
                streak += 1
                today -= timedelta(days=1)
            else:
                break

        return streak


class HabitLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = HabitLog
        fields = '__all__'

    def validate(self, data):
        habit = data['habit']
        date = data['date']

        if HabitLog.objects.filter(habit=habit, date=date).exists():
            raise serializers.ValidationError("Log already exists for this date")

        return data