from django.contrib import admin

from .models import Syllabus, Topic


class TopicInline(admin.TabularInline):
    model = Topic
    extra = 1


@admin.register(Syllabus)
class SyllabusAdmin(admin.ModelAdmin):
    list_display = ('subject', 'teacher', 'department', 'updated_at')
    search_fields = ('subject', 'teacher', 'department')
    inlines = [TopicInline]


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('number', 'title', 'syllabus', 'hours')
    list_filter = ('syllabus',)
    search_fields = ('title', 'description', 'questions')
