from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from moderngallery.models import PortfolioCarouselImageModel

@plugin_pool.register_plugin
class PortfolioCarouselImage(CMSPluginBase):
    model = PortfolioCarouselImageModel
    render_template = "Portfolio/PortfolioCarouselImage.html"
    name = _("Portfolio Bild")
    module = _("Moderngallery - Portfolio")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context