from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Employe

@login_required
def liste_employes(request):
    if hasattr(request, 'client') and request.client:
        # Admin client : voir seulement ses employés
        employes = Employe.objects.pour_client(request.client)
    else:
        # Super admin : voir tous les employés
        employes = Employe.objects.all()
    
    employes = employes.select_related('user', 'departement', 'client')
    context = {
        'employes': employes
    }
    return render(request, 'employes/liste_employes.html', context)