from django.conf import settings
from espocrmConnector.clients import EspoAPI


class CrmConnector():

    def CreateLead(email, phone, description):
        if not settings.ESPOCRM_CONNECTOR_ENABLED:
            return
        
        api_key = settings.ESPOCRM_API_KEY
        url = settings.ESPOCRM_URL

        client = EspoAPI(url, api_key)

        # Create a lead
        data = {
            'firstName': 'TBD',
            'lastName': 'TBD',
            'emailAddress': email,
            'source': 'Web Site',
            'description': description
        }
        client.request('POST', 'Lead', data)