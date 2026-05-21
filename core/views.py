from django.shortcuts import render

def home(request):
    return render(request, "core/home.html")

def about(request):
    return render(request, "core/about.html")

def services(request):
    # Recuerda que aquí ya tienes la lógica para importar tus servicios si los renderizas dinámicamente
    return render(request, "core/services.html")

def store(request):
    return render(request, "core/store.html") # <-- ESTA ES LA QUE CARGA LA TIENDA REAL

def contact(request):
    return render(request, "core/contact.html")

def store(request):
    return render(request, 'core/store.html')

def blog(request):
    return render(request, 'core/blog.html')