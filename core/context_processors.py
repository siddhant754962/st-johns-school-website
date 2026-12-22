from django.utils import timezone
from django.db.models import Sum
from .models import Notice


def school_dashboard_stats(request):
    today = timezone.localdate()

    total_notices = Notice.objects.count()

    active_notices = Notice.objects.filter(
        is_active=True
    ).filter(
        models_expiry_filter(today)
    ).count()

    important_notices = Notice.objects.filter(
        is_active=True,
        is_important=True
    ).count()

    expired_notices = Notice.objects.filter(
        expiry_date__lt=today
    ).count()

    total_views = Notice.objects.aggregate(
        total=Sum('views')
    )['total'] or 0

    return {
        'dashboard_total_notices': total_notices,
        'dashboard_active_notices': active_notices,
        'dashboard_important_notices': important_notices,
        'dashboard_expired_notices': expired_notices,
        'dashboard_total_views': total_views,
    }


def models_expiry_filter(today):
    from django.db.models import Q

    return Q(expiry_date__isnull=True) | Q(expiry_date__gte=today)