from rest_framework import serializers
from .models import User, Machine, BreakdownReport

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'role', 'email']

class MachineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Machine
        fields = ['id', 'name', 'location', 'serial_number']

class BreakdownReportSerializer(serializers.ModelSerializer):
    # Make related fields read-only representations to avoid having to pass full objects on write
    reported_by = UserSerializer(read_only=True)
    assigned_to = UserSerializer(read_only=True)
    machine = MachineSerializer(read_only=True)

    # Allow writing foreign keys by their ID
    machine_id = serializers.PrimaryKeyRelatedField(
        queryset=Machine.objects.all(), source='machine', write_only=True
    )
    assigned_to_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role='maintenance_technician'), source='assigned_to', write_only=True, required=False, allow_null=True
    )

    class Meta:
        model = BreakdownReport
        fields = [
            'id', 'machine', 'machine_id', 'description', 'priority', 'status',
            'reported_by', 'assigned_to', 'assigned_to_id', 'created_at', 'updated_at'
        ]
        read_only_fields = ['status', 'reported_by', 'created_at', 'updated_at']

    def create(self, validated_data):
        # Set the reporter to the current user automatically
        validated_data['reported_by'] = self.context['request'].user
        return super().create(validated_data)
