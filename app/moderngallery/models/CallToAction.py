from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

class CallToActionModel(CMSPlugin):
    title = models.CharField(max_length=50, default=_('Sie möchten Kontakt aufnehmen?'))
    text = models.CharField(max_length=150, default=_('Dann schreiben Sie mir doch eine Nachricht!'))


    sending_message = models.CharField(max_length=150, default=_('Ihre Nachricht wird gerade versendet... 📨'))
    message_valid = models.CharField(max_length=150, default=_('Vielen Dank für Ihre Nachricht! Ich melde mich so schnell wie möglich 🙂'))
    message_invalid = models.CharField(max_length=150, default=_('Ihre Nachricht konnte leider nicht versendet werden. Bitte versuchen Sie es später noch einmal.'))
    data_governance = models.CharField(max_length=150, default=_('Ich lege Wert auf Datenschutz und werde Ihre Daten niemals teilen.'))

    def __str__(self):
        return self.title