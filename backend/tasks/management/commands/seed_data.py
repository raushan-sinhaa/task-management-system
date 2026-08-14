from django.core.management.base import BaseCommand
from tasks.models import Board, Column, Task

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        board, _ = Board.objects.get_or_create(name="My Task Board")
        columns = []
        for position, name in enumerate(["To Do", "In Progress", "Done"]):
            column, _ = Column.objects.get_or_create(
                board=board, name=name, defaults={"position": position}
            )
            column.position = position
            column.save(update_fields=["position"])
            columns.append(column)

        if not Task.objects.filter(column__board=board).exists():
            Task.objects.create(column=columns[0], title="Plan the first task",
                                 description="Create a task and try moving it.", priority="High")
            Task.objects.create(column=columns[1], title="Test the API",
                                 description="Check create, edit and move operations.", priority="Medium")
            Task.objects.create(column=columns[2], title="Set up the project", priority="Low")

        self.stdout.write(self.style.SUCCESS("Sample data is ready."))
