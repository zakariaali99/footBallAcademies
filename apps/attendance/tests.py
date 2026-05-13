from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Attendance
from apps.players.models import Player
from apps.groups.models import Group

User = get_user_model()

class AttendanceModelTest(TestCase):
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

    def test_attendance_creation(self):
        """Test that an attendance record can be created"""
        attendance = Attendance.objects.create(
            player=self.player,
            date='2026-05-09',
            status='present',
            group=self.group,
            recorded_by=self.user
        )
        
        self.assertEqual(attendance.player, self.player)
        self.assertEqual(attendance.status, 'present')
        self.assertEqual(attendance.group, self.group)
        self.assertEqual(attendance.recorded_by, self.user)

    def test_attendance_str_representation(self):
        """Test the string representation of an attendance record"""
        attendance = Attendance.objects.create(
            player=self.player,
            date='2026-05-09',
            status='present',
            group=self.group,
            recorded_by=self.user
        )
        
        expected_str = f"{self.player.full_name} - 2026-05-09 (حاضر)"
        self.assertEqual(str(attendance), expected_str)

    def test_attendance_unique_together_constraint(self):
        """Test the unique_together constraint for player, date, and training"""
        # Create first attendance record
        Attendance.objects.create(
            player=self.player,
            date='2026-05-09',
            status='present',
            group=self.group,
            recorded_by=self.user
        )
        
        # Try to create duplicate - should work because training is different (None vs None actually same)
        # Let's test with training instead
        from apps.training.models import Training
        training = Training.objects.create(
            title='Morning Session',
            group=self.group,
            date='2026-05-09',
            start_time='08:00:00',
            end_time='10:00:00'
        )
        
        # Create first attendance with training
        attendance1 = Attendance.objects.create(
            player=self.player,
            date='2026-05-09',
            status='present',
            group=self.group,
            recorded_by=self.user,
            training=training
        )
        
        # Try to create duplicate with same player, date, and training - should fail
        with self.assertRaises(Exception):
            Attendance.objects.create(
                player=self.player,
                date='2026-05-09',
                status='absent',
                group=self.group,
                recorded_by=self.user,
                training=training
            )

class AttendanceViewTest(TestCase):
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

    def test_daily_attendance_view(self):
        """Test the daily attendance view"""
        self.client.login(username='testcoach', password='testpass123')
        response = self.client.get('/attendance/')
        self.assertEqual(response.status_code, 200)
        # Check for key elements in the response
        self.assertContains(response, 'اختر المجموعة')
        self.assertContains(response, 'تاريخ اليوم')
        
    def test_attendance_history_view(self):
        """Test the attendance history view"""
        # Create some attendance records
        Attendance.objects.create(
            player=self.player,
            date='2026-05-09',
            status='present',
            group=self.group,
            recorded_by=self.user
        )
        
        Attendance.objects.create(
            player=self.player,
            date='2026-05-08',
            status='absent',
            group=self.group,
            recorded_by=self.user
        )
        
        self.client.login(username='testcoach', password='testpass123')
        response = self.client.get('/attendance/history/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ahmed Mohamed Ali')
        self.assertContains(response, 'حاضر')
        self.assertContains(response, 'غائب')