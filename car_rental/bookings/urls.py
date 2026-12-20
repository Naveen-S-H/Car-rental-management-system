from django.urls import path
from . import views

urlpatterns = [
    path('booking-summary/<slug:slug>/', views.BookingDetailView.as_view(), name='booking_detail'),
]