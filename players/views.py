from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import CreateVolleyPlayerForm
from .models import VolleyPlayer


def index(request):
    return render(request, 'index.html')


def add_player(request):
    if request.method == 'POST':
        form = CreateVolleyPlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'index.html')
    else:
        form = CreateVolleyPlayerForm()
    players = VolleyPlayer.objects.all()
    return render(request, 'add_player.html', {'form': form, 'players': players})


def view_players(request):
    players = VolleyPlayer.objects.all()
    return render(request, 'view_players.html', {'players': players})


def edit_player(request, player_id):
    player = VolleyPlayer.objects.get(player_id=player_id)
    if request.method == 'POST':
        form = CreateVolleyPlayerForm(request.POST, instance=player)
        if form.is_valid():
            form.save()
            return render(request, 'index.html')
    else:
        form = CreateVolleyPlayerForm(instance=player)
    return render(request, 'edit_player.html', {'form': form, 'player': player})


def delete_player(request, player_id):
    player = VolleyPlayer.objects.get(player_id=player_id)
    if request.method == 'POST':
        player.delete()
        return render(request, 'index.html')
    return render(request, 'delete_player.html', {'player': player})
