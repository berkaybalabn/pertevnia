from django.db.models import Sum
from django.shortcuts import render


def dashboard(request):
    context = {}
    if request.user.is_authenticated:
        context["total_points"] = request.user.point_events.aggregate(total=Sum("points"))["total"] or 0
    return render(request, "dashboard.html", context)
