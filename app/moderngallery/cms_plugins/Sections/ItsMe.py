from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from moderngallery.models import ItsMeModel

@plugin_pool.register_plugin
class ItsMe(CMSPluginBase):
    model = ItsMeModel
    render_template = "Sections/ItsMe.html"
    name = _("Its Me...")
    module = _("Moderngallery - Section")
    cache = False
    allow_children = True
    child_classes = ['TextPlugin', 'GridContainerPlugin']

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context