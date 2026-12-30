from django import template

register = template.Library()


@register.filter
def first_line(content):
    return content.strip().partition("\n")[0]
