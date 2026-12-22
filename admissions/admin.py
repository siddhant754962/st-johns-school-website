
from django.contrib import admin
from .models import AdmissionEnquiry


@admin.register(AdmissionEnquiry)
class AdmissionEnquiryAdmin(admin.ModelAdmin):

    list_display = (
        'student_name',
        'parent_name',
        'phone',
        'class_applying',
        'status',
        'created_at',
    )

    list_filter = ('status', 'class_applying', 'created_at')

    search_fields = (
        'student_name',
        'parent_name',
        'phone',
    )

    list_editable = ('status',)

    readonly_fields = ('created_at',)

    ordering = ('-created_at',)
