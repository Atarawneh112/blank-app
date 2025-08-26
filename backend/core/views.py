from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Machine, BreakdownReport, User
from .serializers import MachineSerializer, BreakdownReportSerializer, UserSerializer
from .permissions import IsAdminOrReadOnly, IsProductionSupervisor, IsMaintenanceManager, IsMaintenanceTechnician

class MachineViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows machines to be viewed or edited.
    """
    queryset = Machine.objects.all()
    serializer_class = MachineSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]

class BreakdownReportViewSet(viewsets.ModelViewSet):
    """
    API endpoint for handling breakdown reports.
    """
    queryset = BreakdownReport.objects.all().order_by('-created_at')
    serializer_class = BreakdownReportSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """
        This view should return a list of all the reports
        for the currently authenticated user.
        """
        user = self.request.user
        if user.role == 'production_supervisor':
            return BreakdownReport.objects.filter(reported_by=user)
        elif user.role == 'maintenance_technician':
            return BreakdownReport.objects.filter(assigned_to=user)
        elif user.role in ['maintenance_manager', 'plant_manager', 'system_admin']:
            return BreakdownReport.objects.all()
        return BreakdownReport.objects.none() # Should not happen for authenticated users with roles

    def get_permissions(self):
        """
        Instantiates and returns the list of permissions that this view requires.
        """
        if self.action == 'create':
            self.permission_classes = [IsAuthenticated, IsProductionSupervisor]
        elif self.action in ['update', 'partial_update', 'destroy', 'assign']:
            self.permission_classes = [IsAuthenticated, IsMaintenanceManager]
        elif self.action == 'update_status':
             self.permission_classes = [IsAuthenticated, IsMaintenanceTechnician | IsMaintenanceManager]
        return super().get_permissions()

    @action(detail=True, methods=['put'], url_path='assign')
    def assign(self, request, pk=None):
        """
        Assign a breakdown report to a maintenance technician.
        """
        report = self.get_object()
        technician_id = request.data.get('technician_id')
        try:
            technician = User.objects.get(id=technician_id, role='maintenance_technician')
        except User.DoesNotExist:
            return Response({'error': 'Technician not found.'}, status=status.HTTP_404_NOT_FOUND)

        report.assigned_to = technician
        report.status = 'in_progress'
        report.save()
        serializer = self.get_serializer(report)
        return Response(serializer.data)

    @action(detail=True, methods=['put'], url_path='update-status')
    def update_status(self, request, pk=None):
        """
        Update the status of a breakdown report.
        """
        report = self.get_object()

        # A technician can only update a report assigned to them
        if request.user.role == 'maintenance_technician' and report.assigned_to != request.user:
            return Response({'error': 'You are not authorized to update this report.'}, status=status.HTTP_403_FORBIDDEN)

        new_status = request.data.get('status')
        if new_status not in [s[0] for s in BreakdownReport.STATUS_CHOICES]:
            return Response({'error': 'Invalid status.'}, status=status.HTTP_400_BAD_REQUEST)

        report.status = new_status
        report.save()
        serializer = self.get_serializer(report)
        return Response(serializer.data)
