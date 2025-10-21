from django.urls import path
from . import views

app_name = 'budget'

urlpatterns = [
    path('', views.tableau_bord_budget, name='tableau_bord'),
]