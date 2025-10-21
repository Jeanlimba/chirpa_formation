from django.shortcuts import redirect
from django.contrib import messages
from django.urls import reverse

class ClientAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Vérifier si l'utilisateur est connecté et a un profil
        if request.user.is_authenticated and hasattr(request.user, 'profilutilisateur'):
            profil = request.user.profilutilisateur
            
            # Si c'est un admin client, s'assurer qu'il n'accède qu'à ses données
            if profil.est_admin_client or profil.role in ['SAISIE', 'VALIDATION_1', 'VALIDATION_2']:
                # Stocker le client dans la session pour les requêtes
                request.client = profil.client
            else:
                request.client = None
        else:
            request.client = None
            
        response = self.get_response(request)
        return response