from django.utils import timezone

from django.http import JsonResponse
from django.shortcuts import render
from django.conf import settings
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import csrf_exempt

from users.models import GameAccountProvision

# Create your views here.
def _agent_auth_ok(request):
    header = request.headers.get("Authorization", "")
    return header == f"Bearer {settings.AGENT_TOKEN}"

@require_GET
def agent_pending(request):
    if not _agent_auth_ok(request):
        return JsonResponse({"detail": "Unauthorized"}, status=401)
    
    limit = int(request.GET.get("limit", 20))
    qs = (GameAccountProvision.objects.filter(status="PENDING").order_by("created_at")[:limit])

    qs = GameAccountProvision.objects.filter(status=GameAccountProvision.Status.PENDING).order_by("created_at")[:limit]

    data = [{
        "id": r.id, 
        "username": r.username, 
        "password_hash": r.password_hash
        } for r in qs]
    return JsonResponse(data, safe=False)

@require_POST
@csrf_exempt
def agent_mark(request, pk: int):
    if not _agent_auth_ok(request):
        return JsonResponse({"detail": "Unauthorized"}, status=401)
    
    import json
    payload = json.loads(request.body.decode("utf-8"))

    status = payload.get("status")
    error = payload.get("error")

    if status not in GameAccountProvision.Status.values:
        return JsonResponse({"detail": "Invalid status"}, status=400)

    row = GameAccountProvision.objects.get(pk=pk)
    row.status = status
    row.error_message = error if status == "FAILED" else None
    row.processed_at = timezone.now()
    row.save(update_fields=["status", "error_message", "processed_at"])

    return JsonResponse({"ok": True})