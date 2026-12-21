from django.db import models
from django.urls import reverse 

TITLE_CHOICES = {
    "MR": "Mr.",
    "MRS": "Mrs.",
    "MS": "Ms.",
}

class Author(models.Model):
    first_name = models.CharField(max_length=50, blank=False, null=False)
    last_name = models.CharField(max_length=50, blank=True, null=True)
    title = models.CharField(max_length=3, choices=TITLE_CHOICES)
    birth_date = models.DateField(blank=True, null=True)
    born_departament = models.ForeignKey('Departament', on_delete=models.PROTECT, null=False, blank=False)
    born_city = models.ForeignKey('City', on_delete=models.PROTECT, null=False, blank=False)
    email = models.EmailField(null=True, blank=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name} - {self.email}'
    
    class Meta:
        verbose_name = 'author'
        verbose_name_plural = 'authors'

class Book(models.Model):
    name = models.CharField('Titulo del libro', max_length=255, unique=True)
    isbn = models.CharField('Código único', max_length=15, unique=True)  
    authors = models.ManyToManyField(
        Author,
        through='Book_Author',
    )

    def __str__(self):
        return f'{self.name} - {self.isbn}'
    
    class Meta:
        verbose_name = 'book'
        verbose_name_plural = 'books'


class Book_Author(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.author} - {self.book}'

    class Meta:
        verbose_name = 'author book'
        verbose_name_plural = 'author books'
        constraints = [
            models.UniqueConstraint(fields=['author', 'book'], name='unique_author_book')
        ]

class Departament(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.name}"

class City(models.Model):
    name = models.CharField(max_length=100)
    departament = models.ForeignKey(Departament, on_delete=models.PROTECT, null=True, blank=True)
    def __str__(self):
        return f"{self.name}"
