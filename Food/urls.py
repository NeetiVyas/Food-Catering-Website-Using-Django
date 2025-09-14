"""
URL configuration for Food project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.urls import path
from Food import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index', views.Home, name='index'),
    path('event/', views.EventPage ,name='event'),
    path('menu/', views.MenuPage ,name='menu'),
    path('contact', views.ContactPage,  name='contact'),
    path('extapii', views.countriesData),
    path('xmlapii', views.read_xml),
    path('about/', views.AboutPage, name='about'),
    path('service', views.ServicePage, name='service')
    #path('menu/',views.menu_service)
]
if settings.DEBUG :
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
