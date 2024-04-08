from django.db import models
from cms.extensions import PageExtension
from cms.extensions.extension_pool import extension_pool


class BackgroundImageExtension(PageExtension):
    backgroundImage = models.ImageField(upload_to='backgrounds')


extension_pool.register(BackgroundImageExtension)