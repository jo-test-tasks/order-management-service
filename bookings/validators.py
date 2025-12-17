from datetime import timedelta
from shared.exceptions import DomainValidationException
from django.utils import timezone
from .models import Booking


def validate_date_future(date):
    if date < timezone.now():
        raise DomainValidationException("Booking date cannot be in the past.")


def validate_table_availability(table_id, date):
    # Check for overlaps: if any booking exists in (date - 2h, date + 2h)
    start_range = date - timedelta(hours=2)
    end_range = date + timedelta(hours=2)

    if Booking.objects.filter(
        table_id=table_id,
        date__gt=start_range,
        date__lt=end_range
    ).exists():
        raise DomainValidationException(
            "Table is already booked during this time (±2 hours overlap)."
        )
