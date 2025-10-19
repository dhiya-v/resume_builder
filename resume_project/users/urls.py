from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('resumes/',views.resume_list,name='resume_list'),
    path('resumes/new/',views.resume_create,name='resume_create'),
    path('resumes/<int:pk>/edit/',views.resume_update,name='resume_update'),
    path('resumes/<int:pk>/delete/',views.resume_delete,name='resume_delete'),
    path('resumes/<int:pk>/detail',views.resume_detail,name='resume_detail'),
]
