from rest_framework import serializers
from .models import books

# con esto generamos un modelo que en el navegador se puede compilar como json para que el cliente obtenga la info
class booksSerializers(serializers.ModelSerializer):
    class Meta:
        model = books
        # campos a consultar
        fields = ('id', 'titulo', 'descripcion', 'autor', 'fecha_agregado')
        # campos de solo lectura
        read_only_fields = ('fecha_agregado', )