from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

def accueil(request):
    """Page d'accueil avec formulaire de connexion"""
    # Si l'utilisateur est déjà connecté, rediriger vers les formations
    if request.user.is_authenticated:
        return redirect('formations:liste_formations')
    
    # Gestion de la connexion
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if user.is_active:
                login(request, user)
                messages.success(request, f"Bienvenue {user.get_full_name()}!")
                next_url = request.GET.get('next', '/formations/')
                return redirect(next_url)
            else:
                messages.error(request, "Votre compte est désactivé.")
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")
    
    return render(request, 'accueil.html')

def deconnexion(request):
    from django.contrib.auth import logout
    logout(request)
    messages.success(request, "Vous avez été déconnecté avec succès.")
    return redirect('accueil')