from django.shortcuts import render
from .models import Services

def services(request):
    lista_servicios = Services.objects.all()
    # Cambiamos "services/services.html" por "core/services.html"
    return render(request, "core/services.html", {'servicios': lista_servicios})