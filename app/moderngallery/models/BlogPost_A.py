from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

from filer.fields.image import FilerImageField

class BlogPost_A_SingleImageRowModel(CMSPlugin):
    image = FilerImageField(
        verbose_name=_('Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )

    image_height = models.PositiveIntegerField(
        verbose_name=_('Bildhöhe'),
        default=400,
    )

    def __str__(self):
        return "Ein Bild Reihe"

class BlogPost_A_TwoImageRowModel(CMSPlugin):
    image_1 = FilerImageField(
        verbose_name=_('Bild 1'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )

    image_2 = FilerImageField(
        verbose_name=_('Bild 2'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )

    image_height = models.PositiveIntegerField(
        verbose_name=_('Bildhöhe'),
        default=400,
    )
    

    def __str__(self):
        return "Zwei Bilder Reihe"