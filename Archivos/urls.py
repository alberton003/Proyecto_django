from django.urls import path
from . import views

urlpatterns = [
    path('Archivos', views.Archivos, name='Archivo'),
    path('Altas_producto', views.Altas_producto, name='Altas_producto'),
    path('Listado_productos', views.Listado_productos, name='Listado_productos')
]