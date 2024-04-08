from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

class FooterModel(CMSPlugin):
    copyright = models.CharField(max_length=150, blank=True, default=_('© 2023 Max Muster'))

    def __str__(self):
        return self.copyright

class HeaderModel(CMSPlugin):
    pageTitle = models.CharField(max_length=150, blank=True, default=_('My Website'))
    animated = models.BooleanField(default=True)

    def __str__(self):
        return self.pageTitle