from urllib import request
from django.shortcuts import render

# Create your views here.
# vista inicio
def index(requestº):
    return render(request, 'concesionario/index.html')
# vista lista coches
def lista_coches(request):
    return render(request, 'concesionario/lista_coches.html')
