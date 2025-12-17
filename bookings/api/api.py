from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import (
    AvailableTablesQuerySerializer,
    BookingCreateSerializer,
    BookingCreateResponseSerializer,
    AvailableTablesSerializer,
)
from bookings.services import create_booking, get_available_tables


class AvailableTablesApi(APIView):
    """/api/tables/available/"""

    def get(self, request):
        qs = AvailableTablesQuerySerializer(data=request.query_params)
        qs.is_valid(raise_exception=True)

        date = qs.validated_data.get("date")
        tables = get_available_tables(date=date)

        return Response(
            {"tables": AvailableTablesSerializer(tables, many=True).data},
            status=status.HTTP_200_OK,
        )
        


class BookingCreateApi(APIView):
    """/api/bookings/"""

    def post(self, request):
        s = BookingCreateSerializer(data=request.data)
        s.is_valid(raise_exception=True)

        data = s.validated_data
        booking = create_booking(
            table_id=data["table"].id,
            date=data["date"],
            client_name=data["client_name"],
            client_phone=data["client_phone"],
        )

        return Response(
            BookingCreateResponseSerializer(booking).data,
            status=status.HTTP_201_CREATED,
        )
