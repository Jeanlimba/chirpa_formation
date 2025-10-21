from django.db import models

class BudgetFormation(models.Model):
    annee = models.IntegerField()
    departement = models.ForeignKey('employes.Departement', on_delete=models.CASCADE)
    montant_alloue = models.DecimalField(max_digits=12, decimal_places=2)
    montant_consomme = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    class Meta:
        unique_together = ('annee', 'departement')

class DepenseFormation(models.Model):
    CATEGORIES = [
        ('F', 'Formateur'), ('L', 'Location salle'), ('M', 'Matériel'),
        ('D', 'Déplacement'), ('R', 'Restauration'), ('A', 'Autre'),
    ]
    
    session = models.ForeignKey('formations.SessionFormation', on_delete=models.CASCADE)
    categorie = models.CharField(max_length=1, choices=CATEGORIES)
    description = models.CharField(max_length=200)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_depense = models.DateField()
    justificatif = models.FileField(upload_to='justificatifs/', blank=True)