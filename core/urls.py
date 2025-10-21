from django.urls import path, include
from django.contrib import admin
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.accueil, name='accueil'),
    path('login/', views.accueil, name='login'),
    path('logout/', views.deconnexion, name='logout'),
    path('clients/', include('clients.urls')),
    path('employes/', include('employes.urls')),
    path('formations/', include('formations.urls')),
    path('budget/', include('budget.urls')),
    path('evaluation/', include('evaluation.urls')),
]