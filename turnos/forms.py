from django import forms
from django.contrib.auth.models import User
from .models import Reserva

class RegistroForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['aula', 'fecha', 'hora_inicio', 'hora_fin']
