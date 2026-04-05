from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add_player/', views.add_player, name='add_player'),
    path('view_players/', views.view_players, name='view_players'),
    path('edit_player/<int:player_id>/', views.edit_player, name='edit_player'),
    path('delete_player/<int:player_id>/', views.delete_player, name='delete_player'),
]
