# -*- encoding: utf-8 -*-
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.pets.views import lista_pets

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lista_pets, name='home'),
    path('usuarios/', include('apps.usuarios.urls')),
    path('pets/', include('apps.pets.urls')),
    path('adocoes/', include('apps.adocoes.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)