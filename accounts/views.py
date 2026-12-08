from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth import views as auth_views
from django.db import IntegrityError, transaction
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.utils.http import urlsafe_base64_decode
from django.views.decorators.debug import sensitive_post_parameters

from . import emails, ratelimit
from .forms import EmailOnlyForm, LoginForm, SafePasswordResetForm, SignupForm, purge_stale_signups
from .models import User

HOUR = 60 * 60
TOO_MANY = "Çok fazla istek gönderildi. Bir süre sonra tekrar dene."


@sensitive_post_parameters("password")
def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = SignupForm(request.POST or None)
    if request.method == "POST":
        if not ratelimit.hit("signup", ratelimit.client_ip(request), limit=5, window=HOUR):
            form.add_error(None, TOO_MANY)
        else:
            purge_stale_signups()
            if form.is_valid() and _register(request, form):
                return redirect("signup_done" if settings.EMAIL_VERIFICATION else "dashboard")
    return render(request, "accounts/signup.html", {"form": form})


def _register(request, form):
    data = form.cleaned_data
    # Kayıtlı bir adres için ekranda fark gösterilmez; yalnızca adres sahibine e-posta gider.
    if User.objects.filter(email__iexact=data["email"]).exists():
        if not settings.EMAIL_VERIFICATION:  # e-posta gönderilemiyorsa kullanıcıya ekranda söylenir
            form.add_error("email", "Bu e-postayla bir hesap zaten var.")
            return False
        emails.send_already_registered(data["email"])
        return True
    try:
        with transaction.atomic():
            user = User.objects.create_user(data["username"], data["email"], data["password"])
    except IntegrityError:
        form.add_error(None, "Kayıt tamamlanamadı, lütfen tekrar dene.")
        return False
    if settings.EMAIL_VERIFICATION:
        emails.send_verification(user)
    else:
        login(request, user, backend=settings.AUTHENTICATION_BACKENDS[0])
    return True


def signup_done(request):
    return render(request, "accounts/signup_done.html")


def verify_email(request, uidb64, token):
    try:
        user = User.objects.get(pk=urlsafe_base64_decode(uidb64).decode())
    except (User.DoesNotExist, ValueError):
        user = None
    if user is None or not emails.verification_token.check_token(user, token):
        return render(request, "accounts/verify.html", {"valid": False}, status=400)
    # E-posta tarayıcıları bağlantıyı önceden açabildiği için onay POST ile yapılır.
    if request.method == "POST":
        user.email_verified = True
        user.save(update_fields=["email_verified", "email"])
        messages.success(request, "E-postan doğrulandı. Şimdi giriş yapabilirsin.")
        return redirect("login")
    return render(request, "accounts/verify.html", {"valid": True, "account": user})


def resend_verification(request):
    form = EmailOnlyForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data["email"].lower()
        ip = ratelimit.client_ip(request)
        if not (
            ratelimit.hit("resend-ip", ip, limit=10, window=HOUR)
            and ratelimit.hit("resend", email, limit=3, window=HOUR)
        ):
            form.add_error(None, TOO_MANY)
        else:
            user = User.objects.filter(email__iexact=email, email_verified=False, is_active=True).first()
            if user:
                emails.send_verification(user)
            return redirect("signup_done")
    return render(request, "accounts/resend.html", {"form": form})


class LoginView(auth_views.LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True
    # Gönderici hesap yoksa sıfırlama e-postası ulaşmaz; bağlantı gösterilmez.
    def get_context_data(self, **kwargs):
        return super().get_context_data(can_reset_password=bool(settings.EMAIL_HOST_USER), **kwargs)


class PasswordResetView(auth_views.PasswordResetView):
    template_name = "accounts/password_reset.html"
    form_class = SafePasswordResetForm
    email_template_name = "accounts/email/password_reset.txt"
    subject_template_name = "accounts/email/password_reset_subject.txt"
    success_url = reverse_lazy("password_reset_done")

    def form_valid(self, form):
        email = form.cleaned_data["email"].lower()
        ip = ratelimit.client_ip(self.request)
        if not (
            ratelimit.hit("reset-ip", ip, limit=10, window=HOUR)
            and ratelimit.hit("reset", email, limit=3, window=HOUR)
        ):
            form.add_error(None, TOO_MANY)
            return self.form_invalid(form)
        return super().form_valid(form)


class PasswordResetConfirmView(auth_views.PasswordResetConfirmView):
    template_name = "accounts/password_reset_confirm.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):
        response = super().form_valid(form)
        # Sıfırlama bağlantısını açmak adresin sahipliğini kanıtlar.
        User.objects.filter(pk=self.user.pk).update(email_verified=True)
        messages.success(self.request, "Parolan güncellendi. Yeni parolanla giriş yapabilirsin.")
        return response
