from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def tableau_bord_budget(request):
    return render(request, 'budget/tableau_bord.html', {})