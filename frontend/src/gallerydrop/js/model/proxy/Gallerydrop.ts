export class DroppedImagePage {
    id: string;
    title: string;
    description: string;
    key: string;
    excepted_number_of_images: number;
    is_evaluated: boolean;

    images: Array<DroppedImage>;
}

export class DroppedImage {
    id: string;
    imagePage: string;
    title: string;
    imageUrl: string;
    changed_at: string;
    position: number;
    description?: string;
    rating?: PictureRating;
}

export enum PictureRating {
    YES = "YE",
    NO = "NO",
    MAYBE = "MA"
}

export class RequestDroppedImagePage extends DroppedImagePage {
    csrfmiddlewaretoken: string;
    edit_key: string;
}

export class AddDroppedImagePage extends RequestDroppedImagePage {
}

export class ChangeDroppedImagePage extends RequestDroppedImagePage {
    changeId: string;
}


export class RequestDroppedImage extends DroppedImage {
    csrfmiddlewaretoken: string;
    edit_key: string;
}

export class AddDroppedImage extends RequestDroppedImage {
}

export class ChangeDroppedImage extends RequestDroppedImage {
    changeId: string;
}
