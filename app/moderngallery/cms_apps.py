from cms.app_base import CMSApp
from cms.apphook_pool import apphook_pool
from django.urls import path
from moderngallery import views


#@apphook_pool.register  # register the application
#class ContactFormApphook(CMSApp):
#    app_name = "contactForm"
#    name = "Contact Form Application"
#
#    def get_urls(self, page=None, language=None, **kwargs):
#        return [
#            path("requestContact/", views.RequestContact, name="requestContact"),
#        ]