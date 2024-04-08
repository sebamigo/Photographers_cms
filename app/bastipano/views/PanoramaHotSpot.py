from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_protect
from bastipano.forms.PanoramaHotSpot import PanoramaHotSpotEditForm

from bastipano.models.Panorama import PanoramaHotSpotModel
from django.core.exceptions import PermissionDenied, BadRequest
from django.http import HttpRequest, HttpResponse
from typing import Optional

@csrf_protect
def request_PanoramaHotSpotModel(request: HttpRequest, pk: Optional[int] = None) -> HttpResponse:
    if request.method == 'GET':
        checkPermission(request, 'view_panoramahotspotmodel')
        raise BadRequest("Request Method not allowed")
    
    elif request.method == 'POST':
        if pk is None:
            checkPermission(request, 'add_panoramahotspotmodel')
            return upsert_PanoramaHotSpotModel(request)

        else:
            checkPermission(request, 'change_panoramahotspotmodel')
            return upsert_PanoramaHotSpotModel(request, get_object_or_404(PanoramaHotSpotModel, pk=pk))

    elif request.method == 'DELETE':
        checkPermission(request, 'delete_panoramahotspotmodel')
        return delete_PanoramaHotSpotModel(request, get_object_or_404(PanoramaHotSpotModel, pk=pk))
    else:
        raise BadRequest("Request Method not allowed")


def checkPermission(request: HttpRequest, required_permission: str) -> bool:
    if not request.user.is_authenticated or not request.user.has_perm(required_permission):
        raise PermissionDenied
    return True


def upsert_PanoramaHotSpotModel(request: HttpRequest, object: PanoramaHotSpotModel = None) -> HttpResponse:
    form = PanoramaHotSpotEditForm(request.POST, instance=object)
    if form.is_valid():
        instance : PanoramaHotSpotModel = form.save()
        return HttpResponse(
            status=200,
            content=instance.get_data_as_json(),
            content_type="application/json"
            )
    else:
        raise BadRequest("Invalid Parameters")


def delete_PanoramaHotSpotModel(request: HttpRequest, object: PanoramaHotSpotModel) -> HttpResponse:
    object.delete()
    return HttpResponse(status=200)