from django.urls import path
from . import views

urlpatterns = [
    path('', views.generate_qr, name='generate_qr'),
    path('view/<int:pk>/', views.view_qr, name='view_qr'),
]
