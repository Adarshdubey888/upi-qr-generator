from django import forms
from .models import UPIQRCode

class UPIForm(forms.ModelForm):
    class Meta:
        model = UPIQRCode
        fields = ['name', 'phone', 'upi_id']
