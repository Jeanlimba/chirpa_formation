from django.contrib import admin
from .models import CatalogueFormation, Formateur, SessionFormation, Inscription

@admin.register(CatalogueFormation)
class CatalogueFormationAdmin(admin.ModelAdmin):
    list_display = ('intitule', 'type_formation', 'modalite', 'duree_jours', 'client')
    list_filter = ('type_formation', 'modalite', 'client')
    search_fields = ('intitule', 'description')
    filter_horizontal = ('competences_visees',)

@admin.register(Formateur)
class FormateurAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'type_formateur', 'email', 'actif')
    list_filter = ('type_formateur', 'actif', 'client')
    search_fields = ('nom', 'prenom', 'specialite')
    filter_horizontal = ('competences',)

@admin.register(SessionFormation)
class SessionFormationAdmin(admin.ModelAdmin):
    list_display = ('formation', 'formateur', 'date_debut', 'date_fin', 'statut', 'client')
    list_filter = ('statut', 'client', 'date_debut')
    search_fields = ('formation__intitule', 'formateur__nom', 'lieu')

@admin.register(Inscription)
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ('employe', 'session', 'date_inscription', 'statut')
    list_filter = ('statut', 'session__formation')
    search_fields = ('employe__user__first_name', 'employe__user__last_name', 'session__formation__intitule')