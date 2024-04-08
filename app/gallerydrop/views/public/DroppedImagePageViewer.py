from django.views.generic import TemplateView

from django.shortcuts import get_object_or_404, render
from django.core.exceptions import PermissionDenied, BadRequest

from gallerydrop.models import DroppedImagePage


class DroppedImagePageViewer(TemplateView):
    template_name = "gallerydrop/public/GallerydropViewer.html"

    def hasValidKey(self, requestKey, imagePage: DroppedImagePage):
        if not requestKey == imagePage.key:
            raise PermissionDenied
        return True
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if self.request.method == 'GET':
            key = self.request.GET.get("k", None)
            imagePage = get_object_or_404(DroppedImagePage, pk=kwargs["pk"])
            if self.hasValidKey(key, imagePage):
                context["object"] = imagePage
                context["edit_key"] = key
        
        return context