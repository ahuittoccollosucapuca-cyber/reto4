from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import Candidato, Voto

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')  # Redirección a tu página de inicio
        else:   
            messages.error(request, "Usuario o contraseña incorrectos.")
    else:
        form = AuthenticationForm()
    return render(request, 'autenticacion/login.html', {'form': form})
@login_required
def home_view(request):
    return render(request, 'autenticacion/home.html')
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Opcional: loguea al usuario tras registrarse
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'autenticacion/register.html', {'form': form})
@login_required
def votar_view(request):
    candidatos = Candidato.objects.all()
    
    # CAMBIO: Usar 'voter' en lugar de 'usuario'
    ya_voto = Voto.objects.filter(voter=request.user).exists()
    
    if request.method == 'POST':
        if not ya_voto:
            candidato_id = request.POST.get('candidato_id')
            candidato = get_object_or_404(Candidato, id=candidato_id)
            
            # CAMBIO: Usar 'voter' al crear el objeto
            Voto.objects.create(voter=request.user, candidato=candidato)
            
            return redirect('home')
        else:
            messages.error(request, "Ya has registrado tu voto anteriormente.")
            
    return render(request, 'autenticacion/votar.html', {'candidatos': candidatos, 'ya_voto': ya_voto})