from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from .models import *
from .forms import *

# Registrasiýa
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Musteri.objects.create(
                user=user,
                ady=form.cleaned_data.get('first_name'),
                familiyasy=form.cleaned_data.get('last_name'),
                telefon=form.cleaned_data.get('telefon', '')
            )
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)
            messages.success(request, 'Üstünlikli registrasiýa boldyňyz!')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form})

# Giriş
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Ýalňyş ulanyjy ady ýa-da parol')
    return render(request, 'login.html')

# Çykyş
def logout_view(request):
    logout(request)
    return redirect('login')

# Baş sahypa
@login_required
def dashboard(request):
    context = {'is_admin': request.user.is_staff}
    
    # Eger admin bolsa ähli maglumatlary görkez
    if request.user.is_staff:
        zakaz_sany = Zakaz.objects.filter(durum='garasylyar').count()
        tayyar_sany = TayyarEsik.objects.count()
        musteri_sany = Musteri.objects.count()
        indiki_tikmeli_sany = IndikiTikmeliEsik.objects.filter(bahasy=0).count()
        sohy_zakazlar = Zakaz.objects.order_by('-doredilen_sene')[:5]
        
        # Admin üçin okalman bildirişler sany - wagtlaýyn 0
        okalman_bildirishler = 0  # Bildirish modeli ýok
        # okalman_bildirishler = Bildirish.objects.filter(okaldy=False).count()
        
        context.update({
            'zakaz_sany': zakaz_sany,
            'tayyar_sany': tayyar_sany,
            'musteri_sany': musteri_sany,
            'indiki_tikmeli_sany': indiki_tikmeli_sany,
            'sohy_zakazlar': sohy_zakazlar,
            'okalman_bildirishler': okalman_bildirishler,
        })
    else:
        # Adaty ulanyjy diňe öz maglumatlaryny görýär
        musteri = Musteri.objects.filter(user=request.user).first()
        if musteri:
            zakaz_sany = Zakaz.objects.filter(musteri=musteri, durum='garasylyar').count()
            sohy_zakazlar = Zakaz.objects.filter(musteri=musteri).order_by('-doredilen_sene')[:5]
            indiki_tikmeli_sany = IndikiTikmeliEsik.objects.filter(musteri=musteri, bahasy=0).count()
            garasylyan_teklpler_sany = 0
        else:
            zakaz_sany = 0
            sohy_zakazlar = []
            indiki_tikmeli_sany = 0
            garasylyan_teklpler_sany = 0
        
        tayyar_sany = TayyarEsik.objects.count()
        
        context.update({
            'zakaz_sany': zakaz_sany,
            'tayyar_sany': tayyar_sany,
            'indiki_tikmeli_sany': indiki_tikmeli_sany,
            'sohy_zakazlar': sohy_zakazlar,
            'garasylyan_teklpler_sany': garasylyan_teklpler_sany,
        })
    
    return render(request, 'dashboard.html', context)

# Ulanyjynyň öz maglumatlary
@login_required
def oz_maglumatlarym(request):
    """Adaty ulanyjylar diňe öz maglumatlaryny görüp biler"""
    musteri = get_object_or_404(Musteri, user=request.user)
    
    zakazlar = Zakaz.objects.filter(musteri=musteri).order_by('-doredilen_sene')
    indiki_esikler = IndikiTikmeliEsik.objects.filter(musteri=musteri).order_by('-doredilen_sene')
    
    context = {
        'musteri': musteri,
        'zakazlar': zakazlar,
        'indiki_esikler': indiki_esikler,
        'is_admin': request.user.is_staff
    }
    return render(request, 'oz_maglumatlarym.html', context)

# Zakazlar
@login_required
def zakaz_listesi(request):
    if request.user.is_staff:
        # Admin ähli zakazlary görýär
        zakazlar = Zakaz.objects.all().order_by('-doredilen_sene')
    else:
        # Adaty ulanyjy diňe öz zakazlaryny görýär
        musteri = get_object_or_404(Musteri, user=request.user)
        zakazlar = Zakaz.objects.filter(musteri=musteri).order_by('-doredilen_sene')
    
    return render(request, 'zakaz_list.html', {
        'zakazlar': zakazlar, 
        'is_admin': request.user.is_staff
    })

