from django.shortcuts import get_object_or_404, render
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
            return news_view(request)
    else:
        form = forms.NewsForm()
    return render(request, 'news/add_news.html', {'form': form})

def news_detail_view(request, news_id):
    item = get_object_or_404(News, id=news_id)   # albo pk=news_id
    return render(request, "news/news_detail.html", {"news": item})