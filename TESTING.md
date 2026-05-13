# Testing Guide

## Overview
This guide covers factory usage, test runner commands, coverage thresholds, and common testing patterns.

## Test Factories

All factories are located in `tests/factories/`. Import from there.

### User Factory
```python
from tests.factories import UserFactory, CoachUserFactory, AccountantUserFactory

# Create regular admin user
admin = UserFactory()

# Create coach user
coach = CoachUserFactory()

# Create accountant user
accountant = AccountantUserFactory()
```

### Group Factory
```python
from tests.factories import GroupFactory

# Create group with default values
group = GroupFactory()

# Create with custom values
group = GroupFactory(name='Team A', age_from=12, age_to=15)
```

### Player Factory
```python
from tests.factories import PlayerFactory

# Create player with defaults
player = PlayerFactory()

# Create with custom values
player = PlayerFactory(full_name='Ahmed Ali', status='active')
```

### Training Factory
```python
from tests.factories import TrainingFactory

# Create training session
training = TrainingFactory()

# Custom training
training = TrainingFactory(
    title='Morning Practice',
    date=date(2026, 5, 10),
    start_time=time(9, 0),
    end_time=time(11, 0)
)
```

### Attendance Factory
```python
from tests.factories import AttendanceFactory

# Create attendance record
attendance = AttendanceFactory()

# Custom status
attendance = AttendanceFactory(status='present')
```

### Payment Factory
```python
from tests.factories import PaymentFactory

# Create payment
payment = PaymentFactory()

# Custom amount
payment = PaymentFactory(amount=150.00)
```

### Expense Factory
```python
from tests.factories import ExpenseFactory

# Create expense
expense = ExpenseFactory()

# Custom category
expense = ExpenseFactory(category='equipment', amount=200.00)
```

### Product Factory
```python
from tests.factories import ProductFactory

# Create product
product = ProductFactory()

# Custom values
product = ProductFactory(name='Ball', price=25.00, quantity=50)
```

### Sale Factory
```python
from tests.factories import SaleFactory

# Create sale
sale = SaleFactory()

# Custom quantity
sale = SaleFactory(quantity=3)
```

## Test Commands

### Run All Tests
```bash
python manage.py test
```

### Run Tests for Specific App
```bash
python manage.py test apps.players
```

### Run with Verbose Output
```bash
python manage.py test -v 2
```

### Run Specific Test
```bash
python manage.py test apps.players.tests.PlayerModelTest.test_player_creation
```

## Coverage

### Generate Coverage Report
```bash
coverage run --source='.' manage.py test
coverage report
coverage html
```

### Coverage Requirements
- Minimum overall coverage: **80%**
- Critical paths: **90%**

### Critical Business Logic to Cover
1. Player status calculation
2. Attendance statistics
3. Financial balance computation
4. Training time validation
5. Group age range validation

## Testing Patterns

### Testing Views with Authentication
```python
from django.test import TestCase, Client
from tests.factories import UserFactory

class PlayerViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = UserFactory(role='admin')
        
    def test_player_list_requires_login(self):
        response = self.client.get('/players/')
        self.assertEqual(response.status_code, 302)  # Redirect to login
        
    def test_player_list_authenticated(self):
        self.client.login(username=self.user.username, password='testpass123')
        response = self.client.get('/players/')
        self.assertEqual(response.status_code, 200)
```

### Testing Forms
```python
from apps.players.forms import PlayerForm

class PlayerFormTest(TestCase):
    def test_valid_form(self):
        data = {
            'full_name': 'Ahmed Ali',
            'birth_date': '2010-01-01',
            'parent_phone': '+218911111111',
        }
        form = PlayerForm(data)
        self.assertTrue(form.is_valid())
        
    def test_invalid_phone(self):
        data = {
            'full_name': 'Ahmed Ali',
            'birth_date': '2010-01-01',
            'parent_phone': 'invalid',
        }
        form = PlayerForm(data)
        self.assertFalse(form.is_valid())
        self.assertIn('parent_phone', form.errors)
```

### Testing Models
```python
from apps.players.models import Player
from tests.factories import PlayerFactory

class PlayerModelTest(TestCase):
    def test_player_str(self):
        player = PlayerFactory(full_name='Test Player')
        self.assertEqual(str(player), 'Test Player')
        
    def test_player_age_property(self):
        player = PlayerFactory(birth_date=date(2010, 1, 1))
        self.assertIsNotNone(player.age)
```

### Testing URL Resolution
```python
from django.urls import reverse

class URLTest(TestCase):
    def test_player_list_url(self):
        url = reverse('players:list')
        self.assertEqual(url, '/players/')
```

## Fixtures

### Creating Test Data
```python
from django.test import TestCase
from tests.factories import *

class TestDataTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = UserFactory(role='admin')
        cls.coach = CoachUserFactory()
        cls.group = GroupFactory()
        cls.player = PlayerFactory(group=cls.group)
        cls.training = TrainingFactory(group=cls.group, coach=cls.coach)
```

## Common Test Cases

### Form Validation Tests
```python
def test_form_validates_phone_format(self):
    form = PlayerForm(data={'parent_phone': '123'})
    self.assertFalse(form.is_valid())
    self.assertIn('parent_phone', form.errors)

def test_form_validates_age_range(self):
    form = PlayerForm(data={
        'full_name': 'Test',
        'birth_date': '2000-01-01',  # Too old
        'parent_phone': '+218911111111'
    })
    self.assertFalse(form.is_valid())
    self.assertIn('birth_date', form.errors)
```

### View Permission Tests
```python
def test_coach_cannot_access_finance(self):
    self.client.login(username=self.coach.username, password='testpass123')
    response = self.client.get('/finance/')
    self.assertEqual(response.status_code, 302)  # Redirect
```

### Business Logic Tests
```python
def test_attendance_rate_calculation(self):
    player = PlayerFactory()
    for _ in range(10):
        AttendanceFactory(player=player, status='present')
    for _ in range(5):
        AttendanceFactory(player=player, status='absent')
    self.assertEqual(player.attendance_rate, 66.7)  # 10/15 * 100
```

## Selenium Integration (Optional)

For frontend testing:
```bash
pip install selenium
```

Run with:
```bash
python manage.py test --selenium
```

## CI/CD Integration

### GitHub Actions Example
```yaml
name: Django Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: python manage.py test
      - name: Coverage
        run: coverage report
```

## Troubleshooting

### Factory Issues
If factories fail to create objects, ensure:
1. Dependencies exist (e.g., Group before Player)
2. Required fields are provided
3. Database is clean

### Test Database
Tests use separate database. Run migrations:
```bash
python manage.py migrate --settings=academy_project.settings_test
```

### Coverage Issues
If coverage is low, run:
```bash
coverage html
```
Then open `htmlcov/index.html` to see detailed report.