from django.db import connection
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Board, Column, Task
from .serializers import BoardSerializer, TaskSerializer

@api_view(["GET"])
def board_detail(request, board_id):
    try:
        board = Board.objects.get(id=board_id)
    except Board.DoesNotExist:
        return Response({"error": "Board not found."}, status=404)
    return Response(BoardSerializer(board).data)

@api_view(["POST"])
def create_task(request):
    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=400)

@api_view(["PATCH", "PUT"])
def update_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return Response({"error": "Task not found."}, status=404)
    serializer = TaskSerializer(task, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

@api_view(["DELETE"])
def delete_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return Response({"error": "Task not found."}, status=404)
    task.delete()
    return Response(status=204)

@api_view(["PATCH"])
def move_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id)
        column = Column.objects.get(id=request.data.get("column"))
    except Task.DoesNotExist:
        return Response({"error": "Task not found."}, status=404)
    except Column.DoesNotExist:
        return Response({"error": "Column not found."}, status=404)
    if column.board_id != task.column.board_id:
        return Response({"error": "Task must stay on the same board."}, status=400)
    task.column = column
    task.save(update_fields=["column"])
    return Response(TaskSerializer(task).data)

@api_view(["GET"])
def tasks_by_priority(request):
    priority = request.GET.get("priority")
    if priority not in dict(Task.PRIORITIES):
        return Response({"error": "Use Low, Medium or High."}, status=400)
    tasks = Task.objects.filter(priority=priority).order_by("-created_at")
    return Response(TaskSerializer(tasks, many=True).data)

@api_view(["GET"])
def task_count_by_column(request, board_id):
    sql = """
        SELECT c.id, c.name, COUNT(t.id) AS task_count
        FROM tasks_column c
        LEFT JOIN tasks_task t ON t.column_id = c.id
        WHERE c.board_id = %s
        GROUP BY c.id, c.name
        ORDER BY c.position, c.id
    """
    with connection.cursor() as cursor:
        cursor.execute(sql, [board_id])
        rows = cursor.fetchall()
    return Response([{"column_id": r[0], "column_name": r[1], "task_count": r[2]} for r in rows])
