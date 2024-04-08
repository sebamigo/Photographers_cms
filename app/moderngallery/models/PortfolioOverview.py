from cms.models.pluginmodel import CMSPlugin
from django.db import models
from django.utils.translation import gettext_lazy as _

from cms.models import Page
from filer.fields.image import FilerImageField

class PortfolioGridModel(CMSPlugin):
    title = models.CharField(max_length=150, blank=True, default=_('Meine Projekte'))
    subtitle = models.CharField(max_length=200, blank=True, default=_('Architektur'))

    def __str__(self):
        return self.title

class PortfolioItemModel(CMSPlugin):
    title = models.CharField(max_length=150, blank=True, default=_('Meine Projekte'))
    subtitle = models.CharField(max_length=200, blank=True, default=_('Architektur'))

    def __str__(self):
        return self.title

class PortfolioRowModel(CMSPlugin):
    class Side(models.TextChoices):
        LEFT = "LE", _("Links")
        RIGHT = "RI", _("Rechts")
    
    big_image = FilerImageField(
        verbose_name=_('Großes Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    big_title = models.CharField(
        verbose_name=_('Großes Bild - Titel'),
        max_length=150,
        blank=True,
        default=_('Big Image')
    )

    big_internal_link = models.ForeignKey(
        Page,
        verbose_name=_('Großes Bild - Link'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='page_big_1',
    )

    primary_item_side = models.CharField(
        verbose_name=_('Großes Bild - Seite'),
        max_length=2,
        choices=Side,
        default=Side.LEFT,
    )
    
    small_1_image = FilerImageField(
        verbose_name=_('Kleines Bild 1'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    small_1_title = models.CharField(
        verbose_name=_('Kleines Bild 1 - Titel'),
        max_length=150,
        blank=True,
        default=_('Small 1 Image')
    )

    small_1_internal_link = models.ForeignKey(
        Page,
        verbose_name=_('Kleines Bild 1 - Link'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='page_small_1',
    )
    
    small_2_image = FilerImageField(
        verbose_name=_('Kleines Bild 2'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    small_2_title = models.CharField(
        verbose_name=_('Kleines Bild 2 - Titel'),
        max_length=150,
        blank=True,
        default=_('Small 2 Image')
    )

    small_2_internal_link = models.ForeignKey(
        Page,
        verbose_name=_('Kleines Bild 2 - Link'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='page_small_2',
    )

    def __str__(self):
        return self.big_title + " " + self.small_1_title + " " + self.small_2_title

class PortfolioLongRowModel(CMSPlugin):
    class Side(models.TextChoices):
        LEFT = "LE", _("Links")
        RIGHT = "RI", _("Rechts")
    
    big_image = FilerImageField(
        verbose_name=_('Großes Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    big_title = models.CharField(
        verbose_name=_('Großes Bild - Titel'),
        max_length=150,
        blank=True,
        default=_('Big Image')
    )

    big_internal_link = models.ForeignKey(
        Page,
        verbose_name=_('Großes Bild - Link'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )

    primary_item_side = models.CharField(
        verbose_name=_('Großes Bild - Seite'),
        max_length=2,
        choices=Side,
        default=Side.LEFT,
    )
    
    small_image = FilerImageField(
        verbose_name=_('Kleines Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    small_title = models.CharField(
        verbose_name=_('Kleines Bild - Titel'),
        max_length=150,
        blank=True,
        default=_('Small Image')
    )

    small_internal_link = models.ForeignKey(
        Page,
        verbose_name=_('Kleines Bild - Link'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    def __str__(self):
        return self.big_title + " " + self.small_title
    
class PortfolioRowSmallModel(CMSPlugin):
    small_1_image = FilerImageField(
        verbose_name=_('Kleines Bild 1'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    small_1_title = models.CharField(
        verbose_name=_('Kleines Bild 1 - Titel'),
        max_length=150,
        blank=True,
        default=_('Small 1 Image')
    )

    small_1_internal_link = models.ForeignKey(
        Page,
        verbose_name=_('Kleines Bild 1 - Link'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    
    small_2_image = FilerImageField(
        verbose_name=_('Kleines Bild 2'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    small_2_title = models.CharField(
        verbose_name=_('Kleines Bild 2 - Titel'),
        max_length=150,
        blank=True,
        default=_('Small 2 Image')
    )

    small_2_internal_link = models.ForeignKey(
        Page,
        verbose_name=_('Kleines Bild 2 - Link'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )

    small_3_image = FilerImageField(
        verbose_name=_('Kleines Bild 1'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    small_3_title = models.CharField(
        verbose_name=_('Kleines Bild 1 - Titel'),
        max_length=150,
        blank=True,
        default=_('Small 1 Image')
    )

    small_3_internal_link = models.ForeignKey(
        Page,
        verbose_name=_('Kleines Bild 3 - Link'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )

    def __str__(self):
        return self.small_1_title + " " + self.small_2_title + " " + self.small_3_title