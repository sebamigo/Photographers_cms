from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from moderngallery.models import BlogpostPreviewModel

@plugin_pool.register_plugin
class BlogpostPreview(CMSPluginBase):
    model = BlogpostPreviewModel
    render_template = "BlogpostPreview.html"
    name = _("Blogpost Vorschau")
    module = _("Moderngallery")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context