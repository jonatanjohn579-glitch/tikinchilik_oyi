# main/forms.py (düzedilen görnüşi)

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import *

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(label='Email', required=True, 
                            widget=forms.EmailInput(attrs={'class': 'form-control'}))
    first_name = forms.CharField(max_length=100, label='Ady',
                                widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(max_length=100, label='Familiýasy',
                               widget=forms.TextInput(attrs={'class': 'form-control'}))
    telefon = forms.CharField(max_length=20, label='Telefon belgi',
                             widget=forms.TextInput(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']
        labels = {
            'username': 'Ulanyjy ady',
            'password1': 'Parol',
            'password2': 'Paroly tassykla',
        }
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'password1': forms.PasswordInput(attrs={'class': 'form-control'}),
            'password2': forms.PasswordInput(attrs={'class': 'form-control'}),
        }

class ZakazForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        # Eger ulanyjy admin däl bolsa, baha meýdanyny aýyr we durum meýdanyny aýyr
        if user and not user.is_staff:
            self.fields.pop('umumy_baha', None)
            self.fields.pop('durum', None)
            # Müşderi meýdanyny diňe öz müşderisine çäklendir
            self.fields['musteri'].queryset = Musteri.objects.filter(user=user)
            self.fields['musteri'].empty_label = None
        
        # Ähli meýdanlara form-control class goş
        for field_name, field in self.fields.items():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-control'
    
    class Meta:
        model = Zakaz
        fields = ['musteri', 'esik_ady', 'olcegi', 'rengi', 'mata_gornushi', 
                  'mukdary', 'umumy_baha', 'durum', 'bellik']
        widgets = {
            'bellik': forms.Textarea(attrs={'rows': 3}),
        }
        labels = {
            'musteri': 'Müşderi',
            'esik_ady': 'Eşigiň ady',
            'olcegi': 'Ölçegi',
            'rengi': 'Reňki',
            'mata_gornushi': 'Matanyň görnüşi',
            'mukdary': 'Sany',
            'umumy_baha': 'Jemi bahasy (manat)',
            'durum': 'Ýagdaýy',
            'bellik': 'Bellik',
        }

class TayyarEsikForm(forms.ModelForm):
    class Meta:
        model = TayyarEsik
        fields = ['ady', 'surat', 'bahasy', 'olcegi', 'rengi', 'mukdary']
        widgets = {
            'ady': forms.TextInput(attrs={'class': 'form-control'}),
            'bahasy': forms.NumberInput(attrs={'class': 'form-control'}),
            'olcegi': forms.TextInput(attrs={'class': 'form-control'}),
            'rengi': forms.TextInput(attrs={'class': 'form-control'}),
            'mukdary': forms.NumberInput(attrs={'class': 'form-control'}),
            'surat': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'ady': 'Eşigiň ady',
            'surat': 'Suraty',
            'bahasy': 'Bahasy (manat)',
            'olcegi': 'Ölçegi',
            'rengi': 'Reňki',
            'mukdary': 'Sany',
        }

class IndikiTikmeliEsikForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Ähli meýdanlara form-control class goş
        for field_name, field in self.fields.items():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-control'
        
        # Baha meýdanyny hökmany däl et (soň goşular)
        self.fields['bahasy'].required = False
        self.fields['bahasy'].widget.attrs['readonly'] = True
        self.fields['bahasy'].help_text = 'Baha soň bellener'
    
    class Meta:
        model = IndikiTikmeliEsik
        fields = ['musteri', 'esik_ady', 'olcegi', 'rengi', 'mata_gornushi', 
                  'mukdary', 'bahasy', 'bellik']
        widgets = {
            'bellik': forms.Textarea(attrs={'rows': 3}),
        }
        labels = {
            'musteri': 'Müşderi',
            'esik_ady': 'Eşigiň ady',
            'olcegi': 'Ölçegi',
            'rengi': 'Reňki',
            'mata_gornushi': 'Matanyň görnüşi',
            'mukdary': 'Sany',
            'bahasy': 'Bahasy (manat)',
            'bellik': 'Bellik',
        }

class MusteriForm(forms.ModelForm):
    class Meta:
        model = Musteri
        fields = ['ady', 'familiyasy', 'telefon', 'adres']
        widgets = {
            'ady': forms.TextInput(attrs={'class': 'form-control'}),
            'familiyasy': forms.TextInput(attrs={'class': 'form-control'}),
            'telefon': forms.TextInput(attrs={'class': 'form-control'}),
            'adres': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
        labels = {
            'ady': 'Ady',
            'familiyasy': 'Familiýasy',
            'telefon': 'Telefon belgi',
            'adres': 'Adres',
        }