from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Categoria
from .forms import CategoriaForm


def index(request):
    return render(request, 'index.html')


def sobre(request):
    return HttpResponse("<h1>Sistema 1.0 desenvolvido por mim mesmo.</h1>")

def contato(request):
    return HttpResponse("<h1>Esta é a página de contato.</h1>")

def ajuda(request):
    return HttpResponse("<h1>Esta é a página de ajuda.</h1>")


def perfil(request, usuario):
    return render(request, 'perfil.html', {'usuario': usuario})


def diasemana(request, dia):
    dias = {
        1: 'Domingo',
        2: 'Segunda-feira',
        3: 'Terça-feira',
        4: 'Quarta-feira',
        5: 'Quinta-feira',
        6: 'Sexta-feira',
        7: 'Sábado',
    }
    
    nome_dia = dias.get(dia, 'Dia inválido')
    
    return render(request, 'diasemana.html', {'nome_dia': nome_dia})



def form_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categoria')
    else:
        form = CategoriaForm()
    return render(request, 'categoria/formulario.html', {'form': form})


def editar_categoria(request, id):
    item = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('categoria')
    else:
        form = CategoriaForm(instance=item)
    return render(request, 'categoria/formulario.html', {'form': form})


def remover_categoria(request, id):
    item = get_object_or_404(Categoria, id=id)
    item.delete()
    return redirect('categoria')
