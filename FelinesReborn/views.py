from pathlib import Path

from django.http import Http404, FileResponse
from django.shortcuts import render

from FelinesReborn import settings
from .utils import get_multiplier_from_list, parse_rates
from users.permissions import require_role

def homepage(request):
    return render(request,'homepage.html')

def about(request):
    rates = parse_rates("config/Rates.ini")  # Load rates to ensure they are available for the about page
    premium = parse_rates("config/PremiumSystem.ini")  # Load premium rates to ensure they are available for the about page
    raw = rates.get("DropAmountMultiplierByItemId", "")
    adena_rate = get_multiplier_from_list(raw, 57, default=1.0)  # Get the adena rate using item ID 57
    return render(request,'about.html', {'rates': rates, 'premium': premium, 'adena_rate': adena_rate})

@require_role("tester")
def download(request):
    return render(request,'download.html')

@require_role("admin")
def cms(request):
    return render(request,'cms.html')

def download_server_files(request):
    fp = Path(settings.BASE_DIR) / "config" / "l2.ini"

    if not fp.exists():
        raise Http404("File not found")
    
    response = FileResponse(open(fp, "rb"), as_attachment=True, filename="l2.ini")
    response["Content-Type"] = "text/plain; charset=utf-8"
    return response