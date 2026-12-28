from django.conf import settings
from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=150, verbose_name="название")
    preview = models.ImageField(upload_to="courses/previews/", null=True, blank=True, verbose_name="превью (картинка)")
    descriptions = models.TextField(blank=True, null=True, verbose_name="описание")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="courses",
        verbose_name="владелец",
        help_text="создатель курса",
    )

    class Meta:
        verbose_name = "курс"
        verbose_name_plural = "курсы"

    def __str__(self):
        return self.name


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons", verbose_name="курс")
    name = models.CharField(max_length=150, verbose_name="название")
    descriptions = models.TextField(blank=True, null=True, verbose_name="описание")
    preview = models.ImageField(upload_to="lessons/previews/", null=True, blank=True, verbose_name="превью (картинка)")
    video_url = models.URLField(blank=True, null=True, verbose_name="ссылка на видео")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="lessons",
        verbose_name="владелец",
        help_text="создатель урока",
    )

    class Meta:
        verbose_name = "урок"
        verbose_name_plural = "уроки"

    def __str__(self):
        return self.name


class Subscription(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="subscriptions",
        verbose_name="пользователь",
    )
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="subscriptions", verbose_name="курс",)

    class Meta:
        verbose_name = "подписка"
        verbose_name_plural = "подписки"
        # пользователь не может дважды подписаться на один курс
        constraints = [
            models.UniqueConstraint(fields=("user", "course"), name="unique_user_course_subscription"),
        ]

    def __str__(self):
        return f"{self.user} → {self.course}"