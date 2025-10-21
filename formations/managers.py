from django.db import models

class FormationManager(models.Manager):
    def pour_client(self, client):
        return self.filter(client=client)
    
    def disponibles(self):
        return self.filter(client__actif=True)
    
    def internes(self):
        return self.filter(type_formation='I')
    
    def externes(self):
        return self.filter(type_formation='E')
    
    def certifiantes(self):
        return self.filter(type_formation='C')