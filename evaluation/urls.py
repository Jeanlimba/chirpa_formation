from django.urls import path
from . import views

app_name = 'evaluations'

urlpatterns = [
    path('', views.tableau_bord_evaluations, name='tableau_bord'),
]