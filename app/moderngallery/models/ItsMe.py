from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

from filer.fields.image import FilerImageField

class ItsMeModel(CMSPlugin):
    picture = FilerImageField(
        verbose_name=_('Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    title = models.CharField(max_length=150, blank=True, default=_('Der Blick durch die Linse'), help_text=_('Optional. Es kann auch ein TextPlugin verwendet werden.'))
    summary = models.TextField(blank=True, default=_('Lass dich nicht beirren und mach deine Fotos nicht selbst. Ich werde das sehr gerne für dich machen!'), help_text=_('Optional. Es kann auch ein TextPlugin verwendet werden.'))

    def __str__(self):
        return "Its Me..."