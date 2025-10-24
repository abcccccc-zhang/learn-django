from django import template

register = template.Library()

@register.filter
def add_ellipsis(num, current_page, total_pages):
    if current_page <= 5 or current_page > total_pages - 5:
        return True
    if num == 6 or num == total_pages - 5:
        return True
    return False