@login_required
def zakaz_detail(request, pk):
    zakaz = get_object_or_404(Zakaz, pk=pk)
    
    # Ulanyjynyň rugsadyny barla
    if not request.user.is_staff and zakaz.musteri.user != request.user:
        messages.error(request, 'Bu zakaza girmäge rugsadyňyz ýok!')
        return redirect('zakaz_list')
    
    return render(request, 'zakaz_detail.html', {
        'zakaz': zakaz, 
        'is_admin': request.user.is_staff
    })

@login_required
def zakaz_create(request):
    # Adaty ulanyjy üçin baha meýdanyny aýyr
    if request.method == 'POST':
        form = ZakazForm(request.POST, user=request.user)
        if form.is_valid():
            zakaz = form.save(commit=False)
            
            # Adaty ulanyjy bolsa, bahany 0 goý
            if not request.user.is_staff:
                zakaz.umumy_baha = 0
                zakaz.durum = 'garasylyar'  # Başda garaşylýar ýagdaýynda
            
            zakaz.save()
            messages.success(request, 'Zakaz üstünlikli goşuldy! Admin tarapyndan baha belleniler.')
            return redirect('zakaz_detail', pk=zakaz.pk)
    else:
        form = ZakazForm(user=request.user)
    
    return render(request, 'zakaz_form.html', {
        'form': form, 
        'title': 'Täze Zakaz', 
        'is_admin': request.user.is_staff
    })

@login_required
def zakaz_update(request, pk):
    zakaz = get_object_or_404(Zakaz, pk=pk)
    
    # Rugsat barlagy
    if not request.user.is_staff and zakaz.musteri.user != request.user:
        messages.error(request, 'Bu zakazy üýtgetmäge rugsadyňyz ýok!')
        return redirect('zakaz_list')
    
    if request.method == 'POST':
        form = ZakazForm(request.POST, instance=zakaz, user=request.user)
        if form.is_valid():
            zakaz = form.save(commit=False)
            
            # Adaty ulanyjy bahany üýtgedip bilmez
            if not request.user.is_staff:
                zakaz.umumy_baha = Zakaz.objects.get(pk=pk).umumy_baha
            
            zakaz.save()
            messages.success(request, 'Zakaz üstünlikli üýtgedildi!')
            return redirect('zakaz_detail', pk=zakaz.pk)
    else:
        form = ZakazForm(instance=zakaz, user=request.user)
    
    return render(request, 'zakaz_form.html', {
        'form': form, 
        'title': 'Zakaz üýtgetmek', 
        'is_admin': request.user.is_staff
    })

@staff_member_required  # Diňe admin üçin
def zakaz_delete(request, pk):
    zakaz = get_object_or_404(Zakaz, pk=pk)
    
    if request.method == 'POST':
        zakaz.delete()
        messages.success(request, 'Zakaz pozuldy!')
        return redirect('zakaz_list')
    
    return render(request, 'zakaz_confirm_delete.html', {'obj': zakaz})

# Taýýar eşikler - hemme ulanyjy görüp bilýär
@login_required
def tayyar_esik_listesi(request):
    esikler = TayyarEsik.objects.all()
    return render(request, 'tayyar_esik_list.html', {
        'esikler': esikler, 
        'is_admin': request.user.is_staff
    })

@login_required
def tayyar_esik_detail(request, pk):
    esik = get_object_or_404(TayyarEsik, pk=pk)
    return render(request, 'tayyar_esik_detail.html', {
        'esik': esik, 
        'is_admin': request.user.is_staff
    })

@staff_member_required  # Diňe admin üçin
def tayyar_esik_create(request):
    if request.method == 'POST':
        form = TayyarEsikForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Taýýar eşik goşuldy!')
            return redirect('tayyar_esik_list')
    else:
        form = TayyarEsikForm()
    
    return render(request, 'tayyar_esik_form.html', {
        'form': form, 
        'title': 'Täze Taýýar Eşik'
    })

@staff_member_required  # Diňe admin üçin
def tayyar_esik_bermek(request, pk):
    esik = get_object_or_404(TayyarEsik, pk=pk)
    
    if request.method == 'POST':
        musteri_id = request.POST.get('musteri')
        musteri = get_object_or_404(Musteri, pk=musteri_id)
        
        # Eşigi müşderä bermek
        EsikMusteri.objects.create(esik=esik, musteri=musteri)
        
        # Eşigiň mukdaryny 1 azalt
        if esik.mukdary > 0:
            esik.mukdary -= 1
            esik.save()
            
        messages.success(request, f'Eşik {musteri.ady} {musteri.familiyasy}-a berildi!')
        return redirect('tayyar_esik_detail', pk=esik.pk)
    
    musteriler = Musteri.objects.all()
    return render(request, 'tayyar_esik_bermek.html', {
        'esik': esik, 
        'musteriler': musteriler
    })

