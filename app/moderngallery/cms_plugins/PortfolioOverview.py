from cms.plugin_base import CMSPluginBase
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from moderngallery.models import PortfolioGridModel, PortfolioItemModel, PortfolioRowModel, PortfolioLongRowModel, PortfolioRowSmallModel

@plugin_pool.register_plugin
class PortfolioGrid(CMSPluginBase):
    model = PortfolioGridModel
    render_template = "PortfolioOverview/PortfolioGrid.html"
    name = _("Portfolio Raster")
    module = _("Moderngallery - Section")
    cache = False
    allow_children = True
    child_classes = ['PortfolioItem']

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context

@plugin_pool.register_plugin
class PortfolioItem(CMSPluginBase):
    model = PortfolioItemModel
    render_template = "PortfolioOverview/PortfolioItem.html"
    name = _("Portfolio Item")
    module = _("Moderngallery")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context

@plugin_pool.register_plugin
class PortfolioRow(CMSPluginBase):
    model = PortfolioRowModel
    render_template = "PortfolioOverview/PortfolioRow.html"
    name = _("Portfolio Row")
    module = _("Moderngallery")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context

@plugin_pool.register_plugin
class PortfolioLongRow(CMSPluginBase):
    model = PortfolioLongRowModel
    render_template = "PortfolioOverview/PortfolioLongRow.html"
    name = _("Portfolio Long Row")
    module = _("Moderngallery")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context

@plugin_pool.register_plugin
class PortfolioRowSmall(CMSPluginBase):
    model = PortfolioRowSmallModel
    render_template = "PortfolioOverview/PortfolioRowSmall.html"
    name = _("Portfolio Row - Small")
    module = _("Moderngallery")
    cache = False

    def render(self, context, instance, placeholder):
        context = super().render(context, instance, placeholder)
        return context