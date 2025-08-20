from django.contrib import admin

from todo.models import Tag, Task

@admin.register(Task)
class BookAdmin(admin.ModelAdmin):
    list_display = ["context", "create_date", "deadline", "status"]

admin.site.register(Tag)
