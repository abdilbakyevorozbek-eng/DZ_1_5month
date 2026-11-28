from django.urls import path
from .views import movie_list_create, top_movies, movie_detail

urlpatterns = [
    path('movies/', movie_list_create, name='movie-list-create'),
    path('movies/top/', top_movies, name='top-movies'),
    path('movies/<int:pk>/', movie_detail, name='movie-detail'),
]
