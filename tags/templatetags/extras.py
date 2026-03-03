from django import template

register = template.Library()

@register.filter
def mul(value, arg):
    """Multiplies the value by the argument."""
    try:
        result = float(value) * float(arg)
        if result.is_integer():
            return int(result)
        return result
    except (ValueError, TypeError):
        return ""