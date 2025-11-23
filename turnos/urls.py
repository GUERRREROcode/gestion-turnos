from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('aulas/', views.aulas_disponibles, name='aulas_disponibles'),
    path('reservar/', views.reservar, name='reservar'),
    path('mis-reservas/', views.mis_reservas, name='mis_reservas'),
    path('cancelar/<int:pk>/', views.cancelar_reserva, name='cancelar_reserva'),
    path('mensajes/', views.mensajes, name='mensajes'),
    path('calendario/', views.calendario, name='calendario'),
    path('api/events/', views.events_json, name='events_json'),
]
