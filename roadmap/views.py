from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from . import forms
from .models import Map

# Create your views here.
def roadmap_view(request):
    maps = Map.objects.all()
    return render(request, 'roadmap/roadmap.html', {'maps': maps})

@login_required(login_url="/users/login/")
@staff_member_required
def add_map_view(request):
    if request.method == 'POST':
        form = forms.MapForm(request.POST)
        if form.is_valid():
            form.save()
            return roadmap_view(request)
    else:
        form = forms.MapForm()
    return render(request, 'roadmap/add_map.html', {'form': form})  