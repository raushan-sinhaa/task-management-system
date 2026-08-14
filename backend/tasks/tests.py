from django.test import TestCase
from rest_framework.test import APIClient
from .models import Board, Column, Task

class TaskFlowTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.board = Board.objects.create(name="Test Board")
        self.todo = Column.objects.create(board=self.board, name="To Do", position=0)
        self.done = Column.objects.create(board=self.board, name="Done", position=1)

    def test_creating_task_without_title_fails(self):
        response = self.client.post(
            "/api/tasks/",
            {"title": "   ", "column": self.todo.id, "priority": "High"},
            format="json",
        )
        self.assertEqual(response.status_code, 400)

    def test_moving_task_updates_column(self):
        task = Task.objects.create(column=self.todo, title="Move me", priority="Medium")
        response = self.client.patch(
            f"/api/tasks/{task.id}/move/",
            {"column": self.done.id},
            format="json",
        )
        task.refresh_from_db()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(task.column_id, self.done.id)

    def test_task_count_query_returns_expected_rows(self):
        Task.objects.create(column=self.todo, title="First", priority="High")
        Task.objects.create(column=self.todo, title="Second", priority="Low")
        Task.objects.create(column=self.done, title="Third", priority="Medium")
        response = self.client.get(f"/api/boards/{self.board.id}/task-counts/")
        counts = {r["column_name"]: r["task_count"] for r in response.data}
        self.assertEqual(response.status_code, 200)
        self.assertEqual(counts["To Do"], 2)
        self.assertEqual(counts["Done"], 1)
