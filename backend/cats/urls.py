from django.urls import path
from . import views

urlpatterns = [
    path('cats/', views.SpyCatListCreate.as_view(), name='cat-list-create'),
    path('cats/<int:pk>/', views.SpyCatDetail.as_view(), name='cat-detail'),
    
    path('missions/', views.MissionListCreate.as_view(), name='mission-list-create'),
    path('missions/<int:pk>/', views.MissionDetail.as_view(), name='mission-detail'),
    path('missions/<int:pk>/assign/', views.MissionAssignCat.as_view(), name='mission-assign-cat'),
    
    path('missions/<int:mission_id>/targets/<int:target_id>/', views.TargetUpdate.as_view(), name='target-update'),
]

