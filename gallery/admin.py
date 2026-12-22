
from django.contrib import admin
from .models import GalleryImage


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'is_featured',
        'is_active',
        'created_at',
    )

    list_filter = (
        'category',
        'is_featured',
        'is_active',
    )

    search_fields = ('title', 'caption')

    list_editable = ('is_featured', 'is_active')

    readonly_fields = ('created_at',)

    ordering = ('-created_at',)
