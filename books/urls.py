from rest_framework import routers
from .api import booksViewSet

router = routers.DefaultRouter()
#               ruta de la app    viewset    ruta de viewset
router.register('api/books', booksViewSet, 'books')

urlpatterns = router.urls # el router genera las urls de forma dinamica