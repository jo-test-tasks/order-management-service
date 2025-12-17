class BaseDomainException(Exception):
    "Base domain exception"

class DomainValidationException(BaseDomainException):
    "Domain validation exception"