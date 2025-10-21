from django.db import models

class EvaluationFormation(models.Model):
    inscription = models.OneToOneField('formations.Inscription', on_delete=models.CASCADE)
    satisfaction = models.IntegerField(help_text="Note de 1 à 5")  # 1-5
    acquis_competences = models.BooleanField(default=False)
    commentaire = models.TextField(blank=True)
    date_evaluation = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Évaluation {self.inscription}"

class ROIFormation(models.Model):
    session = models.OneToOneField('formations.SessionFormation', on_delete=models.CASCADE)
    gains_productivite = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    reduction_erreurs = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    satisfaction_employes = models.IntegerField(default=0)
    date_calcul = models.DateField(auto_now_add=True)