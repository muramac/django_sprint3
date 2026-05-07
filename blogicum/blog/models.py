from django.contrib.auth import get_user_model
from django.db import models as m


User = get_user_model()
TITLE_SLICE = 25


class TimeModel(m.Model):
    """Флаг «Опубликовано» и время создания."""

    is_published = m.BooleanField(
        "Опубликовано",
        default=True,
        help_text="Снимите галочку, чтобы скрыть публикацию.",
    )
    created_at = m.DateTimeField("Добавлено", auto_now_add=True)

    class Meta:
        abstract = True


class Category(TimeModel):
    """Таблица с категориями."""

    title = m.CharField("Заголовок", max_length=256)
    description = m.TextField("Описание")
    slug = m.SlugField(
        "Идентификатор",
        unique=True,
        help_text=(
            "Идентификатор страницы для URL; разрешены символы "
            "латиницы, цифры, дефис и подчёркивание."
        ),
    )

    class Meta:
        verbose_name = "категория"
        verbose_name_plural = "Категории"

    def __str__(self) -> str:
        return self.title[:TITLE_SLICE]


class Location(TimeModel):
    """Таблица с географическими метками."""

    name = m.CharField("Название места", max_length=256)

    class Meta:
        verbose_name = "местоположение"
        verbose_name_plural = "Местоположения"

    def __str__(self) -> str:
        return self.name[:TITLE_SLICE]


class Post(TimeModel):
    """Таблица с данными о постах."""

    title = m.CharField("Заголовок", max_length=256)
    text = m.TextField("Текст")
    pub_date = m.DateTimeField(
        "Дата и время публикации",
        help_text=(
            "Если установить дату и время в "
            "будущем — можно делать отложенные публикации."
        ),
    )
    author = m.ForeignKey(
        User,
        on_delete=m.CASCADE,
        verbose_name="Автор публикации",
        related_name="authors",
    )
    location = m.ForeignKey(
        Location,
        on_delete=m.SET_NULL,
        blank=True,
        null=True,
        verbose_name="Местоположение",
        related_name="locations",
    )
    category = m.ForeignKey(
        Category,
        on_delete=m.SET_NULL,
        null=True,
        verbose_name="Категория",
        related_name="categories",
    )

    class Meta:
        verbose_name = "публикация"
        verbose_name_plural = "Публикации"
        ordering = ("-pub_date",)

    def __str__(self) -> str:
        return self.title[:TITLE_SLICE]
