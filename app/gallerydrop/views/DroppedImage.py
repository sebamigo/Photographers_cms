from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_protect

from django.core.exceptions import PermissionDenied, BadRequest
from django.http import HttpRequest, HttpResponse
from typing import Optional

from gallerydrop.forms import DroppedImageForm
from gallerydrop.models import DroppedImage


@csrf_protect
def request_DroppedImage(request: HttpRequest, pk: Optional[int] = None) -> HttpResponse:
    if request.method == 'GET':
        checkPermission(request, 'view_droppedimage')
        raise BadRequest("Request Method not allowed")
    
    elif request.method == 'POST':
        if pk is None:
            checkPermission(request, 'add_droppedimage')
            form = DroppedImageForm(request.POST)
            return upsert_DroppedImagePage(request, form)

        else:
            imagePage = get_object_or_404(DroppedImage, pk=pk)
            form = DroppedImageForm(request.POST, instance=imagePage)

            checkIfUpsertIsAllowed(request, imagePage, form)
            checkIfIsAlreadyEvaluated(imagePage)
            return upsert_DroppedImagePage(request, form)

    elif request.method == 'DELETE':
        checkPermission(request, 'delete_droppedimage')
        return delete_DroppedImagePage(request, get_object_or_404(DroppedImage, pk=pk))
    else:
        raise BadRequest("Request Method not allowed")

def checkIfUpsertIsAllowed(request: HttpRequest, object: DroppedImage, form: DroppedImageForm) -> HttpResponse:
    if form.has_protected_fields():
        checkPermission(request, 'change_droppedimage')
    else:
        checkPageKey(request.POST.get('edit_key'), object)
    return True

def checkPermission(request: HttpRequest, required_permission: str) -> bool:
    if not request.user.is_authenticated or not request.user.has_perm(required_permission):
        raise PermissionDenied
    return True

def checkPageKey(requestKey, image: DroppedImage):
    if not requestKey == image.imagePage.key:
        raise PermissionDenied
    return True

def checkIfIsAlreadyEvaluated(image: DroppedImage) -> bool:
    if image.imagePage.is_evaluated:
        raise BadRequest("Image is already evaluated")
    return True


def upsert_DroppedImagePage(request: HttpRequest, form: DroppedImageForm) -> HttpResponse:
    if form.is_valid():
        instance : DroppedImage = form.save()
        return HttpResponse(
            status=200,
            content=instance.get_data_as_json(),
            content_type="application/json"
            )
    else:
        raise BadRequest("Invalid Parameters")


def delete_DroppedImagePage(request: HttpRequest, object: DroppedImage) -> HttpResponse:
    object.delete()
    return HttpResponse(status=200)

