from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie, Actor
from .forms import MovieForm, ActorForm

def movie_list(request):
    movies = Movie.objects.all().order_by('title')
    return render(request, 'movies/movie_list.html', {'movies': movies})

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, 'movies/movie_detail.html', {'movie': movie})

def movie_create(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            movie = form.save()
            return redirect('movie_detail', pk=movie.pk)
    else:
        form = MovieForm()
    return render(request, 'movies/movie_form.html', {'form': form, 'mode': 'create'})

def movie_update(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('movie_detail', pk=movie.pk)
    else:
        form = MovieForm(instance=movie)
    return render(request, 'movies/movie_form.html', {'form': form, 'mode': 'edit', 'movie': movie})

def movie_delete(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        movie.delete()
        return redirect('movie_list')
    return render(request, 'movies/movie_confirm_delete.html', {'movie': movie})

def actor_create(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    if request.method == 'POST':
        form = ActorForm(request.POST)
        if form.is_valid():
            actor = form.save(commit=False)
            actor.movie = movie
            actor.save()
            return redirect('movie_detail', pk=movie.pk)
    else:
        form = ActorForm()
    return render(request, 'movies/actor_form.html', {'form': form, 'movie': movie})

def actor_delete(request, pk):
    actor = get_object_or_404(Actor, pk=pk)
    movie_pk = actor.movie.pk
    if request.method == 'POST':
        actor.delete()
        return redirect('movie_detail', pk=movie_pk)
    return render(request, 'movies/actor_confirm_delete.html', {'actor': actor})
