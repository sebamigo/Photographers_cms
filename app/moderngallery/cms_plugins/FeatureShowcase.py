from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from moderngallery.models import FeatureShowcaseModel

@plugin_pool.register_plugin
class FeatureShowcase(CMSPluginBase):
    model = FeatureShowcaseModel
    render_template = "FeatureShowcase.html"
    name = _("Feature Showcase")
    module = _("Moderngallery")
    cache = False
    allow_children = True
    child_classes = ['IconPlugin']

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context