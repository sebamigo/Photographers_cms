from django import forms

from bastipano.models.Panorama import PanoramaHotSpotModel


class PanoramaHotSpotEditForm(forms.ModelForm):
    
    class Meta:
        model = PanoramaHotSpotModel
        fields = '__all__'