from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import User, Machine, BreakdownReport
from django.contrib.auth.hashers import make_password

class BreakdownReportAPITests(APITestCase):
    def setUp(self):
        # Create users with different roles
        self.supervisor = User.objects.create_user(username='supervisor', password='password123', role='production_supervisor')
        self.manager = User.objects.create_user(username='manager', password='password123', role='maintenance_manager')
        self.technician = User.objects.create_user(username='technician', password='password123', role='maintenance_technician')

        # Create a machine
        self.machine = Machine.objects.create(name='Test Machine', serial_number='TEST001')

    def get_token(self, username, password):
        """Helper function to get JWT token for a user."""
        url = reverse('token_obtain_pair')
        response = self.client.post(url, {'username': username, 'password': password}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        return response.data['access']

    def test_supervisor_can_create_report(self):
        """
        Ensure a production supervisor can create a breakdown report.
        """
        token = self.get_token('supervisor', 'password123')
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

        url = reverse('breakdownreport-list')
        data = {'machine_id': self.machine.id, 'description': 'Test description', 'priority': 'high'}
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(BreakdownReport.objects.count(), 1)
        self.assertEqual(BreakdownReport.objects.get().reported_by, self.supervisor)

    def test_technician_cannot_create_report(self):
        """
        Ensure a maintenance technician cannot create a breakdown report.
        """
        token = self.get_token('technician', 'password123')
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

        url = reverse('breakdownreport-list')
        data = {'machine_id': self.machine.id, 'description': 'Technician report', 'priority': 'low'}
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(BreakdownReport.objects.count(), 0)

    def test_manager_can_assign_report(self):
        """
        Ensure a maintenance manager can assign a report to a technician.
        """
        # First, a supervisor creates a report
        report = BreakdownReport.objects.create(
            machine=self.machine,
            description='Initial report',
            reported_by=self.supervisor
        )

        # Then, the manager assigns it
        token = self.get_token('manager', 'password123')
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

        url = reverse('breakdownreport-assign', kwargs={'pk': report.pk})
        data = {'technician_id': self.technician.id}
        response = self.client.put(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        report.refresh_from_db()
        self.assertEqual(report.assigned_to, self.technician)
        self.assertEqual(report.status, 'in_progress')

    def test_supervisor_cannot_assign_report(self):
        """
        Ensure a production supervisor cannot assign a report.
        """
        report = BreakdownReport.objects.create(
            machine=self.machine,
            description='Initial report',
            reported_by=self.supervisor
        )

        token = self.get_token('supervisor', 'password123')
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

        url = reverse('breakdownreport-assign', kwargs={'pk': report.pk})
        data = {'technician_id': self.technician.id}
        response = self.client.put(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        report.refresh_from_db()
        self.assertIsNone(report.assigned_to)

    def test_technician_can_update_status_of_assigned_report(self):
        """
        Ensure a technician can update the status of a report assigned to them.
        """
        report = BreakdownReport.objects.create(
            machine=self.machine,
            description='Assigned report',
            reported_by=self.supervisor,
            assigned_to=self.technician,
            status='in_progress'
        )

        token = self.get_token('technician', 'password123')
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

        url = reverse('breakdownreport-update-status', kwargs={'pk': report.pk})
        data = {'status': 'completed'}
        response = self.client.put(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        report.refresh_from_db()
        self.assertEqual(report.status, 'completed')
