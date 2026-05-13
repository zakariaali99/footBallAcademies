from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from datetime import date, time, timedelta
import random

User = get_user_model()


class Command(BaseCommand):
    help = 'Populate the system with dummy data for testing'

    def handle(self, *args, **options):
        self.stdout.write('Starting to populate dummy data...')

        # Create users
        self.create_users()

        # Create groups
        self.create_groups()

        # Create players
        self.create_players()

        # Create training sessions
        self.create_trainings()

        # Create attendance records
        self.create_attendance()

        # Create payments and expenses
        self.create_financial_data()

        # Create products and sales
        self.create_shop_data()

        # Create matches
        self.create_matches()

        self.stdout.write(self.style.SUCCESS('✅ Dummy data populated successfully!'))

    def create_users(self):
        self.stdout.write('Creating users...')
        
        # Admin user
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'role': 'admin',
                'is_superuser': True,
                'is_staff': True
            }
        )
        if created:
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(f'  ✅ Created admin user: {admin.username}')

        # Coach users
        coach_names = ['أحمد محمد', 'علي أحمد', 'محمد علي', 'خالد يوسف']
        for i, name in enumerate(coach_names):
            username = f'coach{i+1}'
            coach, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'role': 'coach',
                    'first_name': name.split()[0],
                    'last_name': name.split()[1] if len(name.split()) > 1 else ''
                }
            )
            if created:
                coach.set_password('coach123')
                coach.save()
                self.stdout.write(f'  ✅ Created coach: {coach.get_full_name()}')

        # Accountant user
        accountant, created = User.objects.get_or_create(
            username='accountant',
            defaults={
                'role': 'accountant',
                'first_name': 'سالم',
                'last_name': 'أحمد'
            }
        )
        if created:
            accountant.set_password('accountant123')
            accountant.save()
            self.stdout.write(f'  ✅ Created accountant: {accountant.get_full_name()}')

    def create_groups(self):
        self.stdout.write('Creating groups...')
        from apps.groups.models import Group

        group_data = [
            {'name': 'الأشبال', 'age_from': 8, 'age_to': 12},
            {'name': 'الناشئين', 'age_from': 13, 'age_to': 16},
            {'name': 'الشباب', 'age_from': 17, 'age_to': 20},
            {'name': 'المحترفين', 'age_from': 21, 'age_to': 25},
        ]

        coaches = list(User.objects.filter(role='coach'))

        for i, data in enumerate(group_data):
            group, created = Group.objects.get_or_create(
                name=data['name'],
                defaults={
                    'age_from': data['age_from'],
                    'age_to': data['age_to'],
                    'coach': coaches[i % len(coaches)] if coaches else None,
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(f'  ✅ Created group: {group.name}')

    def create_players(self):
        self.stdout.write('Creating players...')
        from apps.players.models import Player
        from apps.groups.models import Group

        first_names = ['أحمد', 'محمد', 'علي', 'خالد', 'يوسف', 'عمر', 'عبدالله', 'سالم', 'محمود', 'إبراهيم']
        last_names = ['محمد', 'أحمد', 'علي', 'يوسف', 'خالد', 'عمر', 'عبدالله', 'سالم', 'محمود', 'إبراهيم']

        groups = list(Group.objects.all())

        for i in range(30):
            full_name = f"{random.choice(first_names)} {random.choice(last_names)}"
            birth_year = random.randint(2005, 2018)
            birth_date = date(birth_year, random.randint(1, 12), random.randint(1, 28))
            
            player, created = Player.objects.get_or_create(
                full_name=full_name,
                defaults={
                    'birth_date': birth_date,
                    'phone': f'+21891{random.randint(1000000, 9999999)}',
                    'parent_phone': f'+21891{random.randint(1000000, 9999999)}',
                    'address': f'حي {random.choice(["النور", "السلام", "الهدى", "الرحمة", "البركة"])}, طرابلس',
                    'group': random.choice(groups) if groups else None,
                    'status': random.choice(['active', 'active', 'active', 'inactive', 'suspended']),
                    'notes': random.choice(['', '', '', 'لاعب موهوب', 'يحتاج تدريب إضافي'])
                }
            )
            if created:
                self.stdout.write(f'  ✅ Created player: {player.full_name}')

    def create_trainings(self):
        self.stdout.write('Creating training sessions...')
        from apps.training.models import Training
        from apps.groups.models import Group

        groups = list(Group.objects.all())
        coaches = list(User.objects.filter(role='coach'))

        training_titles = [
            'تدريب بدني', 'تدريب تكتيكي', 'تدريب ركلات ركنية',
            'تدريب ضربات حرة', 'تدريب دفاعي', 'تدريب هجومي',
            'تدريب لياقة بدنية', 'تدريب فني', 'تدريب استراتيجي'
        ]

        for i in range(20):
            training_date = date.today() - timedelta(days=random.randint(0, 30))
            start_time = time(random.randint(14, 18), 0)
            end_time = time(start_time.hour + 2, 0)

            training, created = Training.objects.get_or_create(
                title=f"{random.choice(training_titles)} - {i+1}",
                defaults={
                    'group': random.choice(groups) if groups else None,
                    'date': training_date,
                    'start_time': start_time,
                    'end_time': end_time,
                    'coach': random.choice(coaches) if coaches else None,
                    'field_name': random.choice(['الملعب الرئيسي', 'الملعب الفرعي', 'الملعب الثالث']),
                    'notes': random.choice(['', '', '', 'تدريب مكثف', 'تركيز على اللياقة'])
                }
            )
            if created:
                self.stdout.write(f'  ✅ Created training: {training.title}')

    def create_attendance(self):
        self.stdout.write('Creating attendance records...')
        from apps.attendance.models import Attendance
        from apps.players.models import Player
        from apps.training.models import Training
        from apps.groups.models import Group

        players = list(Player.objects.filter(status='active'))
        trainings = list(Training.objects.all())

        for training in trainings[:10]:
            group_players = [p for p in players if p.group == training.group]
            for player in group_players:
                status = random.choice(['present', 'present', 'present', 'absent', 'late'])
                attendance, created = Attendance.objects.get_or_create(
                    player=player,
                    date=training.date,
                    training=training,
                    defaults={
                        'group': training.group,
                        'status': status,
                        'notes': random.choice(['', '', 'حضور ممتاز', 'تأخر قليل'])
                    }
                )
                if created:
                    self.stdout.write(f'  ✅ Created attendance: {player.full_name} - {status}')

    def create_financial_data(self):
        self.stdout.write('Creating financial data...')
        from apps.finance.models import Payment, Expense
        from apps.players.models import Player

        players = list(Player.objects.filter(status='active'))

        # Create payments
        for i in range(25):
            player = random.choice(players)
            payment_date = date.today() - timedelta(days=random.randint(0, 90))
            payment, created = Payment.objects.get_or_create(
                player=player,
                date=payment_date,
                defaults={
                    'amount': random.choice([100, 150, 200, 250, 300]),
                    'description': random.choice(['اشتراك شهري', 'اشتراك ربع سنوي', 'اشتراك سنوي']),
                    'payment_method': random.choice(['cash', 'transfer']),
                    'received_by': User.objects.filter(role='accountant').first()
                }
            )
            if created:
                self.stdout.write(f'  ✅ Created payment: {player.full_name} - {payment.amount}')

        # Create expenses
        expense_categories = ['equipment', 'rent', 'salary', 'utilities', 'transport', 'other']
        expense_titles = [
            'شراء كرات', 'إيجار الملعب', 'رواتب المدربين', 'فواتير الكهرباء',
            'نقل اللاعبين', 'صيانة المعدات', 'شراء قمصان', 'شراء حذاء'
        ]

        for i in range(15):
            expense_date = date.today() - timedelta(days=random.randint(0, 60))
            expense, created = Expense.objects.get_or_create(
                title=random.choice(expense_titles),
                date=expense_date,
                defaults={
                    'amount': random.choice([50, 100, 150, 200, 300, 500]),
                    'category': random.choice(expense_categories),
                    'notes': random.choice(['', '', '', 'ضروري', 'عاجل'])
                }
            )
            if created:
                self.stdout.write(f'  ✅ Created expense: {expense.title} - {expense.amount}')

    def create_shop_data(self):
        self.stdout.write('Creating shop data...')
        from apps.shop.models import Product, Sale
        from apps.players.models import Player

        # Create products
        product_data = [
            {'name': 'كرة قدم', 'price': 50, 'quantity': 20, 'icon': 'sports_soccer'},
            {'name': 'قميص تدريب', 'price': 80, 'quantity': 30, 'icon': 'checkroom'},
            {'name': 'حذاء رياضي', 'price': 150, 'quantity': 15, 'icon': 'hiking'},
            {'name': 'قفازات حارس', 'price': 60, 'quantity': 10, 'icon': 'back_hand'},
            {'name': 'شورت رياضي', 'price': 40, 'quantity': 25, 'icon': 'checkroom'},
            {'name': 'جوارب رياضية', 'price': 20, 'quantity': 50, 'icon': 'checkroom'},
            {'name': 'حقيبة رياضية', 'price': 100, 'quantity': 12, 'icon': 'sports'},
            {'name': 'شريط طبي', 'price': 15, 'quantity': 40, 'icon': 'medical_services'},
        ]

        for data in product_data:
            product, created = Product.objects.get_or_create(
                name=data['name'],
                defaults={
                    'price': data['price'],
                    'quantity': data['quantity'],
                    'description': f'{data["name"]} عالي الجودة',
                    'icon': data['icon'],
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(f'  ✅ Created product: {product.name}')

        # Create sales
        products = list(Product.objects.all())
        players = list(Player.objects.filter(status='active'))

        for i in range(20):
            product = random.choice(products)
            player = random.choice(players)
            quantity = random.randint(1, 3)

            if product.quantity >= quantity:
                sale_date = date.today() - timedelta(days=random.randint(0, 45))
                sale, created = Sale.objects.get_or_create(
                    player=player,
                    product=product,
                    date=sale_date,
                    defaults={
                        'quantity': quantity,
                        'total_price': product.price * quantity,
                        'sold_by': User.objects.filter(role='accountant').first()
                    }
                )
                if created:
                    product.quantity -= quantity
                    product.save()
                    self.stdout.write(f'  ✅ Created sale: {player.full_name} - {product.name} x{quantity}')

    def create_matches(self):
        self.stdout.write('Creating matches...')
        from apps.matches.models import Match
        from apps.groups.models import Group

        groups = list(Group.objects.all())
        opponents = ['النجم', 'الهلال', 'الأهلي', 'الترجي', 'الصنوبر', 'التحدي', 'النصر', 'الوحدة']

        for i in range(15):
            match_date = date.today() + timedelta(days=random.randint(-30, 30))
            match_time = time(random.randint(15, 20), 0)
            
            status = 'finished' if match_date < date.today() else 'upcoming'
            our_score = random.randint(0, 5) if status == 'finished' else 0
            opponent_score = random.randint(0, 5) if status == 'finished' else 0

            match, created = Match.objects.get_or_create(
                group=random.choice(groups) if groups else None,
                opponent=random.choice(opponents),
                date=match_date,
                defaults={
                    'time': match_time,
                    'location': random.choice(['ملعب الأكاديمية', 'ملعب المدينة', 'ملعب الرياضة']),
                    'our_score': our_score,
                    'opponent_score': opponent_score,
                    'status': status,
                    'result': self._determine_result(status, our_score, opponent_score),
                    'notes': random.choice(['', '', '', 'مباراة قوية', 'أداء ممتاز'])
                }
            )
            if created:
                self.stdout.write(f'  ✅ Created match: {match.group.name} vs {match.opponent}')

    def _determine_result(self, status, our_score, opponent_score):
        if status != 'finished':
            return 'pending'
        if our_score > opponent_score:
            return 'win'
        if our_score < opponent_score:
            return 'loss'
        return 'draw'