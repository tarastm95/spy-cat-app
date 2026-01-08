from rest_framework import serializers
from .models import SpyCat, Mission, Target
from .validators import validate_cat_breed


class SpyCatSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpyCat
        fields = ['id', 'name', 'years_of_experience', 'breed', 'salary', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate_breed(self, value):
        return validate_cat_breed(value)
    
    def validate_years_of_experience(self, value):
        if value < 0:
            raise serializers.ValidationError("Years of experience cannot be negative")
        return value
    
    def validate_salary(self, value):
        if value <= 0:
            raise serializers.ValidationError("Salary must be greater than 0")
        return value


class TargetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Target
        fields = ['id', 'name', 'country', 'notes', 'is_complete', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate(self, data):
        instance = self.instance
        if instance:
            if instance.is_complete and 'notes' in data and data['notes'] != instance.notes:
                raise serializers.ValidationError({
                    'notes': 'Cannot update notes for a completed target'
                })
            
            if instance.mission.is_complete and 'notes' in data and data['notes'] != instance.notes:
                raise serializers.ValidationError({
                    'notes': 'Cannot update notes for a target in a completed mission'
                })
        
        return data


class MissionSerializer(serializers.ModelSerializer):
    targets = TargetSerializer(many=True, read_only=True)
    cat_details = SpyCatSerializer(source='cat', read_only=True)
    
    class Meta:
        model = Mission
        fields = ['id', 'cat', 'cat_details', 'is_complete', 'targets', 'created_at', 'updated_at']
        read_only_fields = ['id', 'is_complete', 'created_at', 'updated_at']


class MissionCreateSerializer(serializers.Serializer):
    cat = serializers.PrimaryKeyRelatedField(
        queryset=SpyCat.objects.all(),
        required=False,
        allow_null=True
    )
    targets = serializers.ListField(
        child=serializers.DictField(),
        min_length=1,
        max_length=3
    )
    
    def validate_targets(self, value):
        if len(value) < 1 or len(value) > 3:
            raise serializers.ValidationError("Mission must have between 1 and 3 targets")
        
        for target_data in value:
            if 'name' not in target_data or 'country' not in target_data:
                raise serializers.ValidationError(
                    "Each target must have 'name' and 'country'"
                )
        
        return value
    
    def create(self, validated_data):
        targets_data = validated_data.pop('targets')
        cat = validated_data.get('cat', None)
        
        if cat:
            active_mission = Mission.objects.filter(cat=cat, is_complete=False).first()
            if active_mission:
                raise serializers.ValidationError({
                    'cat': f'Cat {cat.name} already has an active mission #{active_mission.id}'
                })
        
        mission = Mission.objects.create(cat=cat)
        
        for target_data in targets_data:
            Target.objects.create(
                mission=mission,
                name=target_data['name'],
                country=target_data['country'],
                notes=target_data.get('notes', ''),
                is_complete=target_data.get('is_complete', False)
            )
        
        return mission

