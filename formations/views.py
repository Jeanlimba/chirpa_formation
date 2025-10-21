from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import CatalogueFormation, SessionFormation, Formateur
from employes.models import Competence, Employe

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import CatalogueFormation, SessionFormation, Formateur
from employes.models import Competence, Employe  # Ajoute Employe

@login_required
def liste_formations(request):
    """Liste toutes les formations avec statistiques"""
    if hasattr(request, 'client') and request.client:
        formations = CatalogueFormation.objects.filter(client=request.client)  # Utilise filter directement
        sessions = SessionFormation.objects.filter(client=request.client)
        employes = Employe.objects.filter(client=request.client)  # Utilise filter directement
    else:
        formations = CatalogueFormation.objects.all()
        sessions = SessionFormation.objects.all()
        employes = Employe.objects.all()
    
    sessions_en_cours = sessions.filter(statut='E')
    
    context = {
        'formations': formations,
        'sessions': sessions,
        'sessions_en_cours': sessions_en_cours,
        'employes': employes,
    }
    return render(request, 'formations/liste_formations.html', context)

@login_required
def creer_formation(request):
    """Crée une nouvelle formation"""
    if request.method == 'POST':
        if 'creer_competence' in request.POST:
            try:
                nom_competence = request.POST.get('nom_competence')
                description_competence = request.POST.get('description_competence')
                
                if nom_competence:
                    competence = Competence.objects.create(
                        nom=nom_competence,
                        description=description_competence,
                        client=request.client if hasattr(request, 'client') and request.client else None
                    )
                    messages.success(request, f"Compétence '{competence.nom}' créée avec succès!")
                    # Recharger la page pour afficher la nouvelle compétence
                    return redirect('formations:creer_formation')
                    
            except Exception as e:
                messages.error(request, f"Erreur création compétence: {str(e)}")
        
        # Sinon, c'est une création de formation
        else:
            try:
                # Récupérer les données du formulaire
                formation = CatalogueFormation(
                    intitule=request.POST['intitule'],
                    description=request.POST['description'],
                    duree_jours=request.POST['duree_jours'],
                    modalite=request.POST['modalite'],
                    type_formation=request.POST['type_formation'],
                    public_cible=request.POST['public_cible'],
                    prerequis=request.POST.get('prerequis', ''),
                    situation_problematique=request.POST.get('situation_problematique', ''),
                    resultats_attendus=request.POST.get('resultats_attendus', ''),
                    contenu_formation=request.POST.get('contenu_formation', ''),
                    methodologie=request.POST.get('methodologie', ''),
                    mode_evaluation=request.POST.get('mode_evaluation', ''),
                    mode_evaluation_autre=request.POST.get('mode_evaluation_autre', ''),
                    materiel_requis=request.POST.get('materiel_requis', ''),
                    client=request.client if hasattr(request, 'client') and request.client else None
                )
                formation.save()
                
                # Gérer les compétences visées (ManyToMany)
                competences_ids = request.POST.getlist('competences_visees')
                formation.competences_visees.set(competences_ids)
                
                messages.success(request, f"Formation '{formation.intitule}' créée avec succès!")
                return redirect('formations:liste_formations')
                
            except Exception as e:
                messages.error(request, f"Erreur lors de la création: {str(e)}")
    
    # Données pour le formulaire
    competences = Competence.objects.all()
    if hasattr(request, 'client') and request.client:
        competences = competences.filter(client=request.client)
    
    context = {
        'modalites': CatalogueFormation.MODALITES,
        'types_formation': CatalogueFormation.TYPES,
        'modes_evaluation': CatalogueFormation.MODES_EVALUATION,  # Ajoute cette ligne
        'competences': competences,
    }
    return render(request, 'formations/creer_formation.html', context)

