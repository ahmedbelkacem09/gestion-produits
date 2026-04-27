from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Produit
from .forms import ProduitForm

def accueil(request):
    return render(request, 'produits/home.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('accueil')
        else:
            return render(request, 'produits/login.html', {'error': 'Identifiants incorrects!'})
    return render(request, 'produits/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def liste_produits(request):
    query = request.GET.get('q')
    if query:
        produits = Produit.objects.filter(nom__icontains=query)
    else:
        produits = Produit.objects.all()
    return render(request, 'produits/liste.html', {'produits': produits, 'query': query})

@login_required(login_url='login')
def ajouter_produit(request):
    if request.method == 'POST':
        form = ProduitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_produits')
    else:
        form = ProduitForm()
    return render(request, 'produits/form.html', {'form': form, 'titre': 'Ajouter un produit'})

@login_required(login_url='login')
def modifier_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        form = ProduitForm(request.POST, instance=produit)
        if form.is_valid():
            form.save()
            return redirect('liste_produits')
    else:
        form = ProduitForm(instance=produit)
    return render(request, 'produits/form.html', {'form': form, 'titre': 'Modifier un produit'})

@login_required(login_url='login')
def supprimer_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.delete()
        return redirect('liste_produits')
    return render(request, 'produits/supprimer.html', {'produit': produit})