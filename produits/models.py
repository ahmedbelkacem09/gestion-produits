from django.db import models

class Produit(models.Model):
    nom = models.CharField(max_length=200)
    categorie = models.CharField(max_length=100)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    quantite = models.IntegerField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.nom
