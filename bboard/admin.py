from django.contrib import admin
from .models import Bb, Profile, Task

admin.site.register(Bb)
admin.site.register(Profile)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    # Поля, которые отображаются в виде колонок таблицы
    list_display = ('title', 'is_completed', 'created_at')

    # Боковая панель для фильтрации задач (например, показать только "Выполненные")
    list_filter = ('is_completed', 'created_at')

    # Поисковая строка по названию и описанию
    search_fields = ('title', 'description')

    # Разрешаем изменять статус выполнения прямо из списка (без захода внутрь)
    list_editable = ('is_completed',)