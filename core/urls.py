
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path(
    'notices/<int:pk>/',
    views.notice_detail,
    name='notice_detail'
),
    
    path(
    'notices/',
    views.all_notices,
    name='all_notices'
),
]
