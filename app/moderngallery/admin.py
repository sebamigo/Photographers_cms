from django.contrib import admin

from .models import ContactRequestModel, CustomVideoPlayerModel

admin.site.register(ContactRequestModel)

admin.site.register(CustomVideoPlayerModel)