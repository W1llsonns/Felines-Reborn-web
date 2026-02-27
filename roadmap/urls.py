from django.urls import path
from . import views

app_name = 'roadmap'

urlpatterns = [
    path('roadmap/', views.roadmap_view, name='roadmap'),
    path('add_map/', views.add_map_view, name='add_map'),
]
