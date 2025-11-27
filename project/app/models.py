from django.db import models

class Registration(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15, unique=True)
    password = models.CharField(max_length=255)

    class Meta:
        db_table = 'registrations'  # custom table name
        ordering = ['first_name']   # default ordering
        verbose_name = 'Registration'
        verbose_name_plural = 'Registrations'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
