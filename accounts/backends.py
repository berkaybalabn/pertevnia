from django.conf import settings
from django.contrib.auth.backends import ModelBackend
from django.core.exceptions import PermissionDenied

from . import ratelimit
from .models import User

LOCK_SECONDS = 15 * 60
PER_ACCOUNT_AND_IP = 5
PER_ACCOUNT = 30
PER_IP = 30


class EmailOrUsernameBackend(ModelBackend):
    """E-posta veya kullanıcı adıyla giriş. Sınır burada olduğu için admin girişi de korunur."""

    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None or password is None:
            return None
        identifier = username.strip()
        lookup = "email__iexact" if "@" in identifier else "username__iexact"
        user = User.objects.filter(**{lookup: identifier}).first()
        # E-posta ile kullanıcı adını sırayla denemek ek hak kazandırmaz.
        account = user.pk if user else identifier.lower()
        ip = ratelimit.client_ip(request)

        allowed = (
            ratelimit.hit("login", account, ip, limit=PER_ACCOUNT_AND_IP, window=LOCK_SECONDS)
            and ratelimit.hit("login-ip", ip, limit=PER_IP, window=LOCK_SECONDS)
            and ratelimit.hit("login-account", account, limit=PER_ACCOUNT, window=LOCK_SECONDS)
        )
        if not allowed:
            if request is not None:
                request.login_locked = True
            raise PermissionDenied

        if user is None:
            User().set_password(password)  # Yanıt süresi hesabın varlığını ele vermesin.
            return None
        if not (user.check_password(password) and self.user_can_authenticate(user)):
            return None

        ratelimit.reset("login", account, ip)
        if settings.EMAIL_VERIFICATION and not user.email_verified:
            if request is not None:
                request.unverified_email = True
            return None
        return user
