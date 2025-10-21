from django.db import models

class EmployeManager(models.Manager):
    def pour_client(self, client):
        return self.filter(client=client)
    
    def actifs(self):
        return self.filter(client__actif=True)

class FormationManager(models.Manager):
    def pour_client(self, client):
        return self.filter(client=client)
    
    def disponibles(self):
        return self.filter(client__actif=True)