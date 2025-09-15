from django.urls import path
from . import views

urlpatterns = [
   
    path('', views.index, name='index'),
    path('about-us', views.about, name='about'),
    path('contact-us', views.contact, name='contact'),
    path('projects', views.projects, name='projects'),
    path('our-team', views.team, name='our-team'),
    path('services', views.services, name='services'),
    path('test', views.test, name='test'),
    path('news', views.news, name='news'),
    path('careers', views.careers, name='careers'),



]

