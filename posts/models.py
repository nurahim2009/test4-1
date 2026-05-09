from django.db import migrations, models
from django.utils import timezone

class Task(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    description = models.TextField(blank=True, verbose_name="Описание")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    completed_at = models.DateTimeField(null=True, blank=True, verbose_name="Дата выполнения")
    is_completed = models.BooleanField(default=False, verbose_name="Выполнено")

    def __str__(self):
        return self.title

    # Доп. функционал: расчет времени выполнения
    def duration(self):
        if self.completed_at:
            delta = self.completed_at - self.created_at
            return delta
        return None