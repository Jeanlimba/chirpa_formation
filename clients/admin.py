from django.contrib import admin
from django.contrib import messages
from .models import Client, ProfilUtilisateur

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('nom', 'sigle', 'contact', 'email', 'actif', 'admin_utilisateur')
    list_filter = ('actif',)
    search_fields = ('nom', 'sigle', 'contact')
    actions = ['creer_admin_client']
    
    def admin_utilisateur(self, obj):
        """Affiche l'admin client associé"""
        admin_profil = ProfilUtilisateur.objects.filter(client=obj, role='ADMIN_CLIENT').first()
        if admin_profil:
            return admin_profil.user.username
        return "Non créé"
    admin_utilisateur.short_description = "Admin Client"
    
    def creer_admin_client(self, request, queryset):
        """Action pour créer/re-créer les admins clients"""
        for client in queryset:
            user, password = client.creer_admin_client()
            if password:
                self.message_user(
                    request, 
                    f"Admin créé pour {client.nom}: {user.username} / {password}", 
                    messages.SUCCESS
                )
            else:
                self.message_user(
                    request, 
                    f"Admin existe déjà pour {client.nom}: {user.username}", 
                    messages.WARNING
                )
    creer_admin_client.short_description = "Créer un admin client"

@admin.register(ProfilUtilisateur)
class ProfilUtilisateurAdmin(admin.ModelAdmin):
    list_display = ('user', 'client', 'role', 'telephone')
    list_filter = ('role', 'client')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')