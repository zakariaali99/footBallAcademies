from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.attendance.models import Attendance
from apps.finance.models import Expense, Payment
from apps.groups.models import Group
from apps.matches.models import Match, MatchPlayerStat
from apps.players.models import Player
from apps.training.models import Training


User = get_user_model()


class SystemSmokeTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            username='admin',
            password='testpass123',
            role='admin',
        )
        self.coach = User.objects.create_user(
            username='coach',
            password='testpass123',
            role='coach',
            first_name='Ahmed',
        )
        self.client.force_login(self.admin)
        self.group = Group.objects.create(
            name='U12',
            age_from=10,
            age_to=12,
            coach=self.coach,
        )
        self.player = Player.objects.create(
            full_name='Ali Hassan',
            birth_date=date(2014, 5, 10),
            parent_phone='0911111111',
            group=self.group,
        )

    def test_group_create_assigns_selected_coach(self):
        response = self.client.post(reverse('groups:create'), {
            'name': 'U15',
            'age_from': '13',
            'age_to': '15',
            'coach': str(self.coach.pk),
            'description': 'Competitive squad',
        })

        self.assertRedirects(response, reverse('groups:list'))
        created_group = Group.objects.get(name='U15')
        self.assertEqual(created_group.coach, self.coach)
        self.assertEqual(created_group.description, 'Competitive squad')

    def test_attendance_post_uses_hidden_group_id(self):
        response = self.client.post(reverse('attendance:daily'), {
            'group_id': str(self.group.pk),
            'all_players': [str(self.player.pk)],
            'attendance': [str(self.player.pk)],
            f'notes_{self.player.pk}': 'ملتزم',
        })

        self.assertRedirects(response, f"{reverse('attendance:daily')}?group={self.group.pk}")
        record = Attendance.objects.get(player=self.player, group=self.group)
        self.assertEqual(record.status, 'present')
        self.assertEqual(record.notes, 'ملتزم')
        self.assertEqual(record.recorded_by, self.admin)

    def test_training_create_matches_model_fields(self):
        response = self.client.post(reverse('training:add'), {
            'group': str(self.group.pk),
            'title': 'Ball retention',
            'date': '2026-04-28',
            'start_time': '17:00',
            'end_time': '18:30',
            'coach': str(self.coach.pk),
            'field_name': 'Main Field',
            'notes': 'Focus on transitions',
        })

        self.assertRedirects(response, reverse('training:schedule'))
        training = Training.objects.get(title='Ball retention')
        self.assertEqual(training.group, self.group)
        self.assertEqual(training.coach, self.coach)
        self.assertEqual(training.field_name, 'Main Field')

    def test_match_create_and_stat_entry_use_current_schema(self):
        create_response = self.client.post(reverse('matches:create'), {
            'group': str(self.group.pk),
            'opponent': 'City Club',
            'date': '2026-04-28',
            'time': '19:00',
            'location': 'North Stadium',
            'status': 'finished',
            'our_score': '3',
            'opponent_score': '1',
            'notes': 'Good pressing',
        })

        match = Match.objects.get(opponent='City Club')
        self.assertRedirects(create_response, reverse('matches:detail', kwargs={'pk': match.pk}))
        self.assertEqual(match.result, 'win')

        stat_response = self.client.post(reverse('matches:detail', kwargs={'pk': match.pk}), {
            'player': str(self.player.pk),
            'goals': '2',
            'assists': '1',
            'played': 'on',
        })

        self.assertRedirects(stat_response, reverse('matches:detail', kwargs={'pk': match.pk}))
        stat = MatchPlayerStat.objects.get(match=match, player=self.player)
        self.assertEqual(stat.goals, 2)
        self.assertEqual(stat.assists, 1)
        self.assertTrue(stat.played)

    def test_reports_page_renders_live_metrics(self):
        Payment.objects.create(
            player=self.player,
            amount=150,
            date=date.today(),
            received_by=self.admin,
        )
        Expense.objects.create(
            title='Balls',
            amount=50,
            date=date.today(),
            category='equipment',
        )
        Attendance.objects.create(
            player=self.player,
            date=date.today(),
            status='present',
            group=self.group,
            recorded_by=self.admin,
        )

        response = self.client.get(reverse('reports:analytics'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'U12')
        self.assertEqual(response.context['top_attendance_group'], 'U12')
        self.assertEqual(response.context['new_players_count'], 1)
