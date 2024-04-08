from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views.generic.edit import UpdateView
from django.urls import path, reverse
from django.utils.html import format_html
from django.contrib import admin

from .models import PanoramaModel, PanoramaRoomModel, PanoramaHotSpotModel

class PanoramaRoomInline(admin.StackedInline):
    model = PanoramaRoomModel
    show_change_link = True
    fieldsets = [
        (None, {"fields": ["title", "image"]}),
    ]
    extra = 1

class PanoramaHotSpotInline(admin.TabularInline):
    model = PanoramaHotSpotModel
    show_change_link = True
    fieldsets = [
        (None, {"fields": ["text", "hotSpotType"]}),
    ]
    extra = 1

class PanoramaEditorView(PermissionRequiredMixin, UpdateView):
    permission_required = ['bastipano.change_panoramamodel', 'bastipano.change_panoramaroommodel']
    template_name = "admin/panorama_editor.html"
    model = PanoramaModel
    fields = ["title", "description", "height", "initalPanoramaRoom"]

    # can specify success url 
    # url to redirect after successfully 
    # updating details

    def get_success_url(self):
        return reverse("admin:panorama_editor", args=[self.get_object().pk])

    def get_context_data(self, **kwargs):
        return {
            **super().get_context_data(**kwargs),
            **admin.site.each_context(self.request),
            "opts": self.model._meta,
        }

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['initalPanoramaRoom'].queryset = PanoramaRoomModel.objects.filter(panorama=self.get_object())
        return form

    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)
    
@admin.register(PanoramaModel)
class PanoramaAdmin(admin.ModelAdmin):
    list_display = ("title", "description", "created_at", "editor", "public_view")
    inlines = [PanoramaRoomInline]


    def get_urls(self):
        return [
            path(
                "<pk>/editor",
                self.admin_site.admin_view(PanoramaEditorView.as_view()),
                name=f"panorama_editor",
            ),
            *super().get_urls(),
        ]

    def editor(self, obj: PanoramaModel) -> str:
        url = reverse("admin:panorama_editor", args=[obj.pk])
        return format_html(f'<a href="{url}" target="_blank" rel="noopener noreferrer">📝</a>')
    
    def public_view(self, obj: PanoramaModel) -> str:
        url = reverse("viewer_bastipano_panoramamodel_view", args=[obj.pk]) + "?k=" + obj.key
        return format_html(f'<a href="{url}" target="_blank" rel="noopener noreferrer">{obj.title}</a>')

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "initalPanoramaRoom":
            if request._obj_ is not None:
                kwargs["queryset"] = PanoramaRoomModel.objects.filter(panorama=request._obj_)
            else:
                kwargs["queryset"] = PanoramaRoomModel.objects.none()
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    def get_form(self, request, obj=None, **kwargs):
        request._obj_ = obj
        return super(PanoramaAdmin, self).get_form(request, obj, **kwargs)


@admin.register(PanoramaRoomModel)
class PanoramaImageAdmin(admin.ModelAdmin):
    list_display = ("title", "image", "panorama", "created_at")
    inlines = [PanoramaHotSpotInline]

@admin.register(PanoramaHotSpotModel)
class PanoramaHotSpotAdmin(admin.ModelAdmin):
    list_display = ("text", "created_at")