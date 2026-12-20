from django.urls import path
from . import views

urlpatterns = [
    path("pay/<slug:slug>/", views.create_payment, name="create-payment"),
    path("verify-payment/<slug:slug>/", views.verify_payment, name="verify-payment"),
    path("payment-success/", views.payment_success, name="payment-success"),
]
