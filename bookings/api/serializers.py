from rest_framework import serializers
from bookings.models import Table, Booking


# --------------------
# QUERY PARAMS
# --------------------
class AvailableTablesQuerySerializer(serializers.Serializer):
    date = serializers.DateTimeField(
        input_formats=["%d.%m.%YT%H:%M"],
        required=False,
        allow_null=True,
    )


# --------------------
# CREATE BOOKING (REQUEST)
# --------------------
class BookingCreateSerializer(serializers.ModelSerializer):
    date = serializers.DateTimeField(
        input_formats=["%d.%m.%YT%H:%M"]
    )

    class Meta:
        model = Booking
        fields = [
            "table",
            "date",
            "client_name",
            "client_phone",
        ]


# --------------------
# TABLE (RESPONSE)
# --------------------
class AvailableTablesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields = ["id", "name"]


# --------------------
# CREATE BOOKING (RESPONSE)
# --------------------
class BookingCreateResponseSerializer(serializers.ModelSerializer):
    table = AvailableTablesSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = [
            "id",
            "table",
            "date",
            "client_name",
            "client_phone",
            "created_at",
        ]
