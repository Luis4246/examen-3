from django.urls import path
from . import views

urlpatterns = [
    path("reservas/", views.reserva_list, name="reserva_list"),
    path("reservas/nueva/", views.reserva_create, name="reserva_create"),
    path("reservas/<int:pk>/editar/", views.reserva_update, name="reserva_update"),
    path("reservas/<int:pk>/eliminar/", views.reserva_delete, name="reserva_delete"),
    path("api/reservas/", views.reservas_list_create, name="api_reservas_list_create"),
    path("api/reservas/<int:pk>/", views.reservas_detail, name="api_reservas_detail"),
]
