from django.contrib import admin
from cms.extensions import PageExtensionAdmin

from .models import BackgroundImageExtension


class BackgroundImageExtensionAdmin(PageExtensionAdmin):
    pass

admin.site.register(BackgroundImageExtension, BackgroundImageExtensionAdmin)