# Indiki tikmeli eşikler - DIŇE ADMIN ÜÇİN
@staff_member_required
def indiki_tikmeli_listesi(request):
    esikler = IndikiTikmeliEsik.objects.all().order_by('-doredilen_sene')
    # Baha goýulmadyk eşikleri aýratyn görkez
    bahasyz_esikler = esikler.filter(bahasy=0)
    
    return render(request, 'indiki_tikmeli_list.html', {
        'esikler': esikler, 
        'bahasyz_esikler': bahasyz_esikler
    })

@staff_member_required
def indiki_tikmeli_detail(request, pk):
    esik = get_object_or_404(IndikiTikmeliEsik, pk=pk)
    return render(request, 'indiki_tikmeli_detail.html', {'esik': esik})

@staff_member_required
def indiki_tikmeli_create(request):
    if request.method == 'POST':
        form = IndikiTikmeliEsikForm(request.POST)
        if form.is_valid():
            indiki_esik = form.save(commit=False)
            indiki_esik.bahasy = 0  # Başlangyçda baha 0
            indiki_esik.save()
            messages.success(request, 'Indiki tikmeli eşik goşuldy!')
            return redirect('indiki_tikmeli_list')
    else:
        form = IndikiTikmeliEsikForm()
    
    return render(request, 'indiki_tikmeli_form.html', {
        'form': form, 
        'title': 'Täze Indiki Tikmeli Eşik'
    })

@staff_member_required
def indiki_tikmeli_baha_belle(request, pk):
    """Indiki tikmeli eşige baha bellemek"""
    esik = get_object_or_404(IndikiTikmeliEsik, pk=pk)
    
    if request.method == 'POST':
        baha = request.POST.get('bahasy')
        if baha:
            esik.bahasy = baha
            esik.save()
            messages.success(request, f'{esik.esik_ady} eşige baha bellendi!')
            return redirect('indiki_tikmeli_list')
    
    return render(request, 'indiki_tikmeli_baha_belle.html', {'esik': esik})
@staff_member_required
def indiki_tikmeli_edit(request, pk):
    esik = get_object_or_404(IndikiTikmeliEsik, pk=pk)
    
    if request.method == 'POST':
        form = IndikiTikmeliEsikForm(request.POST, instance=esik)
        if form.is_valid():
            form.save()
            messages.success(request, 'Eşik üýtgedildi!')
            return redirect('indiki_tikmeli_list')
    else:
        form = IndikiTikmeliEsikForm(instance=esik)
    
    return render(request, 'indiki_tikmeli_form.html', {
        'form': form,
        'title': 'Eşik üýtgetmek'
    })

# Müşderiler - DIŇE ADMIN ÜÇİN
@staff_member_required
def musteri_listesi(request):
    musteriler = Musteri.objects.all()
    return render(request, 'musteri_list.html', {'musteriler': musteriler})

@staff_member_required
def musteri_detail(request, pk):
    musteri = get_object_or_404(Musteri, pk=pk)
    
    zakazlar = Zakaz.objects.filter(musteri=musteri).order_by('-doredilen_sene')
    alnan_esikler = EsikMusteri.objects.filter(musteri=musteri).order_by('-berlen_sene')
    indiki_esikler = IndikiTikmeliEsik.objects.filter(musteri=musteri).order_by('-doredilen_sene')
    
    context = {
        'musteri': musteri,
        'zakazlar': zakazlar,
        'alnan_esikler': alnan_esikler,
        'indiki_esikler': indiki_esikler
    }
    return render(request, 'musteri_detail.html', context)

@staff_member_required
def musteri_create(request):
    if request.method == 'POST':
        form = MusteriForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Müşderi goşuldy!')
            return redirect('musteri_list')
    else:
        form = MusteriForm()
    
    return render(request, 'musteri_form.html', {
        'form': form, 
        'title': 'Täze Müşderi'
    })