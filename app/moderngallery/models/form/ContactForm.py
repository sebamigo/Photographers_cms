from django.db import models
from datetime import datetime
from django.utils.translation import gettext_lazy as _

class ContactRequestModel(models.Model):
    email_address = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    message = models.TextField()
    captchaScrore = models.FloatField(default=0.0)
    request_date = models.DateTimeField(default=datetime.now)

    class Meta:
        verbose_name = _("Kontaktanfrage")
        verbose_name_plural = _("Kontaktanfragen")

    def __str__(self):
        return self.email_address + " - " + self.request_date.strftime("%d.%m.%Y %H:%M:%S")