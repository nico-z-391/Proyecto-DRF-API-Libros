from books.models import books
from rest_framework import viewsets, permissions
from .serializers import booksSerializers

# viewset, aqui diremos que consultas se podran hacer, que peticiones
class booksViewSet(viewsets.ModelViewSet):
    queryset = books.objects.all()
    # de momento cualquier cliente o app podra acceder a la informacion con AllowAny
    permission_classes = [permissions.AllowAny]
    # facilitando la conversion de datos a json,xml
    serializer_class = booksSerializers