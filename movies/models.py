from django.db import models

# Create your models here.

class Movie(models.Model):
    title = models.CharField(max_length=255,verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    release_date = models.DateField(verbose_name='Дата выхода')
    genre = models.CharField(max_length=100,verbose_name='Жанр')
    rating = models.FloatField(verbose_name='рейтинг')
    created_at = models.DateField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Фильм"
        verbose_name_plural = "Фильмы"
        