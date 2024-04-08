export const ImageCarousel = (imageUrl: string, first: boolean) => `
<a href="${imageUrl}"
data-lightbox="roadtrip"
data-bs-interval="10000"
class="carousel-item ${first?"active":""}">
    <img src="${imageUrl}"
        class="d-block w-100 image-full rounded-3"
        height="400"
        alt="Image"
    />
</a>
`;