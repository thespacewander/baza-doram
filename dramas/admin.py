from django.contrib import admin
from .models import Drama


@admin.register(Drama)
class DramaAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'genre',
        'status',
        'rating',
        'created_at',
        'last_watched_at'
    )

    list_filter = (
        'status',
        'genre',
    )

    search_fields = (
        'title',
        'genre',
    )

    ordering = (
        '-created_at',
    )