#Практическая 35
from django import template

register = template.Library()


@register.filter(name='half_cut')
def half_cut(value):
    if not isinstance(value, str):
        return value

    length = len(value)
    half_length = length // 2

    return value[:half_length]


@register.simple_tag(name='split_string')
def split_string(text, separator):
    if not isinstance(text, str):
        return []

    return text.split(separator)