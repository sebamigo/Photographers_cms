from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from moderngallery.models import FullWidthImageModel

@plugin_pool.register_plugin
class FullWidthImage(CMSPluginBase):
    model = FullWidthImageModel
    render_template = "Sections/FullWidthImage.html"
    name = _("Bild (Volle Breite)")
    module = _("Moderngallery - Section")
    cache = False
    allow_children = True

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context