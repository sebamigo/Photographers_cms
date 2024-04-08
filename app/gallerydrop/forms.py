from django import forms

from .models import DroppedImagePage, DroppedImage

def checkProtectedStringField(field: str, instanceField: str):
    if (not field) or field == "":
        if(instanceField == None or instanceField == ""):
            return False
        else:
            return True
    else:
        if (field == instanceField):
            return False
        else:
            return True

class DroppedImagePageForm(forms.ModelForm):

    def has_protected_fields(self):
        if checkProtectedStringField(self.data.get(DroppedImagePage.title.field.name), self.instance.title):
            return True
        if checkProtectedStringField(self.data.get(DroppedImagePage.description.field.name), self.instance.description):
            return True
        if checkProtectedStringField(self.data.get(DroppedImagePage.key.field.name), self.instance.key):
            return True
        return False
    
    class Meta:
        model = DroppedImagePage
        fields = '__all__'

class DroppedImageForm(forms.ModelForm):

    def has_protected_fields(self):
        if checkProtectedStringField(self.data.get(DroppedImage.title.field.name), self.instance.title):
            return True
        if checkProtectedStringField(self.data.get(DroppedImage.description.field.name), self.instance.description):
            return True
        return False
    
    class Meta:
        model = DroppedImage
        exclude = ['image']