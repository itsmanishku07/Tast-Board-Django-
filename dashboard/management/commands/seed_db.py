import datetime
from django.core.management.base import BaseCommand
from tasks.models import Task
from inventory.models import Asset

class Command(BaseCommand):
    help = 'Seeds the database with mock tasks and assets for Nexus Hub'

    def handle(self, *args, **options):
        self.stdout.write('Clearing existing database records...')
        Task.objects.all().delete()
        Asset.objects.all().delete()

        self.stdout.write('Seeding tasks...')
        today = datetime.date.today()

        tasks_to_create = [
            Task(title="Design Nexus Landing Page", description="Design modern dark glassmorphic landing page mockup with Figma.", status="DONE", priority="HIGH", due_date=today - datetime.timedelta(days=2)),
            Task(title="Refactor database structure", description="Optimize query indexes and setup relational models for multi-app integration.", status="IN_PROGRESS", priority="HIGH", due_date=today + datetime.timedelta(days=3)),
            Task(title="Write unit tests for dashboard widgets", description="Achieve 90%+ code coverage for task status and asset valuation widgets.", status="TODO", priority="MEDIUM", due_date=today + datetime.timedelta(days=5)),
            Task(title="Deploy staging environment", description="Setup automated CI/CD pipeline targeting AWS container cluster.", status="TODO", priority="HIGH", due_date=today + datetime.timedelta(days=2)),
            Task(title="Optimize asset tracking system", description="Configure automated depreciation schedules and telemetry aggregations.", status="IN_PROGRESS", priority="MEDIUM", due_date=today + datetime.timedelta(days=4)),
            Task(title="Conduct security review", description="Perform penetration tests and review settings.py for security vulnerabilities.", status="TODO", priority="LOW", due_date=today + datetime.timedelta(days=10)),
            Task(title="Draft release notes v1.0", description="Compile changelog, feature overview, and developer setups for distribution.", status="DONE", priority="LOW", due_date=today - datetime.timedelta(days=1)),
        ]
        Task.objects.bulk_create(tasks_to_create)

        self.stdout.write('Seeding inventory assets...')
        assets_to_create = [
            Asset(name="MacBook Pro M3 Max", category="HARDWARE", status="IN_USE", value=3499.00, assigned_to="Sarah Jenkins", date_acquired=today - datetime.timedelta(days=180)),
            Asset(name="Dell UltraSharp 32'' Monitor", category="HARDWARE", status="AVAILABLE", value=899.00, assigned_to="", date_acquired=today - datetime.timedelta(days=140)),
            Asset(name="IntelliJ IDEA Ultimate Subscription", category="SOFTWARE", status="IN_USE", value=599.00, assigned_to="David Miller", date_acquired=today - datetime.timedelta(days=60)),
            Asset(name="Adobe Creative Cloud Suite", category="SOFTWARE", status="MAINTENANCE", value=959.88, assigned_to="Emily Rose", date_acquired=today - datetime.timedelta(days=300)),
            Asset(name="Ergonomic Office Chair", category="OFFICE", status="IN_USE", value=450.00, assigned_to="Sarah Jenkins", date_acquired=today - datetime.timedelta(days=220)),
            Asset(name="AWS Cloud Cluster (Prod)", category="CLOUD", status="AVAILABLE", value=2450.00, assigned_to="", date_acquired=today - datetime.timedelta(days=400)),
            Asset(name="Azure Backup Storage", category="CLOUD", status="IN_USE", value=320.00, assigned_to="Michael Brown", date_acquired=today - datetime.timedelta(days=90)),
        ]
        Asset.objects.bulk_create(assets_to_create)

        self.stdout.write(self.style.SUCCESS('Successfully seeded database with mock tasks and assets!'))
