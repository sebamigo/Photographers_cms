from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool
from django.conf import settings

from moderngallery.forms import ContactCall_MessageForm, ContactCall_InfoForm

from moderngallery.models import CallToActionModel

@plugin_pool.register_plugin
class ContactCall(CMSPluginBase):
    model = CallToActionModel
    render_template = "Sections/ContactCall.html"
    name = _("Kontakt Formular V2")
    module = _("Moderngallery - Section")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        context.update({
            'MessageForm': ContactCall_MessageForm(),
            'InfoForm': ContactCall_InfoForm()
            })
        return context