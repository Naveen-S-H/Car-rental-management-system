from django.shortcuts import render
from django.views.generic.detail import DetailView
from .models import Booking
from cars.models import Car
from .forms import BookCar,SelectCarLocation
# Create your views here.


class BookingDetailView(DetailView):
    model = Booking
    template_name = 'bookings/booking_detail.html'
    context_object_name = 'booking'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = SelectCarLocation(car=self.object.car)
        return context
