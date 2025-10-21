from django.contrib import admin
from .models import Departement, Competence, Employe, CompetenceEmploye

@admin.register(Departement)
class DepartementAdmin(admin.ModelAdmin):
    list_display = ('nom', 'client', 'description')
    list_filter = ('client',)
    search_fields = ('nom',)

@admin.register(Competence)
class CompetenceAdmin(admin.ModelAdmin):
    list_display = ('nom', 'est_obligatoire', 'client')
    list_filter = ('est_obligatoire', 'client')
    search_fields = ('nom',)

@admin.register(Employe)
class EmployeAdmin(admin.ModelAdmin):
    list_display = ('matricule', 'user', 'poste', 'departement', 'client')
    list_filter = ('departement', 'client', 'est_responsable')
    search_fields = ('user__first_name', 'user__last_name', 'matricule', 'poste')

@admin.register(CompetenceEmploye)
class CompetenceEmployeAdmin(admin.ModelAdmin):
    list_display = ('employe', 'competence', 'niveau', 'date_validation')
    list_filter = ('niveau', 'competence')
    search_fields = ('employe__user__first_name', 'employe__user__last_name', 'competence__nom')