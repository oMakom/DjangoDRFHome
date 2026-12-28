import re
from urllib.parse import urlparse

from rest_framework.exceptions import ValidationError

# Дополняется по мере появления «родных» ресурсов платформы.
ALLOWED_LINK_HOSTS = (
    "youtube.com",          # разрешён по условию задания
    "skypro-lms.example",   # условный домен нашей/родной платформы
)

# Вытаскиваем из текста все http/https-ссылки
URL_PATTERN = re.compile(r"https?://[^\s\"'<>]+", re.IGNORECASE)


def _is_allowed(url: str) -> bool:
    hostname = urlparse(url).hostname or ""
    return any(
        hostname == host or hostname.endswith(f".{host}")
        for host in ALLOWED_LINK_HOSTS
    )


class YouTubeLinkValidator:
    """Запрещает сторонние ссылки в поле: и явный URL, и ссылку внутри текста."""

    def __init__(self, field):
        self.field = field

    def __call__(self, value):
        text = value.get(self.field)
        if not text:
            return

        for url in URL_PATTERN.findall(str(text)):
            if not _is_allowed(url):
                raise ValidationError(
                    f"В поле «{self.field}» разрешены только ссылки на: "
                    f"{', '.join(ALLOWED_LINK_HOSTS)}. "
                    f"Найдена недопустимая ссылка: {url}"
                )