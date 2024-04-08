import { ImageCard } from "../model/ImageCard";
import { ImagePage } from "../model/ImagePage";
import { DroppedImage, DroppedImagePage } from "../model/proxy/Gallerydrop";

export class ImagePageMapper {

    constructor() {
    }

    mapDroppedImagePageToImagePage(droppedImagePage: DroppedImagePage, gallerySelector: string, editableImageCards: boolean): ImagePage {
        var imagePage = new ImagePage();
        imagePage.id = droppedImagePage.id;
        imagePage.title = droppedImagePage.title;
        imagePage.description = droppedImagePage.description;
        imagePage.key = droppedImagePage.key;
        imagePage.excepted_number_of_images = droppedImagePage.excepted_number_of_images;
        imagePage.is_evaluated = droppedImagePage.is_evaluated;

        imagePage.images = droppedImagePage.images.map((droppedImage: DroppedImage) => {
            var imageCard = new ImageCard(
                gallerySelector,
                droppedImage.imagePage,
                droppedImage.id,
                droppedImage.title,
                droppedImage.description,
                droppedImage.imageUrl,
                droppedImage.position,
                droppedImage.rating
            );
            
            imageCard.setupDiv(editableImageCards);

            return imageCard;
        });

        return imagePage;
    }
}