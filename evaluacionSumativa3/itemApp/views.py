from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Reserva
from .forms import ReservaForm
from .serializers import ReservaSerializer

def reserva_list(request):
    reservas = Reserva.objects.select_related("mesa").order_by("fecha", "hora")
    return render(request, "itemApp/reserva_list.html", {"reservas": reservas})

def reserva_create(request):
    if request.method == "POST":
        form = ReservaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Reserva creada correctamente.")
            return redirect(reverse("reserva_list"))
    else:
        form = ReservaForm()
    return render(request, "itemApp/reserva_form.html", {"form": form, "titulo": "Crear reserva"})

def reserva_update(request, pk):
    instance = get_object_or_404(Reserva, pk=pk)
    if request.method == "POST":
        form = ReservaForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, "Reserva actualizada.")
            return redirect(reverse("reserva_list"))
    else:
        form = ReservaForm(instance=instance)
    return render(request, "itemApp/reserva_form.html", {"form": form, "titulo": "Editar reserva"})

def reserva_delete(request, pk):
    instance = get_object_or_404(Reserva, pk=pk)
    if request.method == "POST":
        instance.delete()
        messages.success(request, "Reserva eliminada.")
        return redirect(reverse("reserva_list"))
    return render(request, "itemApp/reserva_confirm_delete.html", {"reserva": instance})

@api_view(["GET", "POST"])
def reservas_list_create(request):
    """
    GET: lista paginada de reservas ordenadas por fecha/hora
    POST: crear nueva reserva
    """
    if request.method == "GET":
        qs = Reserva.objects.select_related("mesa").order_by("fecha", "hora")
        serializer = ReservaSerializer(qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    serializer = ReservaSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def reservas_detail(request, pk: int):
    """
    GET: obtener reserva por id
    PUT/PATCH: modificar
    DELETE: eliminar
    """
    reserva = get_object_or_404(Reserva, pk=pk)
    if request.method == "GET":
        return Response(ReservaSerializer(reserva).data, status=status.HTTP_200_OK)
    if request.method in ["PUT", "PATCH"]:
        serializer = ReservaSerializer(reserva, data=request.data, partial=(request.method == "PATCH"))
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    reserva.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
