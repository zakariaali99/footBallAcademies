from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Player
from apps.groups.models import Group
from datetime import date

User = get_user_model()

class PlayerModelTest(TestCase):
    def setUp(self):
        # Create a test group
        self.group = Group.objects.create(
            name='U12 Team',
            age_from=10,
            age_to=12
        )
        
        # Create a test player
        self.player = Player.objects.create(
            full_name='Ahmed Mohamed Ali',
            birth_date=date(2012, 5, 15),
            parent_phone='0912345678',
            group=self.group,
            status='active'
        )

    def test_player_creation(self):
        """Test that a player can be created"""
        self.assertEqual(self.player.full_name, 'Ahmed Mohamed Ali')
        self.assertEqual(self.player.status, 'active')
        self.assertEqual(self.player.group, self.group)

    def test_player_str_representation(self):
        """Test the string representation of a player"""
        self.assertEqual(str(self.player), 'Ahmed Mohamed Ali')

    def test_player_age_property(self):
        """Test the age property calculation"""
        # This will depend on current date, so we just check it returns an integer
        age = self.player.age
        self.assertIsInstance(age, int)
        self.assertGreaterEqual(age, 0)

    def test_player_subscription_status(self):
        """Test the subscription status property"""
        # Without payments, should be overdue
        self.assertEqual(self.player.subscription_status, 'overdue')

    def test_player_attendance_rate(self):
        """Test the attendance rate property"""
        # Without attendance records, should return 0
        self.assertEqual(self.player.attendance_rate, 0)

class PlayerViewTest(TestCase):
    def setUp(self):
        # Create a test user
        self.user = User.objects.create_user(
            username='testcoach',
            password='testpass123',
            role='coach'
        )
        
        # Create a test group
        self.group = Group.objects.create(
            name='U12 Team',
            age_from=10,
            age_to=12
        )
        
        # Create a test player
        self.player = Player.objects.create(
            full_name='Ahmed Mohamed Ali',
            birth_date='2012-05-15',
            parent_phone='0912345678',
            group=self.group,
            status='active'
        )

    def test_player_list_view(self):
        """Test the player list view"""
        self.client.login(username='testcoach', password='testpass123')
        response = self.client.get('/players/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ahmed Mohamed Ali')

    def test_player_create_view(self):
        """Test the player create view"""
        self.client.login(username='testcoach', password='testpass123')
        response = self.client.get('/players/add/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'إضافة لاعب جديد')
        
        # Test POST request
        response = self.client.post('/players/add/', {
            'full_name': 'Mohamed Ahmed Hassan',
            'birth_date': '2013-08-22',
            'phone': '0911223344',
            'parent_phone': '0911223344',
            'address': 'Tripoli, Libya',
            'group': self.group.id,
            'status': 'active',
            'notes': 'Talented player'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after success
        self.assertTrue(Player.objects.filter(full_name='Mohamed Ahmed Hassan').exists())