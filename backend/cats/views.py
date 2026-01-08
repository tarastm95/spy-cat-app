from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import SpyCat, Mission, Target
from .serializers import (
    SpyCatSerializer, 
    MissionSerializer, 
    MissionCreateSerializer,
    TargetSerializer
)


class SpyCatListCreate(APIView):
    def get(self, request):
        cats = SpyCat.objects.all()
        serializer = SpyCatSerializer(cats, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = SpyCatSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SpyCatDetail(APIView):
    def get(self, request, pk):
        cat = get_object_or_404(SpyCat, pk=pk)
        serializer = SpyCatSerializer(cat)
        return Response(serializer.data)
    
    def patch(self, request, pk):
        cat = get_object_or_404(SpyCat, pk=pk)
        
        allowed_fields = {'salary'}
        data = {k: v for k, v in request.data.items() if k in allowed_fields}
        
        serializer = SpyCatSerializer(cat, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        cat = get_object_or_404(SpyCat, pk=pk)
        cat.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class MissionListCreate(APIView):
    def get(self, request):
        missions = Mission.objects.all()
        serializer = MissionSerializer(missions, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = MissionCreateSerializer(data=request.data)
        if serializer.is_valid():
            mission = serializer.save()
            result_serializer = MissionSerializer(mission)
            return Response(result_serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MissionDetail(APIView):
    def get(self, request, pk):
        mission = get_object_or_404(Mission, pk=pk)
        serializer = MissionSerializer(mission)
        return Response(serializer.data)
    
    def delete(self, request, pk):
        mission = get_object_or_404(Mission, pk=pk)
        
        if mission.cat is not None:
            return Response(
                {'error': 'Cannot delete a mission that is assigned to a cat'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        mission.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class MissionAssignCat(APIView):
    def patch(self, request, pk):
        mission = get_object_or_404(Mission, pk=pk)
        
        cat_id = request.data.get('cat_id')
        if not cat_id:
            return Response(
                {'error': 'cat_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        cat = get_object_or_404(SpyCat, pk=cat_id)
        
        active_mission = Mission.objects.filter(cat=cat, is_complete=False).exclude(pk=mission.pk).first()
        if active_mission:
            return Response(
                {'error': f'Cat {cat.name} already has an active mission #{active_mission.id}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        mission.cat = cat
        mission.save()
        
        serializer = MissionSerializer(mission)
        return Response(serializer.data)


class TargetUpdate(APIView):
    def patch(self, request, mission_id, target_id):
        mission = get_object_or_404(Mission, pk=mission_id)
        target = get_object_or_404(Target, pk=target_id, mission=mission)
        
        serializer = TargetSerializer(target, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            mission.check_and_update_completion()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
