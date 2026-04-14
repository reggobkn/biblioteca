from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_organizaciones, name='lista_organizaciones'),
]

