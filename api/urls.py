from django.urls import path
from . import views

app_name = "api"

urlpatterns = [
    path("agent/pending/", views.agent_pending),
    path("agent/mark/<int:pk>/", views.agent_mark),
]