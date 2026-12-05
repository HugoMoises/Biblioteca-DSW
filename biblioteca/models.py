from django.db import models   
from django.conf import settings
from django.core.validators import MinLengthValidator, MaxLengthValidator, FileExtensionValidator, MinValueValidator, MaxValueValidator
from datetime import date 
from .validators import validar_tamanho_arquivo

class Autor(models.Model):
    name = models.CharField(max_length=120, validators=[MinLengthValidator(3)])
    nationality = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Autores"

    def __str__(self):
        return self.name        

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.ManyToManyField(Autor, related_name="books")
    categories = models.ManyToManyField(Category, blank=True)
    ano_publicacao = models.PositiveIntegerField(validators=[MinValueValidator(1450), MaxValueValidator(date.today().year)])
    disponivel = models.BooleanField(default=True)
    num_paginas = models.PositiveIntegerField(null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(5000)])
    isbn = models.CharField(max_length=13, null=True, blank=True, validators=[MinLengthValidator(13), MaxLengthValidator(13)])
    capa = models.ImageField(upload_to="capas/", null=True, blank=True, validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png']), validar_tamanho_arquivo])
    registered_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="livros_cadastrados", null=True, blank=True)

    def __str__(self):
        return self.titulo