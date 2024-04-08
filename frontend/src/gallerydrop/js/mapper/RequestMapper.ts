import { ImageCard } from "../model/ImageCard";
import { ImagePage } from "../model/ImagePage";
import { ChangeDroppedImage, ChangeDroppedImagePage } from "../model/proxy/Gallerydrop";
import { Configuration } from "../model/proxy/Utils";

export class RequestMapper {
    changeDroppedImagePage(imagePage: ImagePage, configuration: Configuration): ChangeDroppedImagePage {
        var requestDroppedImagePage = new ChangeDroppedImagePage();
        requestDroppedImagePage.csrfmiddlewaretoken = configuration.csrf_token;
        requestDroppedImagePage.edit_key = configuration.edit_key;
        requestDroppedImagePage.changeId = imagePage.id;
        
        requestDroppedImagePage.id = imagePage.id;
        requestDroppedImagePage.title = imagePage.title;
        requestDroppedImagePage.description = imagePage.description;
        requestDroppedImagePage.key = imagePage.key;
        requestDroppedImagePage.excepted_number_of_images = imagePage.excepted_number_of_images;
        requestDroppedImagePage.is_evaluated = imagePage.is_evaluated;
        return requestDroppedImagePage;
    }

    changeDroppedImage(imageCard: ImageCard, configuration: Configuration): ChangeDroppedImage {
        var requestDroppedImage = new ChangeDroppedImage();
        requestDroppedImage.csrfmiddlewaretoken = configuration.csrf_token;
        requestDroppedImage.edit_key = configuration.edit_key;
        requestDroppedImage.changeId = imageCard.id;
        
        requestDroppedImage.id = imageCard.id;
        requestDroppedImage.imagePage = imageCard.imagePage_externalId;
        requestDroppedImage.title = imageCard.title;
        requestDroppedImage.description = imageCard.description;
        requestDroppedImage.position = imageCard.position;
        requestDroppedImage.rating = imageCard.selectedRating;
        return requestDroppedImage;
    }
}