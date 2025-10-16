from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Mesa(models.Model):
    numero = models.PositiveIntegerField(unique=True, verbose_name="Número de mesa")
    capacidad = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(15)],
        verbose_name="Capacidad (personas)"
    )

    class Meta:
        ordering = ["numero"]
        verbose_name = "Mesa"
        verbose_name_plural = "Mesas"

    def __str__(self):
        return f"Mesa {self.numero} (cap: {self.capacidad})"


class Reserva(models.Model):
    ESTADOS = [
        ("RESERVADO", "Reservado"),
        ("COMPLETADA", "Completada"),
        ("ANULADA", "Anulada"),
        ("NO_ASISTEN", "No asisten"),
    ]

    nombre = models.CharField(max_length=120, verbose_name="Nombre de quien reserva")
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    fecha = models.DateField(verbose_name="Fecha de reserva")
    hora = models.TimeField(verbose_name="Hora de reserva")
    cantidad_personas = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(15)],
        verbose_name="Cantidad de personas"
    )
    estado = models.CharField(max_length=12, choices=ESTADOS, default="RESERVADO")
    mesa = models.ForeignKey(Mesa, on_delete=models.PROTECT, related_name="reservas")
    observacion = models.TextField(blank=True, verbose_name="Observación")

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["fecha", "hora", "mesa__numero"]
        verbose_name = "Reserva"
        verbose_name_plural = "Reservas"

    def __str__(self):
        return f"{self.fecha} {self.hora} - {self.nombre} (Mesa {self.mesa.numero})"
