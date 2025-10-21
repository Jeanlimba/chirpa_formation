from django.urls import path
from . import views

app_name = 'formations'

urlpatterns = [
    path('', views.liste_formations, name='liste_formations'),
    path('creer/', views.creer_formation, name='creer_formation'),
    path('<int:formation_id>/', views.detail_formation, name='detail_formation'),
    path('<int:formation_id>/modifier/', views.modifier_formation, name='modifier_formation'),
    path('<int:formation_id>/supprimer/', views.supprimer_formation, name='supprimer_formation'),
]