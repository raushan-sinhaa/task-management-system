from django.db import models

class Board(models.Model):
    name = models.CharField(max_length=100)

class Column(models.Model):
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name="columns")
    name = models.CharField(max_length=100)
    position = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["position", "id"]

class Task(models.Model):
    PRIORITIES = [("Low", "Low"), ("Medium", "Medium"), ("High", "High")]
    column = models.ForeignKey(Column, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    priority = models.CharField(max_length=10, choices=PRIORITIES, default="Medium")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-created_at"]
