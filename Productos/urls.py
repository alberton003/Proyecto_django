from django.urls import path
from . import views

urlpatterns = [
    path('Productos', views.Productos, name='Productos'),
]