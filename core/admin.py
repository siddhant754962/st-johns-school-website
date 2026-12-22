
from django.contrib import admin
from django.utils.html import format_html
from .models import Notice
from django.utils import timezone
from django.db.models import Sum
from .models import Notice

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'publish_date',
        'image_preview',
        'is_important',
        'is_active',
         'views',
    )

    list_filter = (
        'category',
        'is_active',
        'publish_date',
        'is_important',
    )

    search_fields = (
        'title',
        'description',
    )

    list_editable = ('is_active',)

    readonly_fields = ('image_preview', 'views',)

    ordering = ('-publish_date', '-id')

    date_hierarchy = 'publish_date'

    list_per_page = 20

    fields = (
    'title',
    'description',
    'category',
    'publish_date',
     'expiry_date',
    'image',
    'image_preview',
    'pdf_file',
    'is_important',
    'is_active',
     'views',
)

    @admin.display(description='Notice Image')
    def image_preview(self, obj):
        if obj and obj.image:
            return format_html(
                '<img src="{}" width="180" '
                'style="border-radius:10px;"/>',
                obj.image.url
            )
        return "No image uploaded"

