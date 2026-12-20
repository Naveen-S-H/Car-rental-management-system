import json
import razorpay
from django.conf import settings
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from bookings.models import Booking


def create_payment(request, slug):
    booking = get_object_or_404(Booking, slug=slug)

    if not booking.total_amount or booking.total_amount <= 0:
        return HttpResponseBadRequest("Invalid booking amount.")

    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

    order_amount = int(booking.total_amount * 100)  # Razorpay uses paise
    order_currency = "INR"

    order = client.order.create({
        "amount": order_amount,
        "currency": order_currency,
        "payment_capture": 1
    })

    booking.razorpay_order_id = order["id"]
    booking.save()

    context = {
        "booking": booking,
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "order_id": order["id"],
        "amount": order_amount,
    }

    return render(request, "payments/payment_page.html", context)


def verify_payment(request, slug):
    booking = get_object_or_404(Booking, slug=slug)

    if request.method != "POST":
        return JsonResponse({"status": "failed", "error": "Invalid request method."}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"status": "failed", "error": "Invalid JSON body."}, status=400)

    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    try:
        client.utility.verify_payment_signature({
            "razorpay_order_id": booking.razorpay_order_id,
            "razorpay_payment_id": data["razorpay_payment_id"],
            "razorpay_signature": data["razorpay_signature"]
        })

        booking.booking_status = "confirmed"
        booking.save()

        return JsonResponse({"status": "success"})

    except Exception:
        return JsonResponse({"status": "failed"}, status=400)


def payment_success(request):
    razorpay_order_id = request.GET.get("razorpay_order_id")
    if not razorpay_order_id:
        return HttpResponseBadRequest("Missing razorpay_order_id parameter.")

    booking = get_object_or_404(
        Booking,
        razorpay_order_id=razorpay_order_id
    )

    context = {
        "booking": booking,
        "transaction_id": booking.razorpay_order_id,
        "amount": booking.total_amount,
        "payment_method": "Online (Razorpay)",
        "payment_date": booking.updated_at,
        "reservation_id": booking.id,
        "customer_name": booking.user.username,
        "customer_email": booking.user.email,
        "vehicle_details": booking.car.model,
        "rental_period": f"{booking.start_date} to {booking.end_date}"
    }

    return render(request, "payments/payment_success.html", context)