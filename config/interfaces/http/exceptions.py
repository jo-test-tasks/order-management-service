from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler

from shared.exceptions import DomainValidationException


def custom_exception_handler(exc, context):
    """
    Maps domain exceptions to HTTP responses.
    Simple mapper for this project.
    """

    response = exception_handler(exc, context)
    if response is not None:
        return response
    if isinstance(exc, DomainValidationException):
        return Response(
            {"detail": str(exc)},
            status=status.HTTP_400_BAD_REQUEST,
        )
    return Response(
        {"detail": "Internal server error"},
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )
