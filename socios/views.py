from django.shortcuts import render
from socios.models import organizacion

def lista_organizaciones(request):
    organizaciones = organizacion.objects.all()
    return render(request, 'socios/lista_organizaciones.html', {'organizaciones': organizaciones})
