
from django.contrib import admin
from .models import AdminRecoveryProfile


@admin.register(AdminRecoveryProfile)
class AdminRecoveryProfileAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'phone_number',
        'is_phone_verified',
        'created_at',
    )

    search_fields = (
        'user__username',
        'user__email',
        'phone_number',
    )

    list_filter = ('is_phone_verified',)
    readonly_fields = ('created_at', 'updated_at')
