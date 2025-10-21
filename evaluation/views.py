from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def tableau_bord_evaluations(request):
    return render(request, 'evaluations/tableau_bord.html', {})