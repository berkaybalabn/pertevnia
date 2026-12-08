import hashlib
from datetime import timedelta

from django.conf import settings
from django.utils import timezone

from .models import Attempt


def client_ip(request):
    if request is None:
        return "unknown"
    # Bu başlığa yalnızca onu kendisi yazan bir proxy (Vercel) arkasında güvenilir.
    if settings.TRUST_PROXY_HEADERS:
        forwarded = request.META.get("HTTP_X_REAL_IP") or request.META.get("HTTP_X_FORWARDED_FOR", "")
        if forwarded:
            return forwarded.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR", "unknown")


def _digest(parts):
    return hashlib.sha256("|".join(str(p) for p in parts).encode()).hexdigest()


def hit(*parts, limit, window):
    """Bir denemeyi sayar; sınır içindeyse True döner.

    Önce yazıp sonra saydığı için eşzamanlı istekler sınırı aşamaz.
    Reddedilen denemeler saklanmaz, böylece kilit süresi uzamaz.
    """
    key = _digest(parts)
    since = timezone.now() - timedelta(seconds=window)
    attempt = Attempt.objects.create(key=key)
    if Attempt.objects.filter(key=key, created_at__gte=since).count() > limit:
        attempt.delete()
        return False
    Attempt.objects.filter(created_at__lt=timezone.now() - timedelta(days=1)).delete()
    return True


def reset(*parts):
    Attempt.objects.filter(key=_digest(parts)).delete()
