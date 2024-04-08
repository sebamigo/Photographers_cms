from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

class MyFeaturesModel(CMSPlugin):
    title = models.CharField(max_length=150, blank=True, default=_('Und das sind meine Themen...'))

    def __str__(self):
        return self.title