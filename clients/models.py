from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
import random
import string

class Client(models.Model):
    nom = models.CharField(max_length=200)
    sigle = models.CharField(max_length=50, unique=True)
    contact = models.CharField(max_length=200)
    email = models.EmailField()
    telephone = models.CharField(max_length=20)
    adresse = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    actif = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.nom} ({self.sigle})"
    
    def creer_admin_client(self, request, queryset):
        """Action pour créer/re-créer les admins clients"""
        for client in queryset:
            # Supprimer l'admin existant s'il y en a un
            admin_profil = ProfilUtilisateur.objects.filter(client=client, role='ADMIN_CLIENT').first()
            if admin_profil:
                print(f"Suppression ancien admin: {admin_profil.user.username}")
                admin_profil.user.delete()
            
            # Créer le nouvel admin
            user, password = client.creer_admin_client()
            
            if password and password != "EXISTE_DEJA":
                self.message_user(
                    request, 
                    f"🎉 Admin créé pour {client.nom}: \nUsername: {user.username} \nPassword: {password}", 
                    messages.SUCCESS
                )
                # Affiche aussi dans la console pour copier-coller
                print(f"\n" + "="*50)
                print(f"NOUVEAU ADMIN CLIENT:")
                print(f"Client: {client.nom}")
                print(f"Username: {user.username}") 
                print(f"Password: {password}")
                print(f"="*50)
            else:
                self.message_user(
                    request, 
                    f"Erreur création admin pour {client.nom}", 
                    messages.ERROR
                )
        creer_admin_client.short_description = "🔑 CRÉER un admin client (regénère)"
    
    class Meta:
        verbose_name = "Client"
        verbose_name_plural = "Clients"

class ProfilUtilisateur(models.Model):
    ROLE_CHOICES = [
        ('SAISIE', 'Saisie'),
        ('VALIDATION_1', 'Validation Niveau 1'),
        ('VALIDATION_2', 'Validation Niveau 2'),
        ('ADMIN_CLIENT', 'Administrateur Client'),
        ('SUPER_ADMIN', 'Super Administrateur'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    telephone = models.CharField(max_length=20, blank=True)
    date_embauche = models.DateField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.client.sigle} - {self.get_role_display()}"
    
    @property
    def peut_saisir(self):
        return self.role in ['SAISIE', 'VALIDATION_1', 'VALIDATION_2', 'ADMIN_CLIENT']
    
    @property
    def peut_valider_niveau_1(self):
        return self.role in ['VALIDATION_1', 'VALIDATION_2', 'ADMIN_CLIENT']
    
    @property
    def peut_valider_niveau_2(self):
        return self.role in ['VALIDATION_2', 'ADMIN_CLIENT']
    
    @property
    def est_admin_client(self):
        return self.role == 'ADMIN_CLIENT'
    
    @property
    def est_super_admin(self):
        return self.role == 'SUPER_ADMIN'
    
    class Meta:
        verbose_name = "Profil utilisateur"
        verbose_name_plural = "Profils utilisateurs"