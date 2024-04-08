from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from moderngallery.models import FooterModel, HeaderModel

@plugin_pool.register_plugin
class Footer(CMSPluginBase):
    model = FooterModel
    render_template = "StaticAliases/Footer.html"
    name = _("Footer")
    module = _("Moderngallery - Static")
    cache = False
    allow_children = True
    child_classes = ['LinkPlugin']

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context

@plugin_pool.register_plugin
class Header(CMSPluginBase):
    model = HeaderModel
    render_template = "StaticAliases/Header.html"
    name = _("Header")
    module = _("Moderngallery - Static")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context