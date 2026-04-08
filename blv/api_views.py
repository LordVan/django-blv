from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.views.decorators.csrf import csrf_exempt

from blv.serializers import LocationSerializer, MaterialSerializer, SheetSerializer
from blv.models import Location, Material, Sheet

from rest_framework import permissions, status, viewsets


class LocationViewSet(viewsets.ModelViewSet):
    queryset = Location.objects.all() # everyone logged in can see the data
    serializer_class = LocationSerializer
    permission_classes = (permissions.IsAuthenticated, )

class MaterialViewSet(viewsets.ModelViewSet):
    queryset = Material.objects.all() # everyone logged in can see the data
    serializer_class = MaterialSerializer
    permission_classes = (permissions.IsAuthenticated, )

class SheetViewSet(viewsets.ModelViewSet):
    queryset = Sheet.objects.all() # everyone logged in can see the data
    serializer_class = SheetSerializer
    permission_classes = (permissions.IsAuthenticated, )
