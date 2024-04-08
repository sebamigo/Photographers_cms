import * as tmplt from "../template/ImageCard";

declare var lightbox: any;

export enum PictureRating {
    YES = "YE",
    NO = "NO",
    MAYBE = "MA"
}

export class ImageCard {
    div: JQuery<HTMLElement>;
    buttons: Array<JQuery<HTMLElement>> = [];
    
    constructor(
        public gallerySelector: string,
        public imagePage_externalId: string,
        public id: string,
        public title: string,
        public description: string,
        public imageUrl: string,
        public position: number,
        public selectedRating?: PictureRating
    ) {

    }

    setupDiv(editable: boolean) {
        var imageCard = $(tmplt.ImageCard(this.id, this.title, this.description, this.imageUrl, this.selectedRating));
        
        var self = this;
        var imageButtons = imageCard.find(".gallerydrop-btn");
        imageButtons
            .on("click", (event) => {
                var rating = $(event.delegateTarget).attr("gd-rating");
                imageButtons.each((i, btn) => {
                    if($(btn).attr("gd-rating") != rating) {
                        $(btn).removeClass("active");
                    }
                });
                $(event.delegateTarget).addClass("active");

                self.selectedRating = PictureRating[rating];
                self.onButtonClicked();
            });
        
        if (!editable) {
            this.disableButtons();
        }

        $(this.gallerySelector).append(imageCard);
        this.div = imageCard;
    }

    disableButtons() {
        $(this.div).find(".gallerydrop-btn").each((i, btn) => {
            $(btn).addClass("disabled");
        });
    }

    enableButtons() {
        $(this.div).find(".gallerydrop-btn").each((i, btn) => {
            $(btn).removeClass("disabled");
        });
    }

    onButtonClicked() {
        globalThis.imageCardHandler.onEdited();
    }

    show() {
        this.div.find(".gallerydrop-figure a").attr("data-lightbox", "gp-active");
        this.div.show(200);
    }

    hide() {
        this.div.find(".gallerydrop-figure a").attr("data-lightbox", "gp-inactive");
        this.div.hide(200);
    }

    showIfRating(rating: string) {
        if (this.selectedRating == rating) {
            this.show();
        } else {
            this.hide();
        }
    }
}