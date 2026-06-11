from django import template
from django.utils.safestring import mark_safe
import bbcode

register = template.Library()


@register.filter(name='render_bbcode')
def render_bbcode(value):
    if not value:
        return ""

    parser = bbcode.Parser()

    html_content = parser.format(value)

    return mark_safe(html_content)