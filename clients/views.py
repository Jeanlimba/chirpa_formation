from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Client

@login_required
def liste_clients(request):
    clients = Client.objects.filter(actif=True)
    context = {
        'clients': clients
    }
    return render(request, 'clients/liste_clients.html', context)