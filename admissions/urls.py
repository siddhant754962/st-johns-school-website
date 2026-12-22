
from django.urls import path
from . import views

app_name = 'admissions'

urlpatterns = [
    path('enquiry/', views.enquiry, name='enquiry'),
]
