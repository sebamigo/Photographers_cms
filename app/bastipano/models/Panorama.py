import json, uuid
from django.db import models
from djangocms_attributes_field.fields import AttributesField
from filer.fields.image import FilerImageField, FilerFileField
from django.utils.translation import gettext_lazy as _

class PanoramaImageType(models.TextChoices):
    EQUIRECTANGULAR = "equirectangular", _("Equirectangular")
    CUBEMAP = "cubemap", _("Cubemap")
    MULTIRES = "multires", _("Multires")

class HotSpotType(models.TextChoices):
    INFO = "INFO", _("Info Hotspot")
    LINK = "LINK", _("Raum Link Hotspot")

def generate_key():
    return str(uuid.uuid4())

class PanoramaModel(models.Model):
    title = models.CharField(max_length=200)

    height = models.IntegerField(default=400)

    description = models.TextField(
        blank=True,
        null=True,
    )

    initalPanoramaRoom = models.OneToOneField(
        'PanoramaRoomModel',
        on_delete=models.SET_NULL,
        related_name='initial_panorama_room',
        null=True,
        blank=True,
    )

    sceneFadeDuration = models.FloatField(default=1000)
    autoLoad = models.BooleanField(default=True)

    key = models.CharField(max_length=36, default=generate_key, editable=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def get_data_as_json(self):
        to_json = {
            "id": self.id,
            "title": self.title,
            "height": self.height,
            "sceneFadeDuration": self.sceneFadeDuration,
            "autoLoad": self.autoLoad,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        }
        if self.description:
            to_json["description"] = self.description
        if self.initalPanoramaRoom:
            to_json["initalPanoramaRoomId"] = self.initalPanoramaRoom.id
        return json.dumps(to_json)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = _('Panorama')
        verbose_name_plural = _('Panoramas')

class PanoramaRoomModel(models.Model):
    panorama = models.ForeignKey(
        PanoramaModel,
        on_delete=models.CASCADE,
        related_name='panorama_rooms',
    )
    title = models.CharField(default=_('Panorama Raum'), max_length=200)
    hfov = models.FloatField(default=110)
    pitch = models.FloatField(default=0)
    yaw = models.FloatField(default=0)
    northOffset = models.FloatField(default=0)
    type = models.CharField(
        max_length=20,
        choices=PanoramaImageType,
        default=PanoramaImageType.EQUIRECTANGULAR,
    )
    image = FilerImageField(
        verbose_name=_('Panorama-Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('Panorama Raum')
        verbose_name_plural = _('Panorama Räume')

    def get_data_as_json(self):
        to_json = {
            "id": self.id,
            "title": self.title,
            "hfov": self.hfov,
            "pitch": self.pitch,
            "yaw": self.yaw,
            "type": self.type,
            "northOffset": self.northOffset,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        }
        if self.image:
            to_json["imageUrl"] = self.image.url

        return json.dumps(to_json)

class PanoramaHotSpotModel(models.Model):
    panorama_room = models.ForeignKey(
        PanoramaRoomModel,
        on_delete=models.CASCADE,
        related_name='hotspots',
    )
    pitch = models.FloatField(default=0)
    yaw = models.FloatField(default=0)
    
    hotSpotType = models.CharField(
        max_length=4,
        choices=HotSpotType,
        default=HotSpotType.INFO,
    )

    text = models.CharField(max_length=200, blank=True, null=True)
    URL = models.URLField(blank=True, null=True)
    sceneId = models.CharField(max_length=200, blank=True, null=True)
    cssClass = models.CharField(max_length=200, blank=True, null=True)
    video = FilerFileField(
        verbose_name=_('Hotspot-Video'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    image = FilerImageField(
        verbose_name=_('Hotspot-Bild'),
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    width = models.FloatField(blank=True, null=True)
    attributes = AttributesField()
    targetPitch = models.FloatField(blank=True, null=True)
    targetYaw = models.FloatField(blank=True, null=True)
    targetHfov = models.FloatField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "HotSpot"

    class Meta:
        verbose_name = _('Panorama Hotspot')
        verbose_name_plural = _('Panorama Hotspots')

    def get_data_as_json(self):
        to_json = {
            "id": self.id,
            "pitch": self.pitch,
            "yaw": self.yaw,
            "hotSpotType": self.hotSpotType,
            "text": self.text,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        }
        if self.URL:
            to_json["URL"] = self.URL
        if self.sceneId:
            to_json["sceneId"] = self.sceneId
        if self.cssClass:
            to_json["cssClass"] = self.cssClass
        if self.video:
            to_json["video"] = self.video.url
        if self.image:
            to_json["image"] = self.image.url
        if self.width:
            to_json["width"] = self.width
        if self.attributes:
            to_json["attributes"] = self.attributes
        if self.targetPitch:
            to_json["targetPitch"] = self.targetPitch
        if self.targetYaw:
            to_json["targetYaw"] = self.targetYaw
        if self.targetHfov:
            to_json["targetHfov"] = self.targetHfov
        
        return json.dumps(to_json)