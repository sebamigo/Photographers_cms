import { ImageCard } from "./ImageCard";

export class ImagePage {
    id: string;
    title: string;
    description: string;
    key: string;
    excepted_number_of_images: number;
    is_evaluated: boolean;

    images: Array<ImageCard>;
}