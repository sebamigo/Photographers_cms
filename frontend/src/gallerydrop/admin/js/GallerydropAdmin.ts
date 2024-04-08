import { ImageCardHandler } from 'src/gallerydrop/js/handler/ImageCardHandler';
import { RequestMapper } from 'src/gallerydrop/js/mapper/RequestMapper';
import { DroppedImagePage } from 'src/gallerydrop/js/model/proxy/Gallerydrop';
import { Configuration } from 'src/gallerydrop/js/model/proxy/Utils';

declare var IMAGE_PAGE: DroppedImagePage;

declare var CONFIG: Configuration;

declare global {
    var imageCardHandler: ImageCardHandler;
}

$(() => {
    imageCardHandler = new ImageCardHandler(CONFIG.html_strings.gallery, IMAGE_PAGE, false);

    $(CONFIG.html_strings.saveButton).on("click", onSaveBtnClicked);

    $(CONFIG.html_strings.sendButton).on("click", onSendBtnClicked);

    $(CONFIG.html_strings.sendButtonConfirmed).on("click", onSendBtnConfirmedClicked);

    window.onbeforeunload = function (event: Event) {
        if(!imageCardHandler.edited) return;
        event.preventDefault();
    }
});

function onSaveBtnClicked() {
    globalThis.imageCardHandler.saveImages();
}

function onSendBtnClicked() {
    globalThis.imageCardHandler.showSubmitRatingsModal();
}

function onSendBtnConfirmedClicked() {
    globalThis.imageCardHandler.saveImages();
    globalThis.imageCardHandler.submitRatings();
}