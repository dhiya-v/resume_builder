"""
URL configuration for resume_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls), # route url:www.mywebsite/admin.com
    path('', include('users.urls')), # 👈 Connects users app;route url blank(www.mywebsite.com)
    path('about/',include('users.urls')),
    path('resumes/',include('users.urls')),
    path('resumes/new/',include('users.urls')),
    path('resumes/<int:pk>/edit/',include('users.urls')),
    path('resumes/<int:pk>/delete/',include('users.urls')),
    path('resumes/<int:pk>/detail',include('users.urls')),
]
