# Car Rental Management System

A Django web application for browsing rental cars, making bookings, and paying online.

- **Manage User Accounts:** Handle registration, login, and logout with custom user fields (phone, role, driving license details) and Google OAuth sign-in.
- **Browse Rental Cars:** Display available vehicles with images, specs (transmission, fuel type, seats, mileage), location, and daily pricing.
- **Book Cars Online:** Let logged-in users select rental dates with validation and automatically calculate total days and amount.
- **Process Payments:** Create Razorpay orders, verify payment signatures server-side, confirm bookings, and show a printable receipt.
- **Manage Fleet Operations:** Track cars, car types, locations, insurance, maintenance, bookings, payments, and reviews through Django Admin.
