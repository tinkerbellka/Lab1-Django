from django import template

from books.models import Book

register = template.Library()


@register.filter
def price_rub(value):
    return f'{int(value)} ₽'


@register.filter
def year_text(value):
    return f'{value} г.'


@register.filter
def stock_label(value):
    return 'в наличии' if value else 'нет'


@register.simple_tag
def books_total():
    return Book.objects.count()


@register.simple_tag
def page_title():
    return 'Каталог книг'


@register.simple_tag
def in_stock():
    return Book.objects.filter(is_available=True).count()
