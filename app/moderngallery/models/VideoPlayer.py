from cms.models.pluginmodel import CMSPlugin
from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from djangocms_video.models import VideoPlayer

class CustomVideoPlayerModel(VideoPlayer):
    class Ratio(models.TextChoices):
        ONE_TO_ONE = "1x1", _("1x1")
        FOUR_TO_THREE = "4x3", _("4x3")
        SIXTEEN_TO_NINE = "16x9", _("16x9")
        TWENTYONE_TO_NINE = "21x9", _("21x9")

    video_ratio = models.CharField(
        verbose_name=_('Seitenverhältnis'),
        max_length=5,
        choices=Ratio,
        default=Ratio.SIXTEEN_TO_NINE,
    )