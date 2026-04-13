from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Müşderi modeli
class Musteri(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    ady = models.CharField(max_length=100)
    familiyasy = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    adres = models.TextField(blank=True, null=True)
    doredilen_sene = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.ady} {self.familiyasy}"

# Tayyar eşik modeli
class TayyarEsik(models.Model):
    ady = models.CharField(max_length=200)
    surat = models.ImageField(upload_to='esikler/', blank=True, null=True)
    bahasy = models.DecimalField(max_digits=10, decimal_places=2)
    olcegi = models.CharField(max_length=50)
    rengi = models.CharField(max_length=50)
    mukdary = models.IntegerField(default=1)
    musteriler = models.ManyToManyField(Musteri, through='EsikMusteri')
    doredilen_sene = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.ady

# Eşik - Müşderi ara modeli
class EsikMusteri(models.Model):
    esik = models.ForeignKey(TayyarEsik, on_delete=models.CASCADE)
    musteri = models.ForeignKey(Musteri, on_delete=models.CASCADE)
    berlen_sene = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Eşik - Müşderi baglanyşygy"

# Zakaz modeli
class Zakaz(models.Model):
    DURUM = [
        ('garasylyar', 'Garaşylýar'),
        ('islenyar', 'Işlenýär'),
        ('tayyar', 'Taýýar'),
        ('gowsurildi', 'Gowşuryldy'),
    ]
    
    musteri = models.ForeignKey(Musteri, on_delete=models.CASCADE)
    esik_ady = models.CharField(max_length=200)
    olcegi = models.CharField(max_length=50)
    rengi = models.CharField(max_length=50)
    mata_gornushi = models.CharField(max_length=200)
    mukdary = models.IntegerField(default=1)
    umumy_baha = models.DecimalField(max_digits=10, decimal_places=2)
    durum = models.CharField(max_length=20, choices=DURUM, default='garasylyar')
    doredilen_sene = models.DateTimeField(auto_now_add=True)
    tayyar_sene = models.DateTimeField(null=True, blank=True)
    bellik = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.musteri.ady} - {self.esik_ady}"

# Indiki tikmeli eşikler
class IndikiTikmeliEsik(models.Model):
    musteri = models.ForeignKey(Musteri, on_delete=models.CASCADE)
    esik_ady = models.CharField(max_length=200)
    olcegi = models.CharField(max_length=50)
    rengi = models.CharField(max_length=50)
    mata_gornushi = models.CharField(max_length=200)
    mukdary = models.IntegerField(default=1)
    bahasy = models.DecimalField(max_digits=10, decimal_places=2)
    bellik = models.TextField(blank=True, null=True)
    doredilen_sene = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.musteri.ady} - {self.esik_ady}"
