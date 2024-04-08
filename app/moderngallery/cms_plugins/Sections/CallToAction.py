from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool
from django.conf import settings

from moderngallery.forms import MessageForm, InfoForm

from moderngallery.models import CallToActionModel

@plugin_pool.register_plugin
class CallToAction(CMSPluginBase):
    model = CallToActionModel
    render_template = "Sections/CallToAction.html"
    name = _("Kontakt Formular")
    module = _("Moderngallery - Section")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        context.update({
            'RECAPTCHA_SITE_KEY': settings.RECAPTCHA_SITE_KEY,
            'MessageForm': MessageForm(),
            'InfoForm': InfoForm()
            })
        return context