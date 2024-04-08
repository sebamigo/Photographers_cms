from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

from filer.fields.image import FilerImageField

class PortfolioCarouselImageModel(CMSPlugin):
    image = FilerImageField(
        verbose_name=_('Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    image_height = models.IntegerField(
        verbose_name=_('Bildhöhe'),
        default=500
    )

    active_image = models.BooleanField(
        verbose_name=_('Das erste Bild?'),
        default=False
    )

    def __str__(self):
        return "Carousel Image"