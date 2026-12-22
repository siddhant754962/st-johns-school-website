
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator
from django.utils import timezone

from .models import Notice
from django.db.models import Q, F


def home(request):

    today = timezone.localdate()

    # Active and non-expired notices
    active_notices = Notice.objects.filter(
        is_active=True
    ).filter(
        Q(expiry_date__isnull=True) |
        Q(expiry_date__gte=today)
    )

    # Latest 3 notices (Important first)
    notices = active_notices.order_by(
        '-is_important',
        '-publish_date',
        '-id'
    )[:3]

    # Latest important notice for announcement banner
    important_notice = active_notices.filter(
        is_important=True
    ).order_by(
        '-publish_date',
        '-id'
    ).first()

    context = {
        'notices': notices,
        'important_notice': important_notice,
    }

    return render(
        request,
        'core/home.html',
        context
    )


def notice_detail(request, pk):
    today = timezone.localdate()

    notice = get_object_or_404(
        Notice.objects.filter(is_active=True).filter(
            Q(expiry_date__isnull=True) | Q(expiry_date__gte=today)
        ),
        pk=pk
    )

    Notice.objects.filter(pk=notice.pk).update(
        views=F('views') + 1
    )

    notice.refresh_from_db()

    return render(
        request,
        'core/notice_detail.html',
        {'notice': notice}
    )

def all_notices(request):

    today = timezone.localdate()

    # Active and non-expired notices
    notices = Notice.objects.filter(
        is_active=True
    ).filter(
        Q(expiry_date__isnull=True) |
        Q(expiry_date__gte=today)
    ).order_by(
        '-is_important',
        '-publish_date',
        '-id'
    )

    # Search
    search_query = request.GET.get('q', '').strip()

    if search_query:
        notices = notices.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Category filter
    selected_category = request.GET.get(
        'category', ''
    )

    if selected_category:
        notices = notices.filter(
            category=selected_category
        )

    # Available categories
    categories = Notice.objects.filter(
        is_active=True
    ).filter(
        Q(expiry_date__isnull=True) |
        Q(expiry_date__gte=today)
    ).values_list(
        'category', flat=True
    ).distinct()

    # Pagination
    paginator = Paginator(notices, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'notices': page_obj,
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': selected_category,
    }

    return render(
        request,
        'core/all_notices.html',
        context
    )
