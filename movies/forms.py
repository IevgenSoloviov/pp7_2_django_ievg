from django import forms
from .models import Movie, Actor

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'director', 'year']


class ActorForm(forms.ModelForm):
    class Meta:
        model = Actor
        fields = ['name']
