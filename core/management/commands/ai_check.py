from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from accounts.models import User
from core.services import ai_coach


class Command(BaseCommand):
    help = "Gemini anahtarını örnek bir cümleyle dener."

    def handle(self, *args, **options):
        user = User.objects.filter(is_superuser=True).first()
        if user is None:
            raise CommandError("Önce createsuperuser ile bir hesap aç.")
        try:
            feedback = ai_coach.coach_feedback(
                user, "en", "A2", "What did you do yesterday?", "Yesterday I go to the park with my friend."
            )
        except ai_coach.AIError as error:
            raise CommandError(f"{error} (model: {settings.AI_MODEL})") from error
        self.stdout.write(self.style.SUCCESS(f"Gemini çalışıyor (model: {settings.AI_MODEL})."))
        self.stdout.write(f"Doğal hâli: {feedback['natural_version']}")
        for item in feedback["corrections"]:
            self.stdout.write(f"- {item['original']} → {item['corrected']}: {item['explanation_tr']}")
