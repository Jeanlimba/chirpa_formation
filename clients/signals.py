from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from .models import Client

@receiver(post_save, sender=Client)
def creer_admin_client(sender, instance, created, **kwargs):
    if created:
        user, password = instance.creer_admin_client()
        if password:
            # Envoyer un email avec les identifiants (en production)
            print(f"Admin client créé: {user.username} / {password}")
            # En production, décommenter et configurer l'email :
            """
            send_mail(
                'Vos identifiants FormationApp',
                f'''Bonjour,
                
                Un compte administrateur a été créé pour votre organisation {instance.nom}.
                
                Identifiants de connexion :
                URL: {settings.SITE_URL}
                Username: {user.username}
                Mot de passe: {password}
                
                Veuillez changer votre mot de passe après la première connexion.
                
                Cordialement,
                L'équipe FormationApp''',
                settings.DEFAULT_FROM_EMAIL,
                [instance.email],
                fail_silently=False,
            )
            """