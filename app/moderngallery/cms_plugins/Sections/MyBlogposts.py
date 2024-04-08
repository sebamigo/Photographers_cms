from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from moderngallery.models import MyBlogpostModel

@plugin_pool.register_plugin
class MyBlogposts(CMSPluginBase):
    model = MyBlogpostModel
    render_template = "Sections/MyBlogposts.html"
    name = _("My Blogposts")
    module = _("Moderngallery - Section")
    cache = False
    allow_children = True
    child_classes = ['BlogpostPreview']

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context