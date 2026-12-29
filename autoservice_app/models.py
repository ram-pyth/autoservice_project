from django.db import models

# Create your models here.
from django.db import models


class Klientas(models.Model):
    vardas = models.CharField(max_length=100)
    pavarde = models.CharField(max_length=100)
    telefono_numeris = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return f"{self.vardas} {self.pavarde}"

    class Meta:
        verbose_name = "klientas"
        verbose_name_plural = "klientai"


class Automobilis(models.Model):
    marke = models.CharField(max_length=100)
    modelis = models.CharField(max_length=100)
    metai = models.IntegerField(null=True, blank=True)
    valstybinis_numeris = models.CharField(max_length=10, null=True, blank=True)
    VIN_kodas = models.CharField(max_length=17, null=True, blank=True)
    klientas = models.ForeignKey(
        to=Klientas,
        on_delete=models.CASCADE,
        related_name="automobiliai",
    )

    def __str__(self):
        return f"{self.marke} {self.modelis}"

    class Meta:
        verbose_name = "automobilis"
        verbose_name_plural = "automobiliai"


class Uzsakymas(models.Model):
    data = models.DateField(null=True, blank=True)
    STATUSAS = (
            ('p', 'Priimtas'),
            ('t', 'Taisomas'),
            ('g', 'Galima paimti'),
            ('a', 'Atiduotas')
    )

    statusas = models.CharField(max_length=1, choices=STATUSAS, default='p', blank=True)

    automobilis = models.ForeignKey(
        Automobilis,
        on_delete=models.CASCADE,
        related_name="uzsakymai",
    )

    def total(self):
        res = [eilute.line_sum() for eilute in self.paslaugoseilute_set.all()]  # class PaslaugosEilute -> paslaugoseilute_set
        return sum(res)


    def __str__(self):
        return f"Užsakymas {self.pk} pakeistas"

    class Meta:
        verbose_name = "užsakymas"
        verbose_name_plural = "užsakymai"


class Paslauga(models.Model):
    pavadinimas = models.CharField(max_length=150, null=True, blank=True)
    kaina = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.pavadinimas

    class Meta:
        verbose_name = "paslauga"
        verbose_name_plural = "paslaugos"


class PaslaugosEilute(models.Model):
    kiekis = models.IntegerField(null=True, blank=True)
    uzsakymas = models.ForeignKey(
        to=Uzsakymas,
        on_delete=models.CASCADE,
        # related_name="eilutes",
    )
    paslauga = models.ForeignKey(
        to=Paslauga,
        on_delete=models.CASCADE,
    )

    def line_sum(self):
        return self.kiekis * self.paslauga.kaina

    def __str__(self):
        return f"{self.paslauga} × {self.kiekis}"

    class Meta:
        verbose_name = "paslaugos eilutė"
        verbose_name_plural = "paslaugų eilutės"
