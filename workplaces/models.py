from django.db import models


class Workplace(models.Model):
    desk_number = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True, null=True)

    # Связь с Employee
    employee = models.OneToOneField(
        "employees.Employee",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="workplace",
    )

    def __str__(self):
        return f"Рабочее место №{self.desk_number}"
