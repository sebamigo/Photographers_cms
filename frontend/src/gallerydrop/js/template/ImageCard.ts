import { PictureRating } from "../model/ImageCard";

export const ImageCard = (id: string, title: string, description:string, imageUrl: string, rating?: PictureRating) => `
<div class="col mb-4" data-id="${id}">
    <div class="card gallerydrop-figure h-100">
        <i class="bi-arrows-fullscreen bi handle"></i>
        <div style="transform: rotate(0);">
            <img class="card-img-top gallerydrop-img" src="${imageUrl}" alt="${description}" title="${title}">
            <a class="text-decoration-none link-dark stretched-link" data-lightbox="gp-active" href="${imageUrl}"></a>
        </div>
        <div class="card-body">
            ${title ?`<h5 class="card-title">${title}</h5>`:``}
            ${description ?`<p>${description}</p>`:``}
            
        </div>
        <div class="card-footer mb-4">
            <div class="btn-group">
                <button type="button" gd-rating="YES" class="gallerydrop-btn btn btn-outline-success${rating === PictureRating.YES?" active":""}"><i class="bi bi-flag"></i></button>
                <button type="button" gd-rating="MAYBE" class="gallerydrop-btn btn btn-outline-warning${rating === PictureRating.MAYBE?" active":""}"><i class="bi bi-flag"></i></button>
                <button type="button" gd-rating="NO" class="gallerydrop-btn btn btn-outline-danger${rating === PictureRating.NO?" active":""}"><i class="bi bi-flag"></i></button>
            </div>
        </div>
    </div>
</div>
`;