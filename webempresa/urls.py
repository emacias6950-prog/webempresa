"""
URL configuration for webempresa project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),                 # 1. El administrador siempre tiene prioridad arriba
    path('blog/', include('blog.urls')),             # 2. Ruta directa para tus posts del admin
    path('services/', include('services.urls')),     # 3. Ruta de servicios
    path('redsocial/', include('redsocial.urls')),   # 4. Ruta de redes sociales
    path('', include('core.urls')),                  # 5. ¡MOVIDO AL FINAL! Así no interfiere con las demás páginas
]

# Súper importante para que se puedan ver las imágenes que subas en el admin
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
