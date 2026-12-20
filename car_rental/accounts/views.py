from django.shortcuts import render
from django.views.generic.edit import CreateView
from django.views.generic.base import TemplateView
from django.views.generic.list import ListView
from .models import User 
from cars.models import Car
from .forms import RegisterForm
# Create your views here.


class UserRegisterView(CreateView):
    model = User
    form_class = RegisterForm
    template_name = 'accounts/register.html' 
    success_url = '/authentication/login/'

# class DummyView(ListView):
#     template_name = 'cars/car_list.html'
class DummyView(TemplateView):
    template_name = 'accounts/dummy.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['car'] = Car.objects.first()  # Get the first car in the database
        return context
    context_object_name = 'car'