from rest_framework import serializers
from .models import Mesa, Reserva

class MesaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mesa
        fields = ["id", "numero", "capacidad"]

class ReservaSerializer(serializers.ModelSerializer):
    mesa_detalle = MesaSerializer(source="mesa", read_only=True)

    class Meta:
        model = Reserva
        fields = [
            "id", "nombre", "telefono", "fecha", "hora",
            "cantidad_personas", "estado", "mesa", "mesa_detalle", "observacion",
            "creado", "actualizado"
        ]
