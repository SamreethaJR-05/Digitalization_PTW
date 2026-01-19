from rest_framework import serializers
from .models import Permit, Contractor

class ContractorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contractor
        fields = ['id', 'name', 'contact_info']

class PermitSerializer(serializers.ModelSerializer):
    contractor = ContractorSerializer(read_only=True)  # show contractor info
    contractor_id = serializers.PrimaryKeyRelatedField(
        queryset=Contractor.objects.all(), source='contractor', write_only=True
    )

    class Meta:
        model = Permit
        fields = [
            'id', 'title', 'work_type', 'location', 'contractor', 'contractor_id',
            'status', 'requested_by', 'valid_from', 'valid_to'
        ]
