from cms.plugin_base import CMSPluginBase
from django import forms
from django.utils.translation import gettext_lazy as _
from cms.plugin_pool import plugin_pool

from djangocms_video.cms_plugins import VideoPlayerPlugin
from djangocms_video.forms import VideoPlayerPluginForm

from moderngallery.models import CustomVideoPlayerModel

@plugin_pool.register_plugin
class CustomVideoPlayer(VideoPlayerPlugin):
    model = CustomVideoPlayerModel
    name = _("Custom Video Player")
    fieldsets = [
        (None, {
            'fields': (
                'template',
                'label',
                'video_ratio'
            )
        }),
        (_('Embed video'), {
            'classes': ('collapse',),
            'fields': (
                'embed_link',
                'parameters',
            )
        }),
        (_('Advanced settings'), {
            'classes': ('collapse',),
            'fields': (
                'poster',
                'attributes',
            )
        })
    ]