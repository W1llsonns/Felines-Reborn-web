from django.shortcuts import render
from .models import News
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from . import forms

# Create your views here.
def news_view(request):
    news = News.objects.all().order_by('-created_at')
    return render(request, 'news/news.html', {'news': news})

@login_required(login_url="/users/login/")
@staff_member_required
def add_news_view(request):
    if request.method == 'POST':
        form = forms.NewsForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'news/addnews.html', {'form': form, 'success': True})
    else:
        form = forms.NewsForm()
    return render(request, 'news/addnews.html', {'form': form})
