from rest_framework import viewsets
from api_doador import models
from api_doador.api import serializers

class DoadorViewset(viewsets.ModelViewSet):
    serializer_class = serializers.DoadorSerializer
    queryset = models.doador.objects.all()

class TipoSanguineoViewset(viewsets.ModelViewSet):
    serializer_class = serializers.TipoSanguineoSerializer
    queryset = models.tipo_sanguineo.objects.all()