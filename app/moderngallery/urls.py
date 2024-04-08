from django.urls import path

from . import views

urlpatterns = [
    path("ContactForm/requests/", views.RequestContact, name="requestContact"),
    path("ContactForm/contactInformations/", views.RequestContactInformation, name="requestContactInformation"),

    path("ContactCall/requests/", views.ContactCall_RequestContact, name="requestContactCall"),
    path("ContactCall/contactInformations/", views.ContactCall_RequestContactInformation, name="requestContactCallInformation"),
]