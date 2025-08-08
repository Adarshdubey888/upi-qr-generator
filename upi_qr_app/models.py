from django.db import models

# Create your models here.


class UPIQRCode(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    upi_id = models.CharField(max_length=100)
    qr_image = models.ImageField(upload_to='qr_codes/', blank=True)

    def __str__(self):
        return self.name
