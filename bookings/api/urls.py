from django.urls import path
from .api import BookingCreateApi, AvailableTablesApi

urlpatterns = [
    path("bookings/", BookingCreateApi.as_view(), name="booking-create"),
    path("tables/available/", AvailableTablesApi.as_view(), name="available-tables"),
]
