from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.csrf import ensure_csrf_cookie

from .context import LANGUAGE_COOKIE, active_language
from .models import Language, Unit


def page(template):
    """Girişli sayfa iskeleti; içerik /api/ üzerinden JavaScript ile yüklenir."""

    @login_required
    @ensure_csrf_cookie
    def view(request):
        return render(request, template)

    return view


@ensure_csrf_cookie
def dashboard(request):
    return render(request, "dashboard.html")


@login_required
@ensure_csrf_cookie
def unit_detail(request, unit_id):
    unit = get_object_or_404(Unit, pk=unit_id)
    switched = active_language(request) != unit.language
    request.COOKIES[LANGUAGE_COOKIE] = unit.language  # menü ve rozet ünitenin diliyle çizilsin
    response = render(request, "unit_detail.html", {"unit": unit})
    # Başka dilden bir üniteye gelinirse seçim de o dile geçer.
    if switched:
        response.set_cookie(LANGUAGE_COOKIE, unit.language, max_age=31536000, samesite="Lax")
    return response


def set_language(request, code):
    if code not in Language.values:
        raise Http404
    target = request.GET.get("next", "/")
    if not url_has_allowed_host_and_scheme(target, {request.get_host()}, request.is_secure()):
        target = "/"
    if target.startswith("/uniteler/"):
        target = "/uniteler/"  # bir ünite tek dile aittir
    response = redirect(target)
    response.set_cookie(LANGUAGE_COOKIE, code, max_age=31536000, samesite="Lax")
    return response
