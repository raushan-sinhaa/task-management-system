from rest_framework import serializers
from .models import Board, Column, Task

class TaskSerializer(serializers.ModelSerializer):
    column_name = serializers.CharField(source="column.name", read_only=True)
    class Meta:
        model = Task
        fields = ["id", "title", "description", "priority", "created_at", "column", "column_name"]
    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError("Title is required.")
        return value.strip()

class ColumnSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)
    class Meta:
        model = Column
        fields = ["id", "name", "position", "tasks"]

class BoardSerializer(serializers.ModelSerializer):
    columns = ColumnSerializer(many=True, read_only=True)
    class Meta:
        model = Board
        fields = ["id", "name", "columns"]
