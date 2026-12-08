from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models
from django.db.models.functions import Lower


class PertevniaUserManager(UserManager):
    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault("email_verified", True)
        return super().create_superuser(username, email, password, **extra_fields)


class User(AbstractUser):
    """E-posta ve kullanıcı adı büyük/küçük harf ayrımı olmadan benzersizdir."""

    email = models.EmailField("e-posta", unique=True)
    # is_active yönetici engeli için kalır; doğrulama ayrı tutulur.
    email_verified = models.BooleanField("e-posta doğrulandı", default=False)

    objects = PertevniaUserManager()

    class Meta(AbstractUser.Meta):
        constraints = [
            models.UniqueConstraint(Lower("username"), name="user_username_ci_unique"),
            models.UniqueConstraint(Lower("email"), name="user_email_ci_unique"),
        ]

    def save(self, *args, **kwargs):
        self.email = self.email.strip().lower()
        super().save(*args, **kwargs)


class Attempt(models.Model):
    """Deneme sınırı sayacı. Serverless ortamda bellek paylaşılmadığı için veritabanında."""

    key = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [models.Index(fields=["key", "created_at"])]
