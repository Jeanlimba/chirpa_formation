from django.db import models
from employes.models import Competence, Employe
from clients.models import Client
from employes.managers import FormationManager
from .managers import FormationManager

class CatalogueFormation(models.Model):
    MODALITES = [
        ('P', 'Présentiel'),
        ('D', 'Distanciel'),
        ('M', 'Mixte'),
    ]
    
    TYPES = [
        ('I', 'Interne'),
        ('E', 'Externe'),
        ('C', 'Certifiante'),
        ('O', 'Obligatoire'),
    ]
    
    MODES_EVALUATION = [
        ('QCM', 'Questionnaire à choix multiple'),
        ('GRILLE', 'Grille d\'évaluation'),
        ('OBSERVATION', 'Observation de la mise en pratique'),
        ('PRATIQUE', 'Évaluation pratique'),
        ('AUTRE', 'Autre'),
    ]
    
    # Informations de base
    intitule = models.CharField(max_length=200)
    description = models.TextField()
    duree_jours = models.IntegerField()
    modalite = models.CharField(max_length=1, choices=MODALITES)
    type_formation = models.CharField(max_length=1, choices=TYPES)
    competences_visees = models.ManyToManyField('employes.Competence')
    public_cible = models.TextField()
    prerequis = models.TextField(blank=True)
    client = models.ForeignKey('clients.Client', on_delete=models.CASCADE)
    
    # Nouveaux champs détaillés
    situation_problematique = models.TextField(
        blank=True,
        verbose_name="Situation à améliorer",
        help_text="Pourquoi a-t-on besoin de cette formation ? Quelles améliorations attendues ?"
    )
    
    resultats_attendus = models.TextField(
        blank=True,
        verbose_name="Résultats attendus",
        help_text="Qu'est-ce que l'employé pourra accomplir après la formation ? Performance attendue ?"
    )
    
    contenu_formation = models.TextField(
        blank=True,
        verbose_name="Contenu de la formation",
        help_text="Thèmes à couvrir, notions à maîtriser"
    )
    
    methodologie = models.TextField(
        blank=True,
        verbose_name="Méthodologie retenue",
        help_text="Méthodes d'enseignement (exposé, démonstration, étude de cas, jeu de rôle, etc.)"
    )
    
    mode_evaluation = models.CharField(
        max_length=20,
        choices=MODES_EVALUATION,
        blank=True,
        verbose_name="Mode d'évaluation"
    )
    
    mode_evaluation_autre = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="Autre mode d'évaluation"
    )
    
    materiel_requis = models.TextField(
        blank=True,
        verbose_name="Matériel requis",
        help_text="Équipements ou outils nécessaires pour la formation"
    )
    
    # Pour les formations externes
    organisme_formateur = models.ForeignKey(
        'OrganismeFormateur',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Organisme formateur (externe)"
    )
    
    objects = FormationManager()
    
    def __str__(self):
        return self.intitule
    
    @property
    def est_interne(self):
        return self.type_formation == 'I'
    
    @property
    def est_externe(self):
        return self.type_formation == 'E'
    
    class Meta:
        verbose_name = "Catalogue de formation"
        verbose_name_plural = "Catalogue des formations"

class OrganismeFormateur(models.Model):
    """Organismes de formation externes"""
    TYPE_ORGANISME = [
        ('CENTRE', 'Centre de formation'),
        ('INDIVIDU', 'Formateur individuel'),
        ('CABINET', 'Cabinet conseil'),
    ]
    
    nom = models.CharField(max_length=200)
    type_organisme = models.CharField(max_length=20, choices=TYPE_ORGANISME)
    siret = models.CharField(max_length=14, blank=True)
    expertise = models.TextField(help_text="Domaines d'expertise")
    contact_nom = models.CharField(max_length=100, blank=True)
    contact_prenom = models.CharField(max_length=100, blank=True)
    email = models.EmailField()
    telephone = models.CharField(max_length=20)
    adresse = models.TextField()
    site_web = models.URLField(blank=True)
    actif = models.BooleanField(default=True)
    client = models.ForeignKey('clients.Client', on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.nom} ({self.get_type_organisme_display()})"
    
    @property
    def nom_complet(self):
        if self.type_organisme == 'INDIVIDU':
            return f"{self.contact_prenom} {self.contact_nom}"
        return self.nom
    
    class Meta:
        verbose_name = "Organisme formateur"
        verbose_name_plural = "Organismes formateurs"

class Formateur(models.Model):
    TYPE_FORMATEUR = [
        ('I', 'Interne'),
        ('E', 'Externe'),
    ]
    
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()
    telephone = models.CharField(max_length=20)
    type_formateur = models.CharField(max_length=1, choices=TYPE_FORMATEUR)
    employe = models.OneToOneField(Employe, on_delete=models.SET_NULL, null=True, blank=True)
    specialite = models.CharField(max_length=200, blank=True)
    organisme = models.CharField(max_length=100, blank=True)
    tarif_horaire = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    competences = models.ManyToManyField(Competence)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    actif = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.get_type_formateur_display()})"
    
    @property
    def nom_complet(self):
        return f"{self.prenom} {self.nom}"
    
    class Meta:
        verbose_name = "Formateur"
        verbose_name_plural = "Formateurs"

class SessionFormation(models.Model):
    STATUTS = [
        ('P', 'Planifiée'),
        ('C', 'Confirmée'),
        ('E', 'En cours'),
        ('T', 'Terminée'),
        ('A', 'Annulée'),
    ]
    
    formation = models.ForeignKey(CatalogueFormation, on_delete=models.CASCADE)
    formateur = models.ForeignKey(Formateur, on_delete=models.CASCADE)
    date_debut = models.DateTimeField()
    date_fin = models.DateTimeField()
    lieu = models.CharField(max_length=200)
    capacite_max = models.IntegerField(default=20)
    statut = models.CharField(max_length=1, choices=STATUTS, default='P')
    cout_estime = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.formation.intitule} - {self.date_debut.strftime('%d/%m/%Y')}"
    
    @property
    def participants_count(self):
        return self.inscription_set.filter(statut__in=['I', 'P']).count()
    
    class Meta:
        verbose_name = "Session de formation"
        verbose_name_plural = "Sessions de formation"

class Inscription(models.Model):
    STATUTS = [
        ('I', 'Inscrit'),
        ('P', 'Présent'),
        ('A', 'Absent'),
        ('D', 'Abandon'),
    ]
    
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE)
    session = models.ForeignKey(SessionFormation, on_delete=models.CASCADE)
    date_inscription = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(max_length=1, choices=STATUTS, default='I')
    
    class Meta:
        unique_together = ('employe', 'session')
        verbose_name = "Inscription"
        verbose_name_plural = "Inscriptions"
    
    def __str__(self):
        return f"{self.employe} - {self.session}"