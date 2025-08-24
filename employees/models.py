from ckeditor.fields import RichTextField
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    GENDER_CHOICES = (("M", "Мужской"), ("F", "Женский"), ("O", "Другой"))
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default="O")
    patronymic = models.CharField(
        max_length=100, blank=True, null=True
    )  # Отчество (если есть)

    # навыки
    skills = models.ManyToManyField(
        "Skill", through="EmployeeSkillLevel", related_name="employees"
    )
    description = RichTextField(blank=True, null=True)  # Используем WYSIWYG-редактор

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} {self.patronymic or ''}"


class Skill(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class EmployeeSkillLevel(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    level = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)], default=1
    )

    class Meta:
        unique_together = ("employee", "skill")

    def __str__(self):
        return f"{self.employee} - {self.skill} ({self.level})"
