from django import template

register = template.Library()

@register.filter
def get_initials(name):
    """Get initials from a name"""
    if not name:
        return '?'
    parts = name.split()
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    return parts[0][0].upper()

@register.filter
def get_color_from_name(name):
    """Generate a color based on the name"""
    if not name:
        return '#6366f1'
    
    colors = [
        '#ef4444', '#f97316', '#f59e0b', '#84cc16', '#10b981',
        '#06b6d4', '#3b82f6', '#6366f1', '#8b5cf6', '#d946ef',
        '#ec4899', '#f43f5e'
    ]
    
    # Simple hash to pick a color
    hash_value = sum(ord(c) for c in name)
    return colors[hash_value % len(colors)]