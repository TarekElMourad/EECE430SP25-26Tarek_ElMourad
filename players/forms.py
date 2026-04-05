from django.forms import ModelForm
from .models import VolleyPlayer

# Create the form class.
class CreateVolleyPlayerForm(ModelForm):
    class Meta:
        model = VolleyPlayer
        fields = ['player_id', 'name', 'date_joined', 'position', 'salary', 'contact_person']
