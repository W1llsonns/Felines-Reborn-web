from django.shortcuts import render
from .utils import get_multiplier_from_list, parse_rates
from users.permissions import require_role

def homepage(request):
    return render(request,'homepage.html')

def about(request):
    rates = parse_rates("config/Rates.ini")  # Load rates to ensure they are available for the about page
    raw = rates.get("DropAmountMultiplierByItemId", "")
    adena_rate = get_multiplier_from_list(raw, 57, default=1.0)  # Get the adena rate using item ID 57
    return render(request,'about.html', {'rates': rates, 'adena_rate': adena_rate})

@require_role("tester")
def download(request):
    return render(request,'download.html')

@require_role("admin")
def cms(request):
    return render(request,'cms.html')