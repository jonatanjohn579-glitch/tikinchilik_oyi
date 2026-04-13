from django.contrib import admin
from .models import *

@admin.register(Musteri)
class MusteriAdmin(admin.ModelAdmin):
    list_display = ['ady', 'familiyasy', 'telefon', 'doredilen_sene']
    search_fields = ['ady', 'familiyasy', 'telefon']

@admin.register(TayyarEsik)
class TayyarEsikAdmin(admin.ModelAdmin):
    list_display = ['ady', 'bahasy', 'mukdary', 'doredilen_sene']
    list_filter = ['rengi', 'olcegi']

@admin.register(Zakaz)
class ZakazAdmin(admin.ModelAdmin):
    list_display = ['esik_ady', 'musteri', 'durum', 'doredilen_sene']
    list_filter = ['durum']

@admin.register(IndikiTikmeliEsik)
class IndikiTikmeliEsikAdmin(admin.ModelAdmin):
    list_display = ['esik_ady', 'musteri', 'doredilen_sene']

admin.site.register(EsikMusteri)