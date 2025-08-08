from django.shortcuts import render

# Create your views here.
import qrcode
from io import BytesIO
from django.core.files import File
from django.shortcuts import render, redirect, get_object_or_404
from .forms import UPIForm
from .models import UPIQRCode

def generate_qr(request):
    if request.method == 'POST':
        form = UPIForm(request.POST)
        if form.is_valid():
            upi_obj = form.save(commit=False)
            upi_string = f"upi://pay?pa={upi_obj.upi_id}&pn={upi_obj.name}&cu=INR"
            qr = qrcode.make(upi_string)
            buffer = BytesIO()
            qr.save(buffer, format='PNG')
            filename = f"{upi_obj.name}_upi.png"
            upi_obj.qr_image.save(filename, File(buffer), save=True)
            return redirect('view_qr', pk=upi_obj.pk)
    else:
        form = UPIForm()
    return render(request, 'generate_qr.html', {'form': form})

def view_qr(request, pk):
    qr = get_object_or_404(UPIQRCode, pk=pk)
    return render(request, 'view_qr.html', {'qr': qr})
