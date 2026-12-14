from django.http import JsonResponse
from django.urls import path


def health(_request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("health/", health, name="health"),
    # The paths MozCloud's readiness probe and load balancer check.
    path("__lbheartbeat__", health),
    path("__heartbeat__", health),
    # Phase 6: path("api/", include("mozbeacon.api.urls")),
]
