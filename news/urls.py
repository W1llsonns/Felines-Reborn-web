from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('news/', views.news_view, name='news'),
    path('addnews/', views.add_news_view, name='add_news'),
    path('news/<int:news_id>/', views.news_detail_view, name='news_detail'),
]
