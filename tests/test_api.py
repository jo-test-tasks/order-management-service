import pytest
from datetime import timedelta

from django.utils import timezone
from rest_framework.test import APIClient

from bookings.models import Table, Booking


AVAILABLE_URL = "/api/tables/available/"
BOOKINGS_URL = "/api/bookings/"
DT_FMT = "%d.%m.%YT%H:%M"


def fmt(dt):
    return dt.strftime(DT_FMT)


@pytest.fixture
def api():
    return APIClient()


@pytest.fixture
def tables(db):
    t1 = Table.objects.create(name="Table 1")
    t2 = Table.objects.create(name="Table 2")
    return t1, t2


@pytest.mark.django_db
def test_available_tables_without_date_returns_all(api, tables):
    resp = api.get(AVAILABLE_URL)
    assert resp.status_code == 200
    assert "tables" in resp.data
    assert {t["name"] for t in resp.data["tables"]} == {"Table 1", "Table 2"}


@pytest.mark.django_db
def test_create_booking_success_201(api, tables):
    t1, _ = tables
    dt = timezone.now() + timedelta(days=1)

    payload = {
        "client_name": "Alex",
        "client_phone": "0931234567",
        "date": fmt(dt),
        "table": t1.id,
    }

    resp = api.post(BOOKINGS_URL, payload, format="json")
    assert resp.status_code == 201

    assert Booking.objects.count() == 1
    b = Booking.objects.get()

    assert b.table_id == t1.id
    assert b.client_name == "Alex"
    assert b.client_phone == "0931234567"
    assert b.date.replace(second=0, microsecond=0) == dt.replace(second=0, microsecond=0)

    assert resp.data["id"] == b.id
    assert resp.data["table"]["id"] == t1.id
    assert resp.data["table"]["name"] == "Table 1"
    assert "created_at" in resp.data


@pytest.mark.django_db
def test_available_tables_with_date_excludes_booked_in_window(api, tables):
    t1, t2 = tables
    dt = timezone.now() + timedelta(days=1)

    # создаём бронь на t1
    Booking.objects.create(
        table=t1,
        date=dt,
        client_name="Alex",
        client_phone="0931234567",
    )

    resp = api.get(AVAILABLE_URL, {"date": fmt(dt)})
    assert resp.status_code == 200
    names = {t["name"] for t in resp.data["tables"]}

    assert "Table 1" not in names
    assert "Table 2" in names


@pytest.mark.django_db
def test_booking_conflict_within_plus_minus_2_hours(api, tables):
    t1, _ = tables
    base = timezone.now() + timedelta(days=1)

    Booking.objects.create(
        table=t1,
        date=base,
        client_name="Alex",
        client_phone="0931234567",
    )

    payload = {
        "client_name": "Bob",
        "client_phone": "0930000000",
        "date": fmt(base + timedelta(hours=1)),
        "table": t1.id,
    }

    resp = api.post(BOOKINGS_URL, payload, format="json")
    assert resp.status_code == 400
    assert Booking.objects.count() == 1


@pytest.mark.django_db
def test_booking_past_date_rejected(api, tables):
    t1, _ = tables
    past = timezone.now() - timedelta(hours=1)

    payload = {
        "client_name": "Alex",
        "client_phone": "0931234567",
        "date": fmt(past),
        "table": t1.id,
    }

    resp = api.post(BOOKINGS_URL, payload, format="json")
    assert resp.status_code == 400
    assert Booking.objects.count() == 0


@pytest.mark.django_db
def test_booking_table_not_found(api, db):
    dt = timezone.now() + timedelta(days=1)

    payload = {
        "client_name": "Alex",
        "client_phone": "0931234567",
        "date": fmt(dt),
        "table": 999999,
    }

    resp = api.post(BOOKINGS_URL, payload, format="json")

    assert resp.status_code in (400, 404)
    assert Booking.objects.count() == 0


@pytest.mark.django_db
def test_available_tables_invalid_date_format_400(api):
    resp = api.get(AVAILABLE_URL, {"date": "2023-06-29T20:00:00Z"})
    assert resp.status_code == 400       