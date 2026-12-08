from django.apps import AppConfig
from django.db.models.signals import post_migrate


class CoreConfig(AppConfig):
    name = "core"
    verbose_name = "Pertevnia"

    def ready(self):
        from .rls import enable_rls

        post_migrate.connect(enable_rls, sender=self)
