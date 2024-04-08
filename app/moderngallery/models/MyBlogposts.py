from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

class MyBlogpostModel(CMSPlugin):
    title = models.CharField(max_length=150, blank=True, default=_('Aus meinem Blog'))
    summary = models.TextField(blank=True, default=_('Wahre Schönheit entsteht nur um 3 Uhr morgens!'))

    def __str__(self):
        return self.title