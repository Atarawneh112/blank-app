from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('system_admin', 'System Admin'),
        ('plant_manager', 'Plant Manager'),
        ('maintenance_manager', 'Maintenance Manager'),
        ('maintenance_technician', 'Maintenance Technician'),
        ('production_supervisor', 'Production Supervisor'),
        ('warehouse_manager', 'Warehouse Manager'),
    )
    role = models.CharField(max_length=30, choices=ROLE_CHOICES, blank=False, null=False)

class Machine(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100, blank=True)
    serial_number = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class BreakdownReport(models.Model):
    PRIORITY_CHOICES = (
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    )
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('closed', 'Closed'),
    )

    machine = models.ForeignKey(Machine, on_delete=models.CASCADE, related_name='breakdown_reports')
    description = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    reported_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='reported_breakdowns')
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_breakdowns')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Breakdown on {self.machine.name} ({self.get_status_display()})"
