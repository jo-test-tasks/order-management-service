from django.db import models


class Table(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Booking(models.Model):
    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    date = models.DateTimeField(db_index=True)
    client_name = models.CharField(max_length=255)
    client_phone = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["table", "date"]),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["table", "date"], name="uniq_table_datetime"
            )
        ]

    def __str__(self):
        return f"{self.client_name} - {self.date}"
