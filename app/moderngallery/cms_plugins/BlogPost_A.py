from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from moderngallery.models import BlogPost_A_TwoImageRowModel, BlogPost_A_SingleImageRowModel


@plugin_pool.register_plugin
class BlogPost_A_SingleImageRow(CMSPluginBase):
    model = BlogPost_A_SingleImageRowModel
    render_template = "BlogPost_A/SingleImageRow.html"
    name = _("Ein Bild Reihe")
    module = _("Moderngallery - Blog Post A")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context

@plugin_pool.register_plugin
class BlogPost_A_TwoImageRow(CMSPluginBase):
    model = BlogPost_A_TwoImageRowModel
    render_template = "BlogPost_A/TwoImageRow.html"
    name = _("Zwei Bilder Reihe")
    module = _("Moderngallery - Blog Post A")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context