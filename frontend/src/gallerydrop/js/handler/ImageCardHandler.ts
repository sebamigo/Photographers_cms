import { ImagePageMapper } from "../mapper/ImagePageMapper";
import { RequestMapper } from "../mapper/RequestMapper";
import { ImageCard, PictureRating } from "../model/ImageCard";
import { ImagePage } from "../model/ImagePage";
import { DroppedImagePage } from '../model/proxy/Gallerydrop';
import { Configuration } from "../model/proxy/Utils";

declare var CONFIG: Configuration;

export class ImageCardHandler {
    gallerySelector: string;
    page: ImagePage;
    edited: boolean = false;

    constructor(
        gallerySelector: string,
        page: DroppedImagePage,
        extendedEditMode: boolean = false
    ) {
        this.gallerySelector = gallerySelector;
        this.page = new ImagePageMapper()
            .mapDroppedImagePageToImagePage(page, gallerySelector, extendedEditMode);
        
        if (!extendedEditMode) {
            $(CONFIG.html_strings.sendButton).addClass("disabled");
        }

        if (page.is_evaluated) {
            this.disableEditing();
        }

        this.setupImageCardSorting(gallerySelector);

        this.recountImageCounter();
    
        this.setupImageCardFilter();
    }

    private setupImageCardSorting(gallerySelector: string) {
        ($(gallerySelector) as any).sortable({
            handle: '.handle',
            swapThreshold: 0.50,
            animation: 250,
            onMove: () => {this.imageCardMoved(gallerySelector)},
        });

        var sortedIds = this.page.images
            .map((img) => {
                return { id: img.id, position: img.position };
            })
            .sort((a, b) => a.position - b.position)
            .map((pair) => pair.id );
        ($(gallerySelector) as any).sortable("sort", sortedIds, false);
    }

    private setupImageCardFilter() {
        var filterGroup = $(CONFIG.html_strings.imageFilter);
        var filterButtons = filterGroup.find(".gallerydrop-btn");
        filterButtons
            .on("click", (event) => {
                var filter: string;
                if($(event.delegateTarget).hasClass("active")) {
                    $(event.delegateTarget).removeClass("active");
                    filter = "all";
                } else {
                    $(event.delegateTarget).addClass("active");
                    filter = $(event.delegateTarget).attr("gd-filter");
                }
                this.page.images.forEach((img) => {
                    if (filter == "all") {
                        img.show();
                    } else {
                        img.showIfRating(filter);
                    }
                });
                filterButtons.each((i, btn) => {
                    if($(btn).attr("gd-filter") != filter) {
                        $(btn).removeClass("active");
                    }
                });
            });
    }

    recountImageCounter() {
        var finalImageCards = this.page.images
            .filter((img) => img.selectedRating == PictureRating.YES)
            .length;
        
        var counter = $(CONFIG.html_strings.countMsg);
        counter.text(`${finalImageCards} / ${this.page.excepted_number_of_images}`);
    }

    getImageCard(id: string): ImageCard {
        return this.page.images.find((img) => img.id == id);
    }

    imageCardMoved(gallerySelector: string) {
        this.onEdited();
    }

    showSubmitRatingsModal() {
        $(CONFIG.html_strings.sendConfirmModal).modal('show');
    }

    async submitRatings() {
        this.page.is_evaluated = true;

        var changeDroppedImagePage = new RequestMapper().changeDroppedImagePage(this.page, CONFIG);
        var requestUrl = CONFIG.urls.requestImagePage
            .replace("__PK__", changeDroppedImagePage.changeId)
            .replace("__ATTR__", "position");
        var result: any;
        result = await ($.ajax({
            url: requestUrl,
            method: "POST",
            data: changeDroppedImagePage
        }))
        .then(() => {globalThis.imageCardHandler.onSubmitted()})
        .catch((error) => {globalThis.imageCardHandler.onError()});
    }

    async saveImages() {
        var ids = ($(this.gallerySelector) as any).sortable('toArray', {
            attribute: 'data-id'
        });
        await Promise.all(ids.map((id, index) =>
            {
                var image = this.getImageCard(id);
                image.position = index;
                return image;
            })
            .map(this.saveImage)
        ).then((result) => {
            globalThis.imageCardHandler.onSaved();
        }).catch((error) => {
            globalThis.imageCardHandler.onError();
            throw error;
        });
    }

    async saveImage(image: ImageCard) {
        var changeDroppedImage = new RequestMapper().changeDroppedImage(image, CONFIG);
        var requestUrl = CONFIG.urls.requestImage
            .replace("__PK__", changeDroppedImage.changeId)
            .replace("__ATTR__", "position");
        return await $.ajax({
            url: requestUrl,
            method: "POST",
            data: changeDroppedImage
        });
    }

    disableEditing() {
        $(CONFIG.html_strings.sendConfirmModal).modal('hide');

        this.page.images.forEach((img) => { img.disableButtons(); });
        $(".handle").hide();
        $(CONFIG.html_strings.saveButton).addClass("disabled");
        $(CONFIG.html_strings.sendButton).addClass("disabled");
    }

    onEdited() {
        this.recountImageCounter();
        this.edited = true;
        $(CONFIG.html_strings.editedMsg)
            .empty()
            .removeClass("text-success")
            .addClass("text-danger")
            .append("<span class=\"text-nowrap\">ungespeicherte Änderungen</span>");
    }

    onSaved() {
        this.edited = false;
        $(CONFIG.html_strings.editedMsg)
            .empty()
            .removeClass("text-danger")
            .addClass("text-success")
            .append("<span class=\"text-nowrap\">Änderungen gespeichert!</span>");
    }

    onError() {
        this.edited = true;
        $(CONFIG.html_strings.sendConfirmModal).modal('hide');
        $(CONFIG.html_strings.editedMsg)
            .empty()
            .removeClass("text-success")
            .addClass("text-danger")
            .append("<span class=\"\">Etwas ist schief gelaufen. Bitte versuchen Sie es gleich erneut!</span>");
    }

    onSubmitted() {
        this.disableEditing();
    }
}