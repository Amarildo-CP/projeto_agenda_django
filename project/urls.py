"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.conf.urls.static import static
from django.conf import settings
# Preciso importar esse 'include' pra depois referenciar a urls que está na pasta do app

urlpatterns = [
    path('', include('contact.urls')), # Esse vazio 'home' vai encontrar o outro vazio que esta na urls da app e 
# Completar o caminho
    path('admin/', admin.site.urls), # Essa é a 'admin' padrão do django (eu posso mudar isso se eu quiser)
      

]

# Essa primeira configuração será para o 'MEDIA_ROOT':
urlpatterns += static(settings.MEDIA_URL, document_root= settings.MEDIA_ROOT)
# No primeiro parâmetro eu passo qual a 'url' que eu quero utilizar
# No segundo parâmetro eu informo onde estão esses arquivos

# A segunda configuração será para o 'STATIC_ROOT'
urlpatterns += static(settings.STATIC_URL, document_root= settings.STATIC_ROOT)
# Essa segunda configuração não é tão necessária mas tbm pode ser feita
# Bom que o django tbm já passa a conhecer o caminho dos arquivos estáticos tbm
