from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from core.models import User, Machine, BreakdownReport

class Command(BaseCommand):
    help = 'Seeds the database with initial data for testing'

    def handle(self, *args, **options):
        self.stdout.write('Deleting old data...')
        User.objects.all().delete()
        Machine.objects.all().delete()
        BreakdownReport.objects.all().delete()

        self.stdout.write('Creating new data...')

        # Create Users
        prod_supervisor = User.objects.create(
            username='prod_supervisor',
            password=make_password('password123'),
            email='supervisor@example.com',
            role='production_supervisor'
        )

        maint_manager = User.objects.create(
            username='maint_manager',
            password=make_password('password123'),
            email='manager@example.com',
            role='maintenance_manager'
        )

        tech1 = User.objects.create(
            username='tech1',
            password=make_password('password123'),
            email='tech1@example.com',
            role='maintenance_technician'
        )

        tech2 = User.objects.create(
            username='tech2',
            password=make_password('password123'),
            email='tech2@example.com',
            role='maintenance_technician'
        )

        # Create Machines
        machine1 = Machine.objects.create(name='CNC Mill A-1', location='Shop Floor 1', serial_number='CNC001')
        machine2 = Machine.objects.create(name='Lathe B-3', location='Shop Floor 2', serial_number='LAT003')
        machine3 = Machine.objects.create(name='Grinder C-5', location='Shop Floor 1', serial_number='GRD005')

        # Create Breakdown Reports
        BreakdownReport.objects.create(
            machine=machine1,
            description='Spindle is making a loud noise.',
            priority='high',
            status='pending',
            reported_by=prod_supervisor
        )

        BreakdownReport.objects.create(
            machine=machine2,
            description='Coolant is leaking from the main hose.',
            priority='medium',
            status='in_progress',
            reported_by=prod_supervisor,
            assigned_to=tech1
        )

        BreakdownReport.objects.create(
            machine=machine3,
            description='Machine is not powering on.',
            priority='high',
            status='completed',
            reported_by=prod_supervisor,
            assigned_to=tech2
        )

        self.stdout.write(self.style.SUCCESS('Successfully seeded the database.'))
