from functools import wraps
from django.contrib import messages
from django.shortcuts import redirect

def role_required(allowed_roles):
    """
    Decorator for views that checks if the user has one of the allowed roles.
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')
            
            if request.user.role in allowed_roles or request.user.is_superuser:
                return view_func(request, *args, **kwargs)
            
            messages.error(request, "عذراً، ليس لديك صلاحية للوصول إلى هذه الصفحة.")
            return redirect('dashboard:index')
        return _wrapped_view
    return decorator

def admin_only(view_func):
    return role_required(['admin'])(view_func)

def coach_required(view_func):
    return role_required(['admin', 'coach'])(view_func)

def accountant_required(view_func):
    return role_required(['admin', 'accountant'])(view_func)
