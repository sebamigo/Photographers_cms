from django import forms
from captcha.fields import CaptchaField, CaptchaTextInput

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Div, Submit, HTML, Button, Row, Field, Column
from crispy_forms.bootstrap import AppendedText, PrependedText, FormActions, StrictButton

class CustomCaptchaTextInput(CaptchaTextInput):
    template_name = 'FormSnippet/CustomCaptchaTextInput.html'

    def get_context(self, name, value, attrs):
        context = super().get_context(name, value, attrs)
        context['id_prefix'] = self.id_prefix
        return context

class MessageForm(forms.Form):
    your_mail = forms.CharField(required=True)
    your_phone = forms.CharField(required=False)

    your_message = forms.CharField(
        widget = forms.Textarea(attrs={'rows':3}),
        required=True,
    )
    captcha = CaptchaField(
        widget=CustomCaptchaTextInput(id_prefix='msg')
    )

    helper = FormHelper()
    helper.form_show_labels = False
    helper.form_class = 'form-horizontal'
    helper.field_class = 'col-12'
    helper.layout = Layout(
        Field('your_mail', placeholder="Email-Adresse...", id='email-input'),
        Field('your_phone', placeholder="Telefonnummer (Optional)...", id='phone-input'),
        Field('your_message', placeholder="Ihre Nachricht...", id='message-input'),
        Field('captcha', placeholder="Bitte Code aus dem Bild eingeben..."),
        Div(
            StrictButton('Senden', css_class='btn btn-outline-light', id='button-contact'),
            css_class='d-flex flex-row-reverse mb-3'
            ),
        HTML('<div class="small text-white-50 text-center">{{ instance.data_governance }}</div>'),
    )

class InfoForm(forms.Form):
    captcha = CaptchaField(
        widget=CustomCaptchaTextInput(id_prefix='info')
    )

    helper = FormHelper()
    helper.form_show_labels = False
    helper.form_class = 'form-horizontal'
    helper.field_class = 'col-12'
    helper.layout = Layout(
        Field('captcha', placeholder="Bitte Code aus dem Bild eingeben..."),
        Div(
            StrictButton('Zeigen', css_class='btn btn-outline-light', id='button-show-contact'),
            css_class='d-flex flex-row-reverse mb-3'
            ),
    )