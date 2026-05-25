from django.db import models


class Book(models.Model):
    title = models.CharField('Название', max_length=200)
    author = models.CharField('Автор', max_length=150)
    year = models.PositiveIntegerField('Год')
    price = models.DecimalField('Цена', max_digits=8, decimal_places=2)
    description = models.TextField('Описание', blank=True)
    is_available = models.BooleanField('В наличии', default=True)

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        ordering = ['title']

    def __str__(self):
        return self.title
