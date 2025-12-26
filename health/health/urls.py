"""
URL configuration for health project.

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
from django.urls import path
from hospital.views import home,doc_detail,doctor,department,service,about,contact

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home, name='home_url'),
    path('doctors.html',doctor,name='doctors_url'),
    path('departments.html',department,name='departments_url'),
    path('services.html',service,name='services_url'),
    path('doc_detail.html/<int:id>',doc_detail,name='doc_detail_url'),
    path('about.html',about,name='about_url'),
    path('contact.html',contact,name='contact_url'),
]
