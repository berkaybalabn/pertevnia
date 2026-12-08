from .models import Language, LanguageProfile

LANGUAGE_COOKIE = "dil"


def active_language(request):
    code = request.COOKIES.get(LANGUAGE_COOKIE)
    return code if code in Language.values else Language.EN


def navigation(request):
    if not request.user.is_authenticated:
        return {}
    language = active_language(request)
    profile = LanguageProfile.objects.filter(user=request.user, language=language).first()
    return {"study_language": language, "study_level": profile.current_level if profile else "A1"}
