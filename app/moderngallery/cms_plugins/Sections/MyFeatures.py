from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from moderngallery.models import MyFeaturesModel

@plugin_pool.register_plugin
class MyFeatures(CMSPluginBase):
    model = MyFeaturesModel
    render_template = "Sections/MyFeatures.html"
    name = _("My Features")
    module = _("Moderngallery - Section")
    cache = False
    allow_children = True
    child_classes = ['FeatureShowcase']

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context