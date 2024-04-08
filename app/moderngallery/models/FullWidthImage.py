from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

from filer.fields.image import FilerImageField

class FullWidthImageModel(CMSPlugin):
    picture = FilerImageField(
        verbose_name=_('Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    clickable = models.BooleanField(
        verbose_name=_('Klickbar'),
        default=False
    )
    def __str__(self):
        return "Bild (Volle Breite)"