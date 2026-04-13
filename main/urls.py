"""
main programmasy üçin URL konfigurasiýasy
"""
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    # Registrasiýa we giriş
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    
    # Baş sahypa
    path('', views.login_view, name='login'),
    
    # Ulanyjynyň öz maglumatlary
    path('maglumatlarym/', views.oz_maglumatlarym, name='oz_maglumatlarym'),
    
    # Zakazlar
    path('zakazlar/', views.zakaz_listesi, name='zakaz_list'),
    path('zakaz/<int:pk>/', views.zakaz_detail, name='zakaz_detail'),
    path('zakaz/create/', views.zakaz_create, name='zakaz_create'),
    path('zakaz/<int:pk>/update/', views.zakaz_update, name='zakaz_update'),
    path('zakaz/<int:pk>/delete/', views.zakaz_delete, name='zakaz_delete'),
    
    # Taýýar eşikler
    path('tayyar-esikler/', views.tayyar_esik_listesi, name='tayyar_esik_list'),
    path('tayyar-esik/<int:pk>/', views.tayyar_esik_detail, name='tayyar_esik_detail'),
    path('tayyar-esik/create/', views.tayyar_esik_create, name='tayyar_esik_create'),
    path('tayyar-esik/<int:pk>/bermek/', views.tayyar_esik_bermek, name='tayyar_esik_bermek'),
    
    # Indiki tikmeli eşikler (DIŇE ADMIN)
    path('indiki-tikmeli/', views.indiki_tikmeli_listesi, name='indiki_tikmeli_list'),
    path('indiki-tikmeli/<int:pk>/', views.indiki_tikmeli_detail, name='indiki_tikmeli_detail'),
    path('indiki-tikmeli/create/', views.indiki_tikmeli_create, name='indiki_tikmeli_create'),
    path('indiki-tikmeli/<int:pk>/baha-belle/', views.indiki_tikmeli_baha_belle, name='indiki_tikmeli_baha_belle'),
    
    # Müşderiler (DIŇE ADMIN)
    path('musteriler/', views.musteri_listesi, name='musteri_list'),
    path('musteri/<int:pk>/', views.musteri_detail, name='musteri_detail'),
    path('musteri/create/', views.musteri_create, name='musteri_create'),
]

# Surat ýüklemek üçin (diňe development ýagdaýynda)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)