from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

from filer.fields.image import FilerImageField

from cms.models import Page
from datetime import datetime

class BlogpostPreviewModel(CMSPlugin):
    picture = FilerImageField(
        verbose_name=_('Banner Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    tag1_text = models.CharField(max_length=150, blank=True, default=_('Tag'))
    title = models.CharField(max_length=150, default=_('Blogpost Überschrift'))
    summary = models.TextField(blank=True)
    publish_date = models.DateTimeField(default=datetime.now)
    time_to_read = models.CharField(max_length=150, default=_('Lesezeit 30 min'))

    rounded_borders = models.BooleanField(default=True)
    
    class BackgroundColor(models.TextChoices):
        BLACK = "BL", _("Schwarz")
        WHITE = "WH", _("Weiß")
        #PRIMARY = "PR", _("Primär Farbe")

    background_color = models.CharField(
        max_length=2,
        choices=BackgroundColor,
        default=BackgroundColor.WHITE,
    )

    internal_link = models.ForeignKey(
        Page,
        verbose_name=_('Internal link'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
    )

    def __str__(self):
        return self.title