from django.urls import path
from . import views

urlpatterns = [
    path('api/sports/', views.get_sports, name='get_sports'),
    path('api/application/', views.create_application, name='create_application'),
    path('api/simple-application/', views.simple_create_application, name='simple_application'),  # НОВЫЙ МАРШРУТ
    path('', views.application_form, name='application_form'),
]