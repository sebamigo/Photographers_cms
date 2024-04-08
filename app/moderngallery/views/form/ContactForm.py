from django.http import JsonResponse
from django.views.decorators.csrf import csrf_protect
from django.conf import settings
from moderngallery.models import ContactRequestModel
from django.core.mail import send_mail

from moderngallery.forms import MessageForm, InfoForm

from espocrmConnector.services import CrmConnector
import requests
import threading

@csrf_protect
def RequestContact(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if not form.is_valid():
            return CreateJsonResponse(False, form.errors)
        
        email = request.POST.get('your_mail', None)
        message = request.POST.get('your_message', None)
        phone = request.POST.get('your_phone', None)
        if CheckParameters(email, message) is False:
            return CreateJsonResponse(False, "Parameters missing.")
        
        messageToSend = (message
            + '\n\nE-Mail: ' + email
            + '\nTelefonnummer: ' + phone)

        SaveContactRequest(email, phone, message)
        threading.Thread(target=SendEmail, args=(messageToSend)).start()
        threading.Thread(target=CrmConnector.CreateLead, args=(email, phone, messageToSend)).start()

        return CreateJsonResponse(True, "Request successful.")
    else:
        return CreateJsonResponse(False, "Request not allowed.")


@csrf_protect
def RequestContactInformation(request):
    if request.method == 'GET':
        form = InfoForm(request.GET)
        if not form.is_valid():
            return CreateJsonResponse(False, form.errors)
        
        email = settings.CONTACT_EMAIL
        number = settings.CONTACT_NUMBER

        return CreateJsonResponse(True, {"email": email, "number": number})
    else:
        return CreateJsonResponse(False, "Request not allowed.")

def CheckParameters(email, message):
    if email is None or message is None or email == "" or message == "":
        return False
    return True

def CreateJsonResponse(success, response):
    return JsonResponse({
            'success': success,
            'response': response
        })

def SaveContactRequest(email, phone, message):
    contact_request = ContactRequestModel(
        email_address=email,
        message=message,
        phone=phone,
        captchaScrore=0.7
        )
    contact_request.save()

def SendEmail(message):
    send_mail(
        'Webseite: Neue Kontaktanfrage',
        message,
        settings.EMAIL_HOST_USER,
        [settings.EMAIL_SEND_TO],
        fail_silently=False
        )