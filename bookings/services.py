from datetime import datetime, timedelta
from django.db import transaction
from shared.exceptions import DomainValidationException
from .models import Booking, Table
from .validators import validate_date_future, validate_table_availability

WINDOW_HOURS = 2
WINDOW_DELTA = timedelta(hours=WINDOW_HOURS)

def callback_placeholder(booking: Booking):
    pass

@transaction.atomic
def create_booking(*, table_id: int, date: datetime, client_name: str, client_phone: str) -> Booking:
    validate_date_future(date)

    try:
        Table.objects.select_for_update().get(id=table_id)
    except Table.DoesNotExist:
        raise DomainValidationException("Table not found")

    validate_table_availability(table_id, date)

    booking = Booking.objects.create(
        table_id=table_id,
        date=date,
        client_name=client_name,
        client_phone=client_phone,
    )
    transaction.on_commit(lambda: callback_placeholder(booking))
    return booking

def get_available_tables(*, date=None) -> list[Table]:
    qs = Table.objects.all().order_by("id")
    if date is None:
        return list(qs)

    start = date - WINDOW_DELTA
    end = date + WINDOW_DELTA

    booked_ids = Booking.objects.filter(
        date__gte=start,
        date__lte=end,
    ).values_list("table_id", flat=True).distinct()

    return list(qs.exclude(id__in=booked_ids))
