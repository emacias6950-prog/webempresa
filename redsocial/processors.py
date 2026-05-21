from .models import Redsocial

def ctx_dict(request):
    ctx = {}
    # Traemos todas las redes sociales guardadas en la base de datos
    redes = Redsocial.objects.all()
    # Las guardamos en un diccionario usando el nombre de la red como clave
    for red in redes:
        ctx[red.name.lower()] = red.link
    return ctx