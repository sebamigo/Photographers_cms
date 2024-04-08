import json
import uuid
from django.db import models
from filer.fields.image import FilerImageField
from django.utils.translation import gettext_lazy as _

class PictureRating(models.TextChoices):
    YES = "YE", _("finde ich gut")
    MAYBE = "MA", _("vielleicht")
    NO = "NO", _("nein")

def generate_key():
    return str(uuid.uuid4())

class DroppedImagePage(models.Model):
    title = models.CharField(
        max_length=200
    )
    description = models.TextField(
        blank=True,
        null=True,
        default="Bitte wählen Sie die Bilder mit der grünen Flagge aus, die Sie für Ihr Objekt verwenden möchten. Die anderen Flaggen können Sie für Ihre Entscheidungsfindung verwenden.",
    )

    excepted_number_of_images = models.IntegerField()

    is_evaluated = models.BooleanField(default=False)

    key = models.CharField(max_length=36, default=generate_key, editable=False)

    def __str__(self):
        return "Dropped Image Page"
    
    class Meta:
        verbose_name = _('Bilder-Auswahl: Seite')
        verbose_name_plural = _('Bilder-Auswahl: Seiten')
    
    def get_data_as_json(self):
        to_json = {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "key": self.key,
            "excepted_number_of_images": self.excepted_number_of_images,
            "is_evaluated": self.is_evaluated
        }
        return json.dumps(to_json)


class DroppedImage(models.Model):
    imagePage = models.ForeignKey(
        DroppedImagePage,
        on_delete=models.CASCADE,
        related_name='images',
    )

    title = models.CharField(
        max_length=200,
        blank=True,
        null=True,
    )

    description = models.CharField(
        max_length=400,
        blank=True,
        null=True,
    )

    image = FilerImageField(
        verbose_name=_('Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )

    rating = models.CharField(
        max_length=2,
        choices=PictureRating,
        blank=True,
        null=True,
    )

    position = models.IntegerField(
        default=-1,
    )

    changed_at = models.DateTimeField(auto_now=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "Dropped Image"
    
    def get_data_as_json(self):
        to_json = {
            "id": self.id,
            "imagePage": self.imagePage.id,
            "title": self.title,
            "imageUrl": self.image.url,
            "changed_at": self.changed_at.strftime("%Y-%m-%d %H:%M:%S"),
            "position": self.position,
        }
        if self.description:
            to_json["description"] = self.description
        
        if self.rating:
            to_json["rating"] = self.rating

        return json.dumps(to_json)

class ImagePackage(models.Model):
    title = models.CharField(
        max_length=200
    )

    description = models.CharField(
        max_length=400,
        blank=True,
        null=True,
        default="Hier sind die fertigen Bilder, die Sie für Ihr Objekt ausgewählt haben. Sie können die Bilder jetzt herunterladen."
    )

    show_call_to_review = models.BooleanField(
        default=True,
        verbose_name="Zeige Nachfrage zur Bewertung"
    )
    call_to_review_title = models.CharField(
        max_length=200,
        blank=True,
        null=True,
        default="Ein Sache noch...",
        verbose_name="Nachfrage zur Bewertung: Titel"
    )
    call_to_review_text = models.CharField(
        max_length=400,
        blank=True,
        null=True,
        default="Bewerten Sie doch noch meine Arbeit! Ich würde mich riesig darüber freuen :)",
        verbose_name="Nachfrage zur Bewertung: Text"
    )

    key = models.CharField(max_length=36, default=generate_key, editable=False)

    def __str__(self):
        return "Image Package"

class PackedImage(models.Model):
    imagePage = models.ForeignKey(
        ImagePackage,
        on_delete=models.CASCADE,
        related_name='images',
    )

    image = FilerImageField(
        verbose_name=_('Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )

    def __str__(self):
        return "Packed Image"