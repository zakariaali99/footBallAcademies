from django.core.cache import cache
from django.apps import apps
from django.utils import timezone

def get_academy_info():
    """Get academy information with caching"""
    cache_key = 'academy_info'
    academy_info = cache.get(cache_key)
    
    if academy_info is None:
        Settings = apps.get_model('settings_app', 'Settings')
        try:
            academy_info = Settings.objects.first()
            if academy_info is None:
                # Create default settings if none exist
                academy_info = Settings.objects.create(
                    name='Kinetic Elite',
                    currency_symbol='د.ل',
                    contact_phone='',
                    contact_email='',
                    address=''
                )
        except Exception:
            # Fallback if settings model doesn't exist yet
            academy_info = type('Settings', (), {
                'name': 'Kinetic Elite',
                'currency_symbol': 'د.ل',
                'contact_phone': '',
                'contact_email': '',
                'address': ''
            })()
        
        # Cache for 1 hour
        cache.set(cache_key, academy_info, 3600)
    
    return academy_info

def get_dashboard_stats():
    """Get dashboard statistics with caching"""
    cache_key = 'dashboard_stats'
    stats = cache.get(cache_key)
    
    if stats is None:
        # Import models here to avoid circular imports
        Player = apps.get_model('players', 'Player')
        Group = apps.get_model('groups', 'Group')
        Payment = apps.get_model('finance', 'Payment')
        Expense = apps.get_model('finance', 'Expense')
        
        try:
            stats = {
                'total_players': Player.objects.count(),
                'active_players': Player.objects.filter(status='active').count(),
                'total_groups': Group.objects.count(),
                'monthly_payments': Payment.objects.filter(
                    date__year=timezone.now().year,
                    date__month=timezone.now().month
                ).aggregate(total=models.Sum('amount'))['total'] or 0,
                'monthly_expenses': Expense.objects.filter(
                    date__year=timezone.now().year,
                    date__month=timezone.now().month
                ).aggregate(total=models.Sum('amount'))['total'] or 0,
            }
        except Exception:
            # Fallback if models aren't ready
            stats = {
                'total_players': 0,
                'active_players': 0,
                'total_groups': 0,
                'monthly_payments': 0,
                'monthly_expenses': 0,
            }
        
        # Cache for 15 minutes
        cache.set(cache_key, stats, 900)
    
    return stats