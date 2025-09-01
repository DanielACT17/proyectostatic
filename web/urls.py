from django.urls import path
from . import views

urlpatterns = [
    path('index/', views.index),
    path('talleres/', views.talleres),
]
