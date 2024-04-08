from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

from cms.models import Page

class FeatureShowcaseModel(CMSPlugin):
    title = models.CharField(max_length=50, default=_('Featured title'))
    text = models.CharField(max_length=150, default=_('Paragraph of text beneath the heading to explain the heading. Here is just a bit more text.'))
    internal_link = models.ForeignKey(
        Page,
        verbose_name=_('Internal link'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
    )

    def __str__(self):
        return self.title