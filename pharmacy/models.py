from django.db import models

class Medicine(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва препарату")
    batch = models.CharField(max_length=50, verbose_name="Партія")
    expiry_date = models.DateField(verbose_name="Термін придатності")
    quantity = models.IntegerField(verbose_name="Кількість")

    def __str__(self):
        return self.name