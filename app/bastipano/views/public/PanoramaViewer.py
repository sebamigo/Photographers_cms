

from django.shortcuts import get_object_or_404, render
from django.core.exceptions import PermissionDenied, BadRequest

from bastipano.models.Panorama import PanoramaModel

def view_Panorama(request, pk):
    if request.method == 'GET':
        key = request.GET.get("k", None)
        panorama = get_object_or_404(PanoramaModel, pk=pk)

        checkKey(key, panorama)

        return render(request, "public/BastipanoViewer.html", {"panorama": panorama})
    else:
        raise BadRequest("Request Method not allowed")

def checkKey(requestKey, panorama: PanoramaModel):
    if not requestKey == panorama.key:
        raise PermissionDenied
    return True