@login_required
def modifier_formation(request, formation_id):
    """Modifie une formation existante"""
    formation = get_object_or_404(CatalogueFormation, id=formation_id)
    
    # Vérifier les permissions (admin client ne peut modifier que ses formations)
    if hasattr(request, 'client') and request.client and formation.client != request.client:
        messages.error(request, "Vous n'avez pas la permission de modifier cette formation.")
        return redirect('formations:liste_formations')
    
    if request.method == 'POST':
        # Vérifier si c'est une création de compétence
        if 'creer_competence' in request.POST:
            try:
                nom_competence = request.POST.get('nom_competence')
                description_competence = request.POST.get('description_competence')
                
                if nom_competence:
                    competence = Competence.objects.create(
                        nom=nom_competence,
                        description=description_competence,
                        client=request.client if hasattr(request, 'client') and request.client else formation.client
                    )
                    messages.success(request, f"Compétence '{competence.nom}' créée avec succès!")
                    # Recharger la page pour afficher la nouvelle compétence
                    return redirect('formations:modifier_formation', formation_id=formation_id)
                    
            except Exception as e:
                messages.error(request, f"Erreur création compétence: {str(e)}")
        
        # Sinon, c'est une modification de formation
        else:
            try:
                formation.intitule = request.POST['intitule']
                formation.description = request.POST['description']
                formation.duree_jours = request.POST['duree_jours']
                formation.modalite = request.POST['modalite']
                formation.type_formation = request.POST['type_formation']
                formation.public_cible = request.POST['public_cible']
                formation.prerequis = request.POST.get('prerequis', '')
                formation.situation_problematique = request.POST.get('situation_problematique', '')
                formation.resultats_attendus = request.POST.get('resultats_attendus', '')
                formation.contenu_formation = request.POST.get('contenu_formation', '')
                formation.methodologie = request.POST.get('methodologie', '')
                formation.mode_evaluation = request.POST.get('mode_evaluation', '')
                formation.mode_evaluation_autre = request.POST.get('mode_evaluation_autre', '')
                formation.materiel_requis = request.POST.get('materiel_requis', '')
                formation.save()
                
                # Mettre à jour les compétences
                competences_ids = request.POST.getlist('competences_visees')
                formation.competences_visees.set(competences_ids)
                
                messages.success(request, f"Formation '{formation.intitule}' modifiée avec succès!")
                return redirect('formations:liste_formations')
                
            except Exception as e:
                messages.error(request, f"Erreur lors de la modification: {str(e)}")
    
    competences = Competence.objects.all()
    if hasattr(request, 'client') and request.client:
        competences = competences.filter(client=request.client)
    else:
        competences = competences.filter(client=formation.client)
    
    context = {
        'formation': formation,
        'modalites': CatalogueFormation.MODALITES,
        'types_formation': CatalogueFormation.TYPES,
        'modes_evaluation': CatalogueFormation.MODES_EVALUATION,
        'competences': competences,
        'competences_selectionnees': formation.competences_visees.values_list('id', flat=True)
    }
    return render(request, 'formations/modifier_formation.html', context)


@login_required
def supprimer_formation(request, formation_id):
    """Supprime une formation"""
    formation = get_object_or_404(CatalogueFormation, id=formation_id)
    
    # Vérifier les permissions
    if hasattr(request, 'client') and request.client and formation.client != request.client:
        messages.error(request, "Vous n'avez pas la permission de supprimer cette formation.")
        return redirect('formations:liste_formations')
    
    if request.method == 'POST':
        nom_formation = formation.intitule
        formation.delete()
        messages.success(request, f"Formation '{nom_formation}' supprimée avec succès!")
        return redirect('formations:liste_formations')
    
    return render(request, 'formations/supprimer_formation.html', {'formation': formation})

@login_required
def detail_formation(request, formation_id):
    """Affiche le détail d'une formation"""
    formation = get_object_or_404(CatalogueFormation, id=formation_id)
    
    # Vérifier les permissions
    if hasattr(request, 'client') and request.client and formation.client != request.client:
        messages.error(request, "Vous n'avez pas la permission de voir cette formation.")
        return redirect('formations:liste_formations')
    
    sessions = SessionFormation.objects.filter(formation=formation)
    
    context = {
        'formation': formation,
        'sessions': sessions
    }
    return render(request, 'formations/detail_formation.html', context)