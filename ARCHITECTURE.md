# System Architecture

## Overview
This document describes the architecture of the Academies System, including model relationships, security decorators, and form inheritance.

## Technology Stack
- **Backend**: Django 4.2+
- **Database**: SQLite (default), PostgreSQL (production)
- **Frontend**: HTML5, Tailwind CSS, Material Symbols
- **Authentication**: Django's built-in authentication system

## Project Structure

```
academiesSystemForMal3abTech/
├── apps/
│   ├── accounts/          # User authentication
│   ├── dashboard/        # Main dashboard
│   ├── players/          # Player management
│   ├── groups/           # Group/team management
│   ├── attendance/       # Attendance tracking
│   ├── training/         # Training sessions
│   ├── matches/          # Match management
│   ├── finance/          # Payments and expenses
│   ├── shop/             # Product inventory
│   ├── reports/          # Reporting
│   ├── settings_app/     # Academy settings
│   └── common/           # Shared utilities
├── templates/            # Global templates
└── static/               # Static files
```

## Application Dependencies

```
players (Player) → groups (Group)
             ↓
attendance (Attendance) → players (Player), groups (Group), training (Training)
             ↓
finance (Payment, Expense) → players (Player)
             ↓
shop (Product, Sale) → players (Player)
             ↓
training (Training) → groups (Group), auth.User
             ↓
matches (Match, MatchPlayerStat) → groups (Group), players (Player)
```

## Model Relationships

### Player
- `group`: FK to `Group` (optional)
- `payments`: Reverse relation to `Payment`
- `purchases`: Reverse relation to `Sale`
- `attendances`: Reverse relation to `Attendance`
- `player_stats`: Reverse relation to `MatchPlayerStat`

### Group
- `players`: Reverse relation to `Player`
- `trainings`: Reverse relation to `Training`
- `matches`: Reverse relation to `Match`

### Training
- `group`: FK to `Group`
- `coach`: FK to `User`

### Attendance
- `player`: FK to `Player`
- `group`: FK to `Group`
- `training`: FK to `Training` (optional)

### Payment
- `player`: FK to `Player`
- `received_by`: FK to `User`

### Product
- `sales`: Reverse relation to `Sale`

### Sale
- `player`: FK to `Player`
- `product`: FK to `Product`
- `sold_by`: FK to `User`

## Security Architecture

### User Roles
1. **admin**: Full access to all features
2. **coach**: Access to player, group, training, attendance, and match management
3. **accountant**: Access to finance and shop features

### Decorators
| Decorator | Purpose | Allowed Roles |
|-----------|--------|---------------|
| `@login_required` | Requires authentication | All authenticated |
| `@admin_only` | Admin only | admin |
| `@coach_required` | Coaches and admins | admin, coach |
| `@accountant_required` | Accountants and admins | admin, accountant |

### Custom Decorator Implementation
Located in `academy_project/decorators.py`:
```python
def role_required(allowed_roles):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')
            if request.user.role in allowed_roles or request.user.is_superuser:
                return view_func(request, *args, **kwargs)
            messages.error(request, "عذراً، ليس لديك صلاحية الوصول.")
            return redirect('dashboard:index')
        return _wrapped_view
    return decorator
```

## Form Architecture

### BaseForm (`common/forms/base.py`)
All forms inherit from `BaseForm` which provides:
- Consistent `form-input` CSS class on all fields
- `label_suffix = ''` for cleaner labels
- Common validation helpers

### Form Inheritance Hierarchy
```
BaseForm (common.forms.BaseForm)
├── PlayerForm (players)
├── ProductForm (shop)
├── SaleForm (shop)
├── PaymentForm (finance)
├── ExpenseForm (finance)
├── TrainingForm (training)
├── GroupForm (groups)
├── MatchForm (matches)
└── AcademySettingsForm (settings_app)
```

### Validation Patterns

#### Phone Validation
```python
import re
def clean_phone(self):
    phone = self.cleaned_data.get('phone', '').strip()
    phone = re.sub(r'[\s\-\(\)]', '', phone)
    if not re.match(r'^\+?[0-9]{8,15}$', phone):
        raise ValidationError('رقم الهاتف غير صالح')
    return phone
```

#### Age Validation
```python
def clean_birth_date(self):
    birth_date = self.cleaned_data.get('birth_date')
    if birth_date:
        age = (date.today() - birth_date).days // 365
        if age < 5 or age > 50:
            raise ValidationError('العمر يجب أن يكون بين 5 و 50 سنة')
    return birth_date
```

## URL Routing Structure

```
/accounts/          - Login, Logout
/dashboard/         - Main dashboard
/players/           - Player CRUD
/groups/            - Group CRUD
/attendance/        - Daily attendance
/training/          - Training schedule
/matches/           - Match management
/finance/           - Financial overview
/shop/              - Product inventory
/reports/           - Reports and analytics
/settings/          - Academy settings
```

## Database Indexes

### players
- `status`, `join_date`
- `group`, `status`
- `full_name`
- `birth_date`

### groups
- `name`
- `is_active`
- `coach`

### attendance
- `player`, `date`
- `group`, `date`
- `date`
- `status`

### finance
- `player`, `date` (Payment)
- `date` (Payment, Expense)
- `payment_method` (Payment)
- `amount` (Payment, Expense)
- `date`, `category` (Expense)

### training
- `group`, `date`
- `coach`, `date`
- `date`, `start_time`

### matches
- `group`, `date`
- `status`, `date`
- `opponent`

### shop
- `is_active` (Product)
- `name` (Product)
- `player`, `date` (Sale)
- `product`, `date` (Sale)

## Caching Strategy

### Cache Configuration
- Backend: LocMemCache (development), Redis (production)
- Default timeout: 300 seconds (5 minutes)
- Middleware cache: 600 seconds (10 minutes)

### Cached Views
- Dashboard overview
- Financial reports
- Attendance statistics

## Template Components

### Shared Components (`templates/shared/`)
- `form_input.html` - Reusable form field
- `error_message.html` - Error display
- `card.html` - Card container
- `submit_button.html` - Form buttons

### Base Template
All pages extend `base.html` which provides:
- RTL layout support
- Material Design icons
- Consistent navigation
- Flash messages

## Performance Considerations

1. **Query Optimization**
   - Use `select_related()` for FK lookups
   - Use `prefetch_related()` for reverse relations
   - Avoid N+1 queries in list views

2. **Database Optimization**
   - Strategic indexes on frequently queried fields
   - Compound indexes for common query patterns

3. **Caching**
   - Cache expensive aggregations
   - Cache dashboard statistics
   - Use cache for repeated queries

## Security Best Practices

1. **Input Validation**
   - All user inputs validated at form level
   - Model `clean()` methods for additional checks
   - Phone number format validation
   - Age restrictions enforced

2. **Authorization**
   - Role-based access control
   - Decorators on all views
   - Admin-only restrictions

3. **Data Protection**
   - CSRF protection on all forms
   - XSS prevention via template escaping
   - SQL injection prevention via ORM

## Deployment Checklist

1. Set `DEBUG = False`
2. Configure `ALLOWED_HOSTS`
3. Use strong `SECRET_KEY`
4. Enable HTTPS
5. Configure Redis for caching
6. Set up database backup
7. Run migrations
8. Collect static files