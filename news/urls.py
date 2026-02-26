from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('news/', views.news_view, name='news'),
    path('addnews/', views.add_news_view, name='add_news'),
